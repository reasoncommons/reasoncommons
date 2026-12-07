"""Give an explainer player its own cover, and a render mode for making an MP4.

  python3 player-cover.py <player index.html> "<kicker>" "<title>" "<subtitle>" [left-head.png right-head.png]

Cover: before Play, the player shows the painted tree, the explainer's own title and subtitle, and
the Play button, with the Reason Commons line at the foot, so each explainer is recognisable before it
starts. Two optional cut-out heads (files beside index.html) stand either side of the tree. Render mode (?render=1) hides
the controls and fills the window with the stage, for render-mp4.mjs; ?render=1&cover=1 shows the cover.
Safe to re-run: it replaces an earlier cover.
"""
import re, sys, html

p, kicker, title, sub = sys.argv[1:5]
heads = sys.argv[5:7]
h = open(p).read()
h = re.sub(r'\n/\*COVER-CSS-START\*/.*?/\*COVER-CSS-END\*/', '', h, flags=re.S)
h = re.sub(r'\n    <!--COVER-START-->.*?<!--COVER-END-->', '', h, flags=re.S)
h = re.sub(r'\n/\*COVER-JS-START\*/.*?/\*COVER-JS-END\*/', '', h, flags=re.S)

css = '''
/*COVER-CSS-START*/
.cover{position:absolute;inset:0;z-index:6;background:var(--paper);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:1.1cqw;padding:3cqw 8cqw}
.cover img{width:21cqw;height:auto;mix-blend-mode:multiply;filter:brightness(1.1);-webkit-mask-image:radial-gradient(ellipse at center,#000 55%,transparent 72%);mask-image:radial-gradient(ellipse at center,#000 55%,transparent 72%);margin-bottom:.4cqw}
.cover .pics{display:flex;align-items:center;justify-content:center;gap:2.5cqw}
.cover .pics img.hd{width:auto;height:13.5cqw;mix-blend-mode:normal;filter:none;-webkit-mask-image:none;mask-image:none;margin:0}
.cover .foot{font-family:var(--serif);font-size:1.75cqw;margin:1cqw 0 0;color:var(--muted)}
.cover .foot b{font-weight:500;color:var(--ink)}
.cover .ck{font-family:var(--mono);font-size:1.35cqw;letter-spacing:.05em;color:var(--muted);margin:0}
.cover h1{font-family:var(--serif);font-weight:500;font-size:4.7cqw;line-height:1.08;margin:0;text-wrap:balance;color:var(--ink)}
.cover p.sub{font-family:var(--serif);font-style:italic;font-size:2.2cqw;line-height:1.3;margin:0;color:var(--ink);text-wrap:balance}
.cover[hidden]{display:none}
.cover .startbtn{position:static;margin:1.4cqw 0 0;font-size:clamp(16px,2.1cqw,30px)}
.render .player{width:100vw}
.render .ctl,.render .bar,.render .grain,.render .startbtn{display:none!important}
/*COVER-CSS-END*/'''
assert '.bar{height:16px;' in h
h = h.replace('.bar{height:16px;', css.strip('\n') + '\n.bar{height:16px;', 1)

btn = re.search(r'\n    <button class="startbtn" id="start" type="button" hidden>.*?</button>', h, re.S)
if btn: h = h.replace(btn.group(0), '')
cover = ('\n    <!--COVER-START--><div class="cover" id="cover" hidden>'
         + (f'<div class="pics"><img class="hd" src="{heads[0]}" alt=""><img src="cohoon-page.jpg" alt=""><img class="hd" src="{heads[1]}" alt=""></div>'
            if len(heads) == 2 else '<img src="cohoon-page.jpg" alt="">') +
         f'<p class="ck">{html.escape(kicker)}</p><h1>{html.escape(title)}</h1><p class="sub">{html.escape(sub)}</p>'
         '<button class="startbtn" id="start" type="button">▶ Play<small>with sound and captions</small></button>'
         '<p class="foot"><b>Reason Commons</b> · Have better discussions. Make better plans.</p>'
         '</div><!--COVER-END-->')
h = h.replace('\n  </div>\n  <div class="grain"></div>', cover + '\n  </div>\n  <div class="grain"></div>', 1)

js = '''
/*COVER-JS-START*/
var RENDER=params.has('render');
if(RENDER){document.documentElement.classList.add('render');}
/*COVER-JS-END*/'''
a = "if(RM) document.documentElement.classList.add('rm');"
assert a in h
h = h.replace(a, a + js, 1)

# start: the cover replaces the bare play button; render mode opens paused, without audio
old = re.search(r"  else if\(RM\)\{show\(0\);\}\n  else\{var sb=document.getElementById\('start'\);.*?\n.*?\}\n", h)
if old: h = h.replace(old.group(0), """  else if(RM){show(0);}
  else if(RENDER){show(0);pause();if(params.has('cover'))document.getElementById('cover').hidden=false;}
  else{var sb=document.getElementById('start'),cv=document.getElementById('cover');show(DUR);playBtn.textContent='play';cv.hidden=false;
    sb.onclick=function(e){e.stopPropagation();cv.hidden=true;show(0);play();};}
""")
h = h.replace("document.getElementById('start').hidden=true;", "document.getElementById('cover').hidden=true;")
h = h.replace("  setupAudio();\n", "  if(!RENDER)setupAudio();\n", 1)
open(p, 'w').write(h)
print('cover set:', title)
