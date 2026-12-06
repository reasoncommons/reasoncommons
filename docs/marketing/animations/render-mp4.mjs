// Render an explainer player to an MP4 for social media: frame by frame in headless Chrome, with its voiceover.
//
//   node render-mp4.mjs <folder with index.html and voiceover.mp3> <out.mp4> [width=1920] [fps=30]
//
// Serves the folder locally, opens index.html?render=1 (no controls, stage fills the window, captions on),
// steps the timeline with window.seekTo, screenshots each frame and pipes them to ffmpeg. The video opens on
// the cover for 1.5 s (?render=1&cover=1), then plays with the voice. Also writes <out>-cover.png.
// Needs Google Chrome, ffmpeg and Node 22+.
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, extname, resolve } from 'node:path';

const [dir, out, w = '1920', f = '30'] = process.argv.slice(2);
if (!dir || !out) { console.error('usage: render-mp4.mjs <folder> <out.mp4> [width] [fps]'); process.exit(2); }
const W = +w, H = Math.round(W * 9 / 16), FPS = +f, COVER = 1.5;
const root = resolve(dir);
const types = { '.html': 'text/html', '.mp3': 'audio/mpeg', '.jpg': 'image/jpeg', '.png': 'image/png', '.json': 'application/json' };
const server = createServer((req, res) => {
  const p = join(root, decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '') || 'index.html');
  if (!p.startsWith(root) || !existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[extname(p)] || 'application/octet-stream' }); res.end(readFileSync(p));
}).listen(0);
const base = `http://127.0.0.1:${server.address().port}/index.html`;

const port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--disable-gpu', '--hide-scrollbars',
  `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'render-'))}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let tg;
for (let i = 0; i < 50 && !tg; i++) { await sleep(200); try { tg = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); } catch {} }
const ws = new WebSocket(tg.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); if (pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
const send = (method, params = {}) => new Promise(r => { pend.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
const evalJs = async e => (await send('Runtime.evaluate', { expression: e, returnByValue: true, awaitPromise: true })).result?.result?.value;
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
async function open(url) { await send('Page.navigate', { url: 'about:blank' }); await sleep(300); await send('Page.navigate', { url }); for (let i = 0; i < 100; i++) { await sleep(100); if (await evalJs("document.documentElement.dataset.ready==='1'")) break; } await sleep(400); }
const shot = async () => Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: 92 })).result.data, 'base64');

await open(base + '?render=1&cover=1');
const cover = await shot();
writeFileSync(out.replace(/\.mp4$/, '') + '-cover.png', Buffer.from((await send('Page.captureScreenshot', { format: 'png' })).result.data, 'base64'));
await open(base + '?render=1');
const dur = await evalJs('window.scenes[window.scenes.length-1].t1');
const frames = Math.ceil(dur * FPS);
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-i', join(root, 'voiceover.mp3'), '-filter_complex', `[1:a]adelay=${COVER * 1000}:all=1,apad[a]`, '-map', '0:v', '-map', '[a]', '-shortest',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const write = b => new Promise(r => ff.stdin.write(b) ? r() : ff.stdin.once('drain', r));
for (let i = 0; i < COVER * FPS; i++) await write(cover);
const t0 = Date.now();
for (let i = 0; i < frames; i++) {
  await evalJs(`window.seekTo(${(i / FPS).toFixed(4)})`);
  await write(await shot());
  if (i % (FPS * 10) === 0) console.log(`  ${(i / FPS).toFixed(0)}s / ${dur.toFixed(0)}s  (${((Date.now() - t0) / 1000).toFixed(0)}s elapsed)`);
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
chrome.kill(); server.close();
console.log('wrote', out, `${frames} frames + ${COVER}s cover at ${W}x${H}, ${FPS} fps`);
process.exit(0);
