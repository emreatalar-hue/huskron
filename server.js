// Huskron web server: serves the static site in ./site and forwards form requests by e-mail.
// Env: PORT (3000), SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASS, SMTP_SECURE ("true" for port 465), MAIL_TO, MAIL_FROM
const http = require("http"), fs = require("fs"), path = require("path"), zlib = require("zlib");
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
  const kind = LABEL[d._kind] || "Website form";
  const skip = new Set(["_kind", "_page", "_lang"]);
  const lines = Object.entries(d).filter(([k]) => !skip.has(k)).map(([k, v]) => `${k}: ${clean(v)}`);
  const text = `${kind} from huskron.com\nLanguage: ${clean(d._lang)}\nPage: ${clean(d._page)}\nIP: ${ip}\n\n${lines.join("\n")}\n`;
  const m = getMailer();
  if (!m) { console.log("[form] SMTP not configured\n" + text); return send(res, 503, '{"ok":false}'); }
  try {
    await m.sendMail({ from: process.env.MAIL_FROM || process.env.SMTP_USER, to: process.env.MAIL_TO || "sales@huskron.com", replyTo: email,
      subject: `[Huskron] ${kind} – ${oneLine(d.name || d.company || email).slice(0, 80)} (${oneLine(d.country).slice(0, 60)})`, text });
    send(res, 200, '{"ok":true}');
  } catch (e) { console.error("[form] mail error", e.message); send(res, 502, '{"ok":false}'); }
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
        const idx = path.join(file, "index.html");
        return fs.access(idx, e => e ? notFound(req, res) : serveFile(req, res, idx));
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
module.exports = { limited, hits, LIMIT, MAX_HITS };   // for tools/test_server.js

function notFound(req, res) {
  const f = path.join(ROOT, "404.html");
  fs.access(f, e => e ? send(res, 404, "Not found", "text/plain") : serveFile(req, res, f, 404));
}
