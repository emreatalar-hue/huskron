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
const hits = new Map(); // simple limit: 8 form posts per IP per hour
function limited(ip) { const now = Date.now(), a = (hits.get(ip) || []).filter(t => now - t < 3600e3); a.push(now); hits.set(ip, a); return a.length > 8; }
const clean = v => String(v == null ? "" : v).slice(0, 5000).replace(/\r/g, "");
const LABEL = { quote: "Quote request", "product-quote": "Product quote request", contact: "Contact request", order: "Order / quote list" };

async function form(req, res) {
  const ip = (req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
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
      subject: `[Huskron] ${kind} – ${clean(d.name || d.company || email).slice(0, 80)} (${clean(d.country)})`, text });
    send(res, 200, '{"ok":true}');
  } catch (e) { console.error("[form] mail error", e.message); send(res, 502, '{"ok":false}'); }
}
function send(res, code, body, type = "application/json") { res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store", ...SEC }); res.end(body); }

function serveFile(req, res, file, code = 200) {
  const ext = path.extname(file).toLowerCase(), type = TYPES[ext] || "application/octet-stream";
  const html = ext === ".html";
  const h = { "Content-Type": type, "Cache-Control": html ? "public, max-age=300" : "public, max-age=604800", ...SEC, Vary: "Accept-Encoding" };
  const gz = /\bgzip\b/.test(req.headers["accept-encoding"] || "") && /text|json|xml|svg|javascript/.test(type);
  if (gz) h["Content-Encoding"] = "gzip";
  res.writeHead(code, h);
  if (req.method === "HEAD") return res.end();
  const s = fs.createReadStream(file);
  gz ? s.pipe(zlib.createGzip()).pipe(res) : s.pipe(res);
}

http.createServer((req, res) => {
  let u; try { u = new URL(req.url, "http://x"); } catch (e) { return send(res, 400, "Bad request", "text/plain"); }
  const host = (req.headers.host || "").toLowerCase();
  if (host.startsWith("www.")) { res.writeHead(301, { Location: "https://" + host.slice(4) + req.url }); return res.end(); }
  if (u.pathname === "/api/form") return req.method === "POST" ? form(req, res) : send(res, 405, "{}");
  if (u.pathname === "/healthz") return send(res, 200, "ok", "text/plain");
  if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, "Method not allowed", "text/plain");
  let p; try { p = decodeURIComponent(u.pathname); } catch (e) { return send(res, 400, "Bad request", "text/plain"); }
  const file = path.normalize(path.join(ROOT, p));
  if (!file.startsWith(ROOT)) return send(res, 403, "Forbidden", "text/plain");
  fs.stat(file, (err, st) => {
    if (!err && st.isDirectory()) {
      if (!p.endsWith("/")) { res.writeHead(301, { Location: p + "/" + u.search }); return res.end(); }
      const idx = path.join(file, "index.html");
      return fs.access(idx, e => e ? notFound(req, res) : serveFile(req, res, idx));
    }
    if (!err && st.isFile()) return serveFile(req, res, file);
    notFound(req, res);
  });
}).listen(PORT, () => console.log("huskron on :" + PORT));

function notFound(req, res) {
  const f = path.join(ROOT, "404.html");
  fs.access(f, e => e ? send(res, 404, "Not found", "text/plain") : serveFile(req, res, f, 404));
}
