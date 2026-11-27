// Captura de página completa con chrome-headless-shell vía CDP (sin dependencias). Basado en tools/shot.mjs de Skin.
// Uso: node scripts/captura.mjs <url> <ancho> <salida.png> [altoMin]
import { spawn } from 'node:child_process';
const [url, width, out, minH] = process.argv.slice(2);
const W = parseInt(width, 10);
const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(process.env.CHROME || '/workspace/tools/chrome-headless-shell/current', ['--no-sandbox', '--disable-gpu', '--hide-scrollbars',
  '--allow-file-access-from-files', `--remote-debugging-port=${port}`, `--window-size=${W},900`, '--user-data-dir=/tmp/cdp-' + port, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
let target;
for (let i = 0; i < 50; i++) { try { const r = await fetch(`http://127.0.0.1:${port}/json`); const j = await r.json(); target = j.find(t => t.type === 'page'); if (target) break; } catch {} await sleep(200); }
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else events.push(d); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable');
await send('Emulation.setDeviceMetricsOverride', { width: W, height: 900, deviceScaleFactor: 1, mobile: W < 768 });
await send('Page.navigate', { url });
for (let i = 0; i < 100 && !events.find(e => e.method === 'Page.loadEventFired'); i++) await sleep(100);
await sleep(800);
const ev = await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(()=>JSON.stringify({h:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth,fonts:[...document.fonts].map(f=>f.family+" "+f.weight+" "+f.status)}))', awaitPromise: true, returnByValue: true });
const info = JSON.parse(ev.result.result.value);
const H = Math.max(info.h, parseInt(minH || '0', 10));
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: W < 768 });
await sleep(500);
const shot = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width: W, height: H, scale: 1 } });
const fs = await import('node:fs');
fs.writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
console.log(JSON.stringify({ out, W, H, scrollWidth: info.sw, fonts: info.fonts }));
ws.close(); chrome.kill('SIGKILL'); process.exit(0);
