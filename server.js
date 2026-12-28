// Huskron web server: serves the static site in ./site and forwards form requests by e-mail.
// Env: PORT (3000), SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASS, SMTP_SECURE ("true" for port 465), MAIL_TO, MAIL_FROM
const http = require("http"), fs = require("fs"), net = require("net"), path = require("path"), zlib = require("zlib");
const ROOT = path.join(__dirname, "site"), PORT = +process.env.PORT || 3000;
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
  ".json": "application/json", ".xml": "application/xml; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".svg": "image/svg+xml",
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".avif": "image/avif", ".ico": "image/x-icon",
  ".woff2": "font/woff2", ".webmanifest": "application/manifest+json", ".pdf": "application/pdf" };
const SEC = { "X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin", "X-Frame-Options": "SAMEORIGIN",
  "Strict-Transport-Security": "max-age=31536000; includeSubDomains", "Permissions-Policy": "camera=(), microphone=(), geolocation=()" };

let mailer = null;
function getMailer() {
  if (mailer || !process.env.SMTP_HOST) return mailer;
  const nm = require("nodemailer");
  mailer = nm.createTransport({ host: process.env.SMTP_HOST, port: +process.env.SMTP_PORT || 587,
    secure: process.env.SMTP_SECURE === "true" || +process.env.SMTP_PORT === 465,
    auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS } });
  return mailer;
}
// Form rate limit: 8 posts per client IP per hour. Per-IP list holds at most LIMIT timestamps (blocked posts are not
// recorded); the map is pruned periodically and capped in size.
const HOUR = 3600e3, LIMIT = 8, MAX_HITS = 10000, hits = new Map();
function limited(ip) {
  const now = Date.now(), a = (hits.get(ip) || []).filter(t => now - t < HOUR);
  const blocked = a.length >= LIMIT;
  if (!blocked) a.push(now);
  hits.delete(ip); hits.set(ip, a);                                    // re-insert: Map order = least recently used first
  while (hits.size > MAX_HITS) hits.delete(hits.keys().next().value);
  return blocked;
}
setInterval(() => { const now = Date.now();
  for (const [ip, a] of hits) { const b = a.filter(t => now - t < HOUR); b.length ? hits.set(ip, b) : hits.delete(ip); }
}, 10 * 60e3).unref();
// Client IP: the reverse proxy (Easypanel/Traefik) appends the address it saw as the last X-Forwarded-For entry.
// Earlier entries are client-supplied and cannot be trusted. TRUST_PROXY_HOPS = number of trusted proxies (default 1, 0 = none).
const HOPS = process.env.TRUST_PROXY_HOPS == null ? 1 : Math.max(0, +process.env.TRUST_PROXY_HOPS || 0);
function clientIp(req) {
  const xff = String(req.headers["x-forwarded-for"] || "").split(",").map(s => s.trim()).filter(Boolean);
  const ip = HOPS && xff.length ? xff[Math.max(0, xff.length - HOPS)] : req.socket.remoteAddress;
  return String(ip || "unknown").slice(0, 64);
}
const clean = v => String(v == null ? "" : v).slice(0, 5000).replace(/\r/g, "");
const oneLine = v => clean(v).replace(/[\r\n\t\x00-\x1f\x7f]+/g, " ").trim();
const LABEL = { quote: "Quote request", "product-quote": "Product quote request", contact: "Contact request", order: "Order / quote list" };

async function form(req, res) {
  const ip = clientIp(req);
  let body = "";
  for await (const c of req) { body += c; if (body.length > 100000) return send(res, 413, "{}"); }
  let d; try { d = JSON.parse(body); } catch (e) { return send(res, 400, '{"ok":false}'); }
  if (d.website || d.hp) return send(res, 200, '{"ok":true}');           // honeypot
  if (limited(ip)) return send(res, 429, '{"ok":false}');
  const email = clean(d.email);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return send(res, 400, '{"ok":false}');
  // Turkish orders (sales to consumers in Türkiye): the buyer must approve the pre-information form and the distance sales
  // contract (pages/yasal_tr.py, checkbox in /tr/cart/). The approval time and the document version go into the e-mail.
  const trOrder = d._kind === "order" && d._lang === "tr";
  const version = oneLine(d.belge_surum).slice(0, 20);
  if (trOrder && (d.onay !== "evet" && d.onay !== true || !/^\d{4}-\d{2}-\d{2}(\.\d{1,2})?$/.test(version))) return send(res, 400, '{"ok":false,"error":"onay"}');
  const kind = LABEL[d._kind] || "Website form";
  const skip = new Set(["_kind", "_page", "_lang", "onay", "belge_surum"]);
  const lines = Object.entries(d).filter(([k]) => !skip.has(k)).map(([k, v]) => `${k}: ${clean(v)}`);
  const consent = trOrder ? `Ön bilgilendirme formu ve mesafeli satış sözleşmesi onayı: ${new Date().toISOString()} (belge sürümü ${version})\n` : "";
  const text = `${kind} from huskron.com\nLanguage: ${clean(d._lang)}\nPage: ${clean(d._page)}\nIP: ${ip}\n${consent}\n${lines.join("\n")}\n`;
  const m = getMailer();
  if (!m) { console.log("[form] SMTP not configured\n" + text); return send(res, 503, '{"ok":false}'); }
  try {
    await m.sendMail({ from: process.env.MAIL_FROM || process.env.SMTP_USER, to: process.env.MAIL_TO || "sales@huskron.com", replyTo: email,
      subject: `[Huskron] ${kind} – ${oneLine(d.name || d.company || email).slice(0, 80)} (${oneLine(d.country).slice(0, 60)})`, text });
    send(res, 200, '{"ok":true}');
  } catch (e) { console.error("[form] mail error", e.message); send(res, 502, '{"ok":false}'); }
}
// Visitors from Türkiye get the Turkish pages (Emre's rule, 2026-12-24): an English page answers with a 302 to its /tr/ version.
// Country comes from the client IP (tr-ip.txt, tools/tr_ip.py); no outside service is asked. A language picked in the menu is kept
// in the hk_lang cookie and always wins. Crawlers, other languages, files and forms are never redirected. If the proxy hides
// the client address, the small script in the English pages does the same by time zone (tools/tl_pass.py).
const TR_NET = new net.BlockList();
try {
  for (const l of fs.readFileSync(path.join(__dirname, "tr-ip.txt"), "utf8").split("\n")) {
    const [a, n] = l.trim().split("/"); if (n) TR_NET.addSubnet(a, +n, a.includes(":") ? "ipv6" : "ipv4");
  }
} catch (e) { console.error("[tr-ip]", e.message); }
const plainIp = req => clientIp(req).replace(/^::ffff:/i, "");
function fromTR(req) { const ip = plainIp(req), v = net.isIP(ip); return v > 0 && TR_NET.check(ip, v === 6 ? "ipv6" : "ipv4"); }
const BOT = /bot|crawl|spider|slurp|lighthouse|preview|facebookexternalhit|whatsapp/i, OTHER_LANG = /^\/(?:es|fr|ar|ru|it|tr)\//;
function wantsTurkish(req, p) {
  if (OTHER_LANG.test(p) || BOT.test(req.headers["user-agent"] || "")) return false;
  const c = /(?:^|;\s*)hk_lang=([a-z]{2})/.exec(req.headers.cookie || "");
  return (!c || c[1] === "tr") && fromTR(req);
}

// TL prices: the kadmec.com merchant XML can only be read from this server's address. It is fetched on request (tools/tl_fiyat.py,
// three times a day), at most once every 6 hours, or 30 minutes after a failure; visitors never wait for it.
const TL_FEED = process.env.KADMEC_FEED || "https://kadmec.com/?merchant-xml";
const tl = { data: null, at: 0, tried: 0, busy: null, err: "" };
const xmlTag = (i, k) => { const m = new RegExp(`<(?:g:)?${k}>([\\s\\S]*?)</(?:g:)?${k}>`).exec(i); return m ? m[1].replace(/<!\[CDATA\[|\]\]>/g, "").trim() : ""; };
const amount = v => (/^[0-9.]+/.exec(v.replace(/^TRY\s*/, "")) || [0])[0] * 1 || 0;
// Originality check: for each product, 32-bit hashes of the 5-word sequences in the supplier's text. The text itself is never
// published; tools/ozgunluk.py compares our descriptions with these fingerprints.
function fingerprint(text) {
  const w = text.replace(/&[a-z#0-9]+;|<[^>]*>/gi, " ").toLocaleLowerCase("tr").match(/[\p{L}\p{N}]+/gu) || [], out = new Set();
  for (let i = 0; i + 5 <= w.length; i++) {
    let h = 2166136261; for (const b of Buffer.from(w.slice(i, i + 5).join(" "))) h = Math.imul(h ^ b, 16777619) >>> 0;
    out.add(h);
  }
  return Buffer.from(Uint32Array.from(out).buffer).toString("base64");
}
function parseFeed(xml, prints) {
  const prices = {};
  for (const m of xml.matchAll(/<item\b[\s\S]*?<\/item>/g)) {
    const id = xmlTag(m[0], "id"), pr = xmlTag(m[0], "price"), sale = amount(xmlTag(m[0], "sale_price")), p = amount(pr);
    if (id && prints) prints[id] = fingerprint(xmlTag(m[0], "description"));
    if (id && p > 0 && /TRY/.test(pr)) prices[id] = sale > 0 && sale < p ? sale : p;
  }
  return prices;
}
async function tlFetch() {
  tl.tried = Date.now();
  try {
    const r = await fetch(TL_FEED, { headers: { "User-Agent": "huskron-sync/1.0 (+https://huskron.com)" }, signal: AbortSignal.timeout(120e3) });
    if (!r.ok) throw new Error("HTTP " + r.status);
    if (+r.headers.get("content-length") > 60e6) throw new Error("too large");
    const parts = []; let size = 0;
    for await (const c of r.body) { size += c.length; if (size > 60e6) throw new Error("too large"); parts.push(c); }
    const prints = {}, prices = parseFeed(Buffer.concat(parts).toString("utf8"), prints), n = Object.keys(prices).length;
    if (n < 100) throw new Error("only " + n + " prices");
    tl.data = { updated: new Date().toISOString(), count: n, prices }; tl.prints = prints; tl.at = Date.now(); tl.err = "";
  } catch (e) { tl.err = String(e.message).slice(0, 80); console.error("[tl-fiyat]", tl.err); }
}
async function tlPrices(res, prints) {
  const now = Date.now();
  if (now - tl.at > 6 * HOUR && now - tl.tried > 30 * 60e3 && !tl.busy) tl.busy = tlFetch().finally(() => { tl.busy = null; });
  if (tl.busy) await tl.busy;
  tl.data ? send(res, 200, JSON.stringify(prints ? tl.prints : tl.data)) : send(res, 503, JSON.stringify({ ok: false, error: tl.err }));
}
function send(res, code, body, type = "application/json") {
  if (res.headersSent) return res.end();
  res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store", ...SEC }); res.end(body);
}
function redirect(res, location) {
  // only same-site absolute paths ("/x") or our own https origin; never protocol-relative ("//host") or header-breaking values
  if (!/^(\/(?![\/\\])|https:\/\/[a-z0-9.-]+(:\d+)?\/)[\x21-\x7e]*$/.test(location)) return send(res, 400, "Bad request", "text/plain");
  res.writeHead(301, { Location: location, ...SEC }); res.end();
}

function serveFile(req, res, file, code = 200) {
  const ext = path.extname(file).toLowerCase(), type = TYPES[ext] || "application/octet-stream";
  const html = ext === ".html";
  const h = { "Content-Type": type, "Cache-Control": html ? "public, max-age=300" : "public, max-age=604800", ...SEC, Vary: "Accept-Encoding" };
  const gz = /\bgzip\b/.test(req.headers["accept-encoding"] || "") && /text|json|xml|svg|javascript/.test(type);
  if (gz) h["Content-Encoding"] = "gzip";
  res.writeHead(code, h);
  if (req.method === "HEAD") return res.end();
  const s = fs.createReadStream(file);
  s.on("error", () => res.destroy());
  gz ? s.pipe(zlib.createGzip()).pipe(res) : s.pipe(res);
}

const BAD_CHARS = /[\x00-\x1f\x7f-\uffff\\]/;    // control, non-ASCII and backslash characters in a decoded path
function handle(req, res) {
  const raw = String(req.url || "");
  if (!raw.startsWith("/") || raw.startsWith("//") || BAD_CHARS.test(raw)) return send(res, 400, "Bad request", "text/plain");
  let u; try { u = new URL(raw, "http://x"); } catch (e) { return send(res, 400, "Bad request", "text/plain"); }
  const host = String(req.headers.host || "").toLowerCase();
  if (host.startsWith("www.")) {
    const bare = host.slice(4);
    if (!/^[a-z0-9.-]+(:\d+)?$/.test(bare)) return send(res, 400, "Bad request", "text/plain");
    return redirect(res, "https://" + bare + u.pathname + u.search);
  }
  if (u.pathname === "/api/form") return req.method === "POST" ? form(req, res).catch(e => fail(res, e)) : send(res, 405, "{}");
  if (u.pathname === "/api/tl-fiyat") return req.method === "GET" ? tlPrices(res, u.searchParams.has("ozet")).catch(e => fail(res, e)) : send(res, 405, "{}");
  if (u.pathname === "/api/ulke") return send(res, 200, JSON.stringify({ tr: fromTR(req), ip: /^(?:10|127|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.|^f[cd]|^::1$|^unknown$/i.test(plainIp(req)) ? "private" : "public" }));
  if (u.pathname === "/healthz") return send(res, 200, "ok", "text/plain");
  if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, "Method not allowed", "text/plain");
  let p; try { p = decodeURIComponent(u.pathname); } catch (e) { return send(res, 400, "Bad request", "text/plain"); }
  // reject control/non-ASCII characters, leading "//" and dot segments hidden behind encoded slashes ("%2F..%2F")
  if (BAD_CHARS.test(p) || p.startsWith("//") || path.posix.normalize(p) !== p) return send(res, 400, "Bad request", "text/plain");
  const file = path.join(ROOT, p);
  if (file !== ROOT && !file.startsWith(ROOT + path.sep)) return send(res, 403, "Forbidden", "text/plain");
  fs.stat(file, (err, st) => {
    try {
      if (!err && st.isDirectory()) {
        if (!p.endsWith("/")) return redirect(res, u.pathname + "/" + u.search);
        const idx = path.join(file, "index.html"), page = () => fs.access(idx, e => e ? notFound(req, res) : serveFile(req, res, idx));
        if (!wantsTurkish(req, p)) return page();
        return fs.access(path.join(ROOT, "tr", p, "index.html"), e => {
          if (e) return page();
          res.writeHead(302, { Location: "/tr" + u.pathname + u.search, "Cache-Control": "private, no-store", ...SEC }); res.end();
        });
      }
      if (!err && st.isFile()) return serveFile(req, res, file);
      notFound(req, res);
    } catch (e) { fail(res, e); }
  });
}
function fail(res, e) {
  console.error("[http] error", e && e.message);
  try { if (!res.headersSent) send(res, 500, "Server error", "text/plain"); else res.destroy(); } catch (_) { res.destroy(); }
}
const server = http.createServer((req, res) => { try { handle(req, res); } catch (e) { fail(res, e); } });
server.on("clientError", (e, sock) => { if (sock.writable) sock.end("HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n"); else sock.destroy(); });
if (require.main === module) {
  server.listen(PORT, () => console.log("huskron on :" + PORT));
  // last line of defence: log unexpected errors instead of taking the whole site down
  process.on("uncaughtException", e => console.error("[uncaught]", e && e.stack || e));
  process.on("unhandledRejection", e => console.error("[unhandled]", e && e.stack || e));
}
module.exports = { limited, hits, LIMIT, MAX_HITS, parseFeed, fingerprint };   // for tools/test_server.js

function notFound(req, res) {
  const f = path.join(ROOT, "404.html");
  fs.access(f, e => e ? send(res, 404, "Not found", "text/plain") : serveFile(req, res, f, 404));
}
