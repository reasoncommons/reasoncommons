H1='Have better discussions. Make better plans.'
SUB='There is a proven way to think through hard questions: lay out the reasoning as a tree. Industry has used it for decades, but rarely anyone else, because the trees took an expert to build and keep up. AI changes that.'
SUB2='Reason Commons brings the method to the AI you already use, for your own thinking and your team’s.'
BR='<span class="brace" aria-hidden="true"><svg viewBox="0 0 14 100" preserveAspectRatio="none"><path d="M13 0 C7 0 7 3 7 8 V42 C7 47 5 50 1 50 C5 50 7 53 7 58 V92 C7 97 7 100 13 100" fill="none" stroke="currentColor" stroke-width="1.2" vector-effect="non-scaling-stroke"/></svg></span>'
FS=f'''<div class="spec fs"><div class="nav"><b>Reason Commons</b><span>Skills · Guide · Blog · About</span></div>
<div class="hero"><div><h1>{H1}</h1><p class="sub">{SUB}</p><p class="sub2">{SUB2}</p><a class="go" href="#dec-dirs">See how it works ↓</a></div>
<figure class="plate"><img src="{{{{encyc}}}}" alt="Detail of the Encyclopédie's figured system of human knowledge, 1751: Logic branching through braces into the arts of thinking, remembering and communicating."><figcaption>Système figuré des connoissances humaines, 1751</figcaption></figure></div>
<div class="fig"><span class="vert">Question</span><div class="root">How fast should we go with AI?</div>{BR}<div class="kids">
<div class="kid"><span class="q">How big is the risk?</span><span class="dots"></span><span class="st diff">◆ views differ</span></div>
<div class="kid"><span class="q">Can the race be slowed?</span><span class="dots"></span><span class="st diff">◆ views differ</span></div>
<div class="kid"><span class="q">Who should decide?</span><span class="dots"></span><span class="st">open</span></div></div>
<p class="figcap">Fig. I · A question, laid out. Illustrative.</p></div></div>'''
CF=f'''<div class="spec cf"><div class="nav"><span class="mono">Reason Commons</span><span class="mono">Skills · Guide · Blog · About</span></div>
<div class="hero"><div><h1>Have better discussions. <em>Make better plans.</em></h1><p class="sub">{SUB}</p><p class="sub2">{SUB2}</p><a class="go mono" href="#dec-dirs">See how it works ↓</a></div>
<div class="figure"><span class="t-root">How fast should we go with AI?</span><ul class="t-kids">
<li><span class="node">How big is the risk?</span><span class="lead mono">◆ views differ</span></li>
<li><span class="node">Can the race be slowed?</span><span class="lead mono">◆ views differ</span></li>
<li><span class="node">Who should decide?</span><span class="lead open mono">open</span></li></ul>
<p class="figcap mono">Fig. 1 — a question, laid out · <b>◆ views differ</b> · illustrative</p></div></div></div>'''
PS=f'''<div class="spec ps"><div class="nav"><b><i></i>REASON COMMONS</b><span>Skills Guide Blog About</span></div>
<div class="hero"><div class="copy"><span class="count mono">00 / the method</span><h1>{H1}</h1><p class="sub">{SUB}</p><p class="sub2">{SUB2}</p><a class="go" href="#dec-dirs">See how it works ↓</a></div>
<div class="stage"><div class="tabs"><span class="on">Tree</span><span>Pushback</span><span>Sources</span></div><h2>One question, three branches.</h2>
<pre>How fast should we go with AI?
├─ How big is the risk?     <span class="d">◆ views differ</span>
├─ Can the race be slowed?  <span class="d">◆ views differ</span>
└─ Who should decide?       <span class="o">open</span></pre>
<p class="foot">Illustrative. The same tree the skill prints in your AI chat.</p></div></div></div>'''
import sys
s=open('dirs.html').read().replace('{{FS}}',FS).replace('{{CF}}',CF).replace('{{PS}}',PS)
open('dirs-built.html','w').write(s)
