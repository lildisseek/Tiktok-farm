"""Build output/Preview.html: one standalone file (transparent VP9 WebM with audio embedded as base64).
Usage: python3 tools/make_preview.py  (after output/WinDrop-Drops-3D-Alpha.mov exists)"""
import base64, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
mov, webm = root / 'output/WinDrop-Drops-3D-Alpha.mov', root / 'output/.preview.webm'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-c:v', 'prores', '-i', str(mov), '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '4600k',
                '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', '-auto-alt-ref', '0', '-c:a', 'libopus', '-b:a', '160k', str(webm)], check=True)
b64 = base64.b64encode(webm.read_bytes()).decode()
webm.unlink()
html = r'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>WinDrop · Drops 3D — просмотр</title>
<style>
  :root{--bg:#eef1f6;--fg:#071020}
  *{box-sizing:border-box} body{margin:0;font:14px/1.4 system-ui,sans-serif;background:#1b1f2a;color:#e8ecf5;display:flex;flex-direction:column;align-items:center;min-height:100vh}
  #stage{position:relative;flex:1;width:100%;display:flex;align-items:center;justify-content:center;padding:12px}
  #wrap{position:relative;height:min(78vh,1920px);aspect-ratio:9/16;border-radius:10px;overflow:hidden;background:var(--bg)}
  #wrap.checker{background:conic-gradient(#cfd5df 25%,#f4f6fa 0 50%,#cfd5df 0 75%,#f4f6fa 0) 0 0/32px 32px}
  canvas{position:absolute;inset:0;width:100%;height:100%}
  #bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;justify-content:center;padding:10px 14px 16px;width:min(900px,100%)}
  button{background:#2b3346;color:#fff;border:0;border-radius:8px;padding:7px 12px;cursor:pointer;font:inherit}
  button.on{background:#3263EA} input[type=range]{flex:1;min-width:220px}
  #fr{font-variant-numeric:tabular-nums;min-width:150px;text-align:right}
  #note{opacity:.7;font-size:12px;padding:0 14px 12px;text-align:center}
</style></head><body>
<div id="stage"><div id="wrap"><canvas id="cv"></canvas></div></div>
<div id="bar">
  <button id="play">▶ Играть</button>
  <input id="seek" type="range" min="0" max="407" step="1" value="0">
  <span id="fr">кадр 0 / 407</span>
  <button data-bg="light" class="on">Светлый</button><button data-bg="dark">Тёмный</button><button data-bg="checker">Шахматка</button><button data-bg="video">Зелёный ключ</button>
</div>
<div id="note">60 fps · 408 кадров · 6,8 с · кадр = время × 60. Пробел — пауза, ← → — по кадру. Прозрачность видна в Chrome, Edge и Firefox.</div>
<video id="v" playsinline preload="auto" style="display:none" src="data:video/webm;base64,__B64__"></video>
<script>
const FPS=60, N=408, v=document.getElementById('v'), cv=document.getElementById('cv'), cx=cv.getContext('2d');
const wrap=document.getElementById('wrap'), seek=document.getElementById('seek'), fr=document.getElementById('fr'), play=document.getElementById('play');
let bg='light', raf=0;
const BG={light:'#eef1f6',dark:'#0e1016',video:'#00FF00'};
function size(){const r=wrap.getBoundingClientRect(),d=window.devicePixelRatio||1;cv.width=Math.round(r.width*d);cv.height=Math.round(r.height*d);draw();}
new ResizeObserver(size).observe(wrap);
const frameOf=()=>Math.min(N-1,Math.floor(v.currentTime*FPS+1e-3));
function draw(){cx.clearRect(0,0,cv.width,cv.height);if(v.readyState>=2)cx.drawImage(v,0,0,cv.width,cv.height);const f=frameOf();seek.value=f;fr.textContent='кадр '+f+' / '+(N-1)+' · '+(f/FPS).toFixed(3)+' с';}
function loop(){draw();if(!v.paused)raf=requestAnimationFrame(loop);}
function setPlay(p){if(p){if(v.ended||frameOf()>=N-1)v.currentTime=0;v.play();play.textContent='❚❚ Пауза';cancelAnimationFrame(raf);raf=requestAnimationFrame(loop);}else{v.pause();play.textContent='▶ Играть';draw();}}
play.onclick=()=>setPlay(v.paused);
v.addEventListener('ended',()=>{play.textContent='▶ Играть';draw();});
v.addEventListener('seeked',draw);v.addEventListener('loadeddata',draw);
seek.oninput=()=>{v.currentTime=(+seek.value+0.5)/FPS;};
document.addEventListener('visibilitychange',()=>{if(document.hidden&&!v.paused)setPlay(false);});
document.addEventListener('keydown',e=>{if(e.code==='Space'){e.preventDefault();setPlay(v.paused);}if(e.code==='ArrowRight'||e.code==='ArrowLeft'){setPlay(false);const f=Math.max(0,Math.min(N-1,frameOf()+(e.code==='ArrowRight'?1:-1)));v.currentTime=(f+0.5)/FPS;}});
document.querySelectorAll('[data-bg]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-bg]').forEach(x=>x.classList.remove('on'));b.classList.add('on');bg=b.dataset.bg;wrap.classList.toggle('checker',bg==='checker');wrap.style.setProperty('--bg',BG[bg]||'#eef1f6');});
</script></body></html>'''
(root / 'output/Preview.html').write_text(html.replace('__B64__', b64), encoding='utf-8')
print('Preview.html', (root / 'output/Preview.html').stat().st_size, 'bytes')
