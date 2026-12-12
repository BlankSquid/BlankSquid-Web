// Auditoría v10: desborde horizontal, texto < 14 px, áreas táctiles < 44 px, errores de consola y botón «Pedir por Instagram».
// Uso: node scripts/auditar_v10.mjs <baseURL> <ruta1,ruta2,...> <anchos>
import { spawn } from 'node:child_process';
const [base, rutas, anchos] = process.argv.slice(2);
const port = 9800 + Math.floor(Math.random() * 100);
const chrome = spawn('/workspace/tools/chrome-headless-shell/current', ['--no-sandbox', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`, '--user-data-dir=/tmp/cdp-aud-' + port, 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const killer = setTimeout(() => { chrome.kill('SIGKILL'); console.log('TIMEOUT 60s'); process.exit(2); }, 60000);
let target;
for (let i = 0; i < 50; i++) { try { const r = await fetch(`http://127.0.0.1:${port}/json`); const j = await r.json(); target = j.find(t => t.type === 'page'); if (target) break; } catch {} await sleep(200); }
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else events.push(d); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send('Page.enable'); await send('Runtime.enable'); await send('Log.enable');
await send('Browser.grantPermissions', { origin: new URL(base).origin, permissions: ['clipboardReadWrite', 'clipboardSanitizedWrite'] }).catch(() => {});
const ev = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.result.value;
const problemas = [];
for (const W of anchos.split(',').map(Number)) {
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: 900, deviceScaleFactor: 1, mobile: W < 768 });
  for (const ruta of rutas.split(',')) {
    events.length = 0;
    await send('Page.navigate', { url: base + ruta });
    for (let i = 0; i < 60 && !events.find(e => e.method === 'Page.loadEventFired'); i++) await sleep(100);
    await sleep(300);
    const r = await ev(`(() => {
      const W = innerWidth, out = { sw: document.documentElement.scrollWidth, chicos: [], toques: [] };
      for (const el of document.querySelectorAll('body *')) {
        const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const rect = el.getBoundingClientRect(); if (!rect.width || !rect.height) continue;
        if (el.closest('.sr,.skip,[hidden]')) continue;
        const txt = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
        if (txt && parseFloat(cs.fontSize) < 14) out.chicos.push(el.tagName + '.' + el.className + ' ' + cs.fontSize);
        if (el.matches('a,button,summary,label.chip,input[type=number]') && !el.closest('nav.migas li span') && (rect.height < 44 || rect.width < 44) && !el.matches('.skip')) {
          if (el.closest('p,li') && el.matches('a') && !el.matches('.btn,.mini,.tabs__a,.prevsig__a') && getComputedStyle(el).display === 'inline') out.toques.push('inline:' + el.textContent.trim().slice(0, 30) + ' ' + Math.round(rect.height));
          else out.toques.push(el.tagName + '.' + el.className + ' "' + el.textContent.trim().slice(0, 25) + '" ' + Math.round(rect.width) + 'x' + Math.round(rect.height));
        }
      }
      out.chicos = [...new Set(out.chicos)].slice(0, 5); out.toques = [...new Set(out.toques)].slice(0, 6);
      return out;
    })()`);
    const errs = events.filter(e => (e.method === 'Runtime.exceptionThrown') || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error') || (e.method === 'Log.entryAdded' && e.params.entry.level === 'error')).map(e => JSON.stringify(e.params).slice(0, 200));
    const linea = `${W} ${ruta}: sw=${r.sw}${r.sw > W ? ' DESBORDE' : ''} chicos=${r.chicos.length} toques=${r.toques.length} errores=${errs.length}`;
    if (r.sw > W || r.chicos.length || r.toques.length || errs.length) problemas.push(linea + ' ' + JSON.stringify([r.chicos, r.toques, errs]));
  }
}
// Prueba del botón en la primera ruta (390 px)
await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 900, deviceScaleFactor: 1, mobile: true });
events.length = 0;
await send('Page.navigate', { url: base + rutas.split(',')[0] });
for (let i = 0; i < 60 && !events.find(e => e.method === 'Page.loadEventFired'); i++) await sleep(100);
await sleep(300);
const prueba = await ev(`(async () => {
  window.__bsSinNavegar = true;
  const chip = document.querySelectorAll('input[name=opcion]')[4]; if (chip) chip.click();
  document.querySelector('input[name=cantidad][value="3+"]').click();
  const num = document.querySelector('input[name=cantidad_num]'); num.value = '5'; num.dispatchEvent(new Event('input', { bubbles: true }));
  const numVisible = getComputedStyle(num.closest('.cant__num')).display !== 'none';
  document.querySelector('[data-pedido]').click();
  await new Promise(r => setTimeout(r, 400));
  let clip = ''; try { clip = await navigator.clipboard.readText(); } catch (e) { clip = 'ERR ' + e.message; }
  const toast = document.querySelector('[data-toast]').textContent;
  const sel = document.querySelector('[data-sel-nombre]') ? document.querySelector('[data-sel-nombre]').textContent : '';
  const combo = document.querySelector('[data-pedido-combo]'); let clip2 = '';
  if (combo) { combo.click(); await new Promise(r => setTimeout(r, 400)); try { clip2 = await navigator.clipboard.readText(); } catch (e) { clip2 = 'ERR'; } }
  return { numVisible, sel, toast, clip, clip2, href: location.href };
})()`);
const errs = events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error'));
console.log(JSON.stringify({ problemas, prueba, erroresPrueba: errs.length }, null, 1));
clearTimeout(killer); ws.close(); chrome.kill('SIGKILL'); process.exit(0);
