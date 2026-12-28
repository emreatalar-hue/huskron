#!/usr/bin/env node
// Security smoke test for server.js: starts the server on a free port and sends hostile requests.
// Usage: node tools/test_server.js   (exit 0 = all checks passed)
const { spawn } = require("child_process"), net = require("net"), path = require("path");
const SERVER = path.join(__dirname, "..", "server.js");

// raw HTTP so that paths are sent byte-for-byte (no client-side normalisation)
function raw(port, reqLine, headers = {}, body = "") {
  return new Promise((resolve, reject) => {
    const s = net.connect(port, "127.0.0.1");
    let data = "";
    const h = { Host: "huskron.com", Connection: "close", ...headers };
    if (body) h["Content-Length"] = Buffer.byteLength(body);
    s.on("connect", () => s.write(reqLine + "\r\n" + Object.entries(h).map(([k, v]) => `${k}: ${v}`).join("\r\n") + "\r\n\r\n" + body));
    s.on("data", c => data += c);
    s.on("end", () => {
      const head = data.split("\r\n\r\n")[0], m = /^HTTP\/1\.\d (\d{3})/.exec(head);
      const loc = /\r\nLocation: ([^\r]*)/i.exec(head);
      resolve({ status: m ? +m[1] : 0, location: loc ? loc[1] : null });
    });
    s.on("error", reject);
    s.setTimeout(5000, () => { s.destroy(); reject(new Error("timeout")); });
  });
}
const freePort = () => new Promise(r => { const s = net.createServer().listen(0, () => { const p = s.address().port; s.close(() => r(p)); }); });

async function withServer(env, fn) {
  const port = await freePort();
  const child = spawn(process.execPath, [SERVER], { env: { ...process.env, ...env, PORT: String(port), SMTP_HOST: "" }, stdio: ["ignore", "pipe", "pipe"] });
  let out = ""; child.stdout.on("data", c => out += c); child.stderr.on("data", c => out += c);
  let exited = null; child.on("exit", c => exited = c);
  for (let i = 0; i < 50 && !out.includes("huskron on"); i++) await new Promise(r => setTimeout(r, 100));
  try { return await fn(port, () => exited, () => out); } finally { child.kill(); }
}

let fails = 0;
const check = (ok, msg) => { console.log((ok ? "ok   " : "FAIL ") + msg); if (!ok) fails++; };

(async () => {
  await withServer({}, async (port, exited, log) => {
    const hostile = ["/x%0A%2F..%2Fes", "/%2F%2Fevil.example%2F..%2Fes", "//evil.example/es", "/%2F%2Fevil.example",
      "/x%0D%0ASet-Cookie:a=b", "/%C3%A9s", "/a%2F..%2Fes", "/es%5C..%5Cfr", "/%00", "/es/..%2F..%2F..%2Fetc%2Fpasswd"];
    for (const p of hostile) {
      const r = await raw(port, `GET ${p} HTTP/1.1`).catch(e => ({ status: 0, location: null, err: e.message }));
      check([400, 403, 404].includes(r.status), `GET ${p} -> ${r.status}`);
      check(!r.location || !r.location.startsWith("//"), `GET ${p} Location not protocol-relative (${r.location})`);
    }
    // Türkiye: English pages -> /tr/, everything else untouched
    const TR = "78.160.0.1", US = "8.8.8.8", go = (p, h) => raw(port, `GET ${p} HTTP/1.1`, h);
    for (const [p, h, want, msg] of [
      ["/", { "X-Forwarded-For": TR }, "/tr/", "TR visitor"], ["/nut-dryers/?a=1", { "X-Forwarded-For": TR }, "/tr/nut-dryers/?a=1", "TR visitor, inner page"],
      ["/", { "X-Forwarded-For": "2a02:e0::1" }, "/tr/", "TR visitor, IPv6"], ["/", { "X-Forwarded-For": TR, Cookie: "a=b; hk_lang=tr" }, "/tr/", "TR visitor, chose Turkish"],
      ["/", { "X-Forwarded-For": US }, null, "US visitor"], ["/", { "X-Forwarded-For": `${TR}, ${US}` }, null, "forged first address"],
      ["/", { "X-Forwarded-For": TR, Cookie: "hk_lang=en" }, null, "TR visitor, chose English"], ["/es/", { "X-Forwarded-For": TR }, null, "TR visitor on Spanish"],
      ["/tr/", { "X-Forwarded-For": TR }, null, "already Turkish"], ["/", { "X-Forwarded-For": TR, "User-Agent": "Googlebot/2.1" }, null, "crawler"], ["/robots.txt", { "X-Forwarded-For": TR }, null, "file"]]) {
      const r = await go(p, h); check(r.location === want && r.status === (want ? 302 : 200), `${msg}: ${p} -> ${r.status} ${r.location}`);
    }
    const { parseFeed } = require(SERVER);
    const pf = parseFeed("<item><g:id>A1</g:id><g:price>22410.00 TRY</g:price></item><item><g:id><![CDATA[B 2]]></g:id><g:price>100 TRY</g:price><g:sale_price>90.50 TRY</g:sale_price></item><item><g:id>C</g:id><g:price>5 USD</g:price></item><item><g:id>D</g:id><g:price>0.00 TRY</g:price></item>");
    check(JSON.stringify(pf) === '{"A1":22410,"B 2":90.5}', "merchant XML parser " + JSON.stringify(pf));
    const www = await raw(port, "GET /es?x=1 HTTP/1.1", { Host: "www.huskron.com" });
    check(www.status === 301 && www.location === "https://huskron.com/es?x=1", `www redirect -> ${www.status} ${www.location}`);
    const dir = await raw(port, "GET /es HTTP/1.1").catch(e => ({ status: 0, err: e.message }));
    check(dir.status === 301 && dir.location === "/es/", `GET /es -> ${dir.status} ${dir.location} ${dir.err||""}`);
    const hz = await raw(port, "GET /healthz HTTP/1.1");
    check(hz.status === 200, `GET /healthz after hostile requests -> ${hz.status}`);
    check(exited() === null, "server process still running");

    // Turkish orders need the approval of the pre-information form and the distance sales contract (pages/yasal_tr.py);
    // without SMTP an accepted form answers 503 (logged), a refused one 400. Each case from its own client address.
    const post = (n, o) => raw(port, "POST /api/form HTTP/1.1", { "Content-Type": "application/json", "X-Forwarded-For": `198.18.0.${n}` },
      JSON.stringify({ name: "Deneme", email: "a@example.com", country: "TR", address: "x", items: "1 × CKK45", _page: "https://huskron.com/tr/cart/", ...o }));
    for (const [n, o, want, msg] of [
      [1, { _kind: "order", _lang: "tr" }, 400, "TR order without approval"],
      [2, { _kind: "order", _lang: "tr", onay: "evet" }, 400, "TR order without document version"],
      [3, { _kind: "order", _lang: "tr", onay: "hayir", belge_surum: "2026-12-28" }, 400, "TR order with a wrong approval value"],
      [4, { _kind: "order", _lang: "tr", onay: "evet", belge_surum: "2026-12-28.3" }, 503, "TR order with approval (accepted, no SMTP)"],
      [7, { _kind: "order", _lang: "tr", onay: "evet", belge_surum: "2026-12-28x" }, 400, "TR order with a malformed document version"],
      [5, { _kind: "order", _lang: "en" }, 503, "EN order without approval (accepted, no SMTP)"],
      [6, { _kind: "contact", _lang: "tr" }, 503, "TR contact form without approval (accepted, no SMTP)"]]) {
      const r = await post(n, o); check(r.status === want, `${msg} -> ${r.status}`);
    }
    await new Promise(r => setTimeout(r, 200));
    check(/onayı: \d{4}-\d{2}-\d{2}T[\d:.]+Z \(belge sürümü 2026-12-28\.3\)/.test(log()), "TR order e-mail text carries the approval time and document version");
    check((log().match(/belge sürümü/g) || []).length === 1, "approval line only in the Turkish order");

    // rate limit: same client behind the proxy, different spoofed X-Forwarded-For prefixes; 9th post must be 429
    const codes = [];
    for (let i = 1; i <= 9; i++) {
      const r = await raw(port, "POST /api/form HTTP/1.1", { "Content-Type": "application/json", "X-Forwarded-For": `10.0.0.${i}, 203.0.113.7` }, '{"email":"bad"}');
      codes.push(r.status);
    }
    check(codes[8] === 429 && codes.slice(0, 8).every(c => c !== 429), `spoofed XFF, proxy-appended IP: ${codes.join(",")}`);
  });

  // without a trusted proxy (TRUST_PROXY_HOPS=0) any X-Forwarded-For is ignored and the socket address is used
  await withServer({ TRUST_PROXY_HOPS: "0" }, async port => {
    const codes = [];
    for (let i = 1; i <= 9; i++) {
      const r = await raw(port, "POST /api/form HTTP/1.1", { "Content-Type": "application/json", "X-Forwarded-For": `10.9.9.${i}` }, '{"email":"bad"}');
      codes.push(r.status);
    }
    check(codes[8] === 429 && codes.slice(0, 8).every(c => c !== 429), `TRUST_PROXY_HOPS=0, spoofed XFF ignored: ${codes.join(",")}`);
  });

  // rate-limit memory: one IP hammering the form keeps at most LIMIT timestamps; the map stays capped
  {
    const S = require(SERVER);
    let blocked = 0;
    for (let i = 0; i < 5000; i++) if (S.limited("198.51.100.1")) blocked++;
    const len = S.hits.get("198.51.100.1").length;
    check(len <= 9 && len === S.LIMIT && blocked === 5000 - S.LIMIT, `5000 posts from one IP: list length ${len}, blocked ${blocked}`);
    for (let i = 0; i < S.MAX_HITS + 500; i++) S.limited("10." + (i >> 16 & 255) + "." + (i >> 8 & 255) + "." + (i & 255));
    check(S.hits.size <= S.MAX_HITS, `map size after ${S.MAX_HITS + 500} IPs: ${S.hits.size}`);
  }

  console.log(fails ? `\n${fails} check(s) failed` : "\nall server checks passed");
  process.exit(fails ? 1 : 0);   // also stops the cleanup timer of the required server module
})().catch(e => { console.error(e); process.exit(1); });
