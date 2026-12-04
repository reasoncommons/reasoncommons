"""Build the character board section and insert it at the top of the living brief.
usage: python3 board.py <scratchpad> <saved-artifact.html> <out.html>"""
import sys, base64, html

S, SRC, OUT = sys.argv[1:4]

FAMILIES = [
  ("Plain hand", "Simple, warm, a little hand-made: one tree, one idea, natural tones.", [
    ("cohoon", "Hannah Cohoon, <i>The Tree of Life</i>, 1854",
     "one tree, centred, drawn with care rather than skill; fruit as the point of the tree.",
     "the devotional frame and any folk-art pastiche.", "wide"),
    ("darwin", "Charles Darwin, Notebook B, “I think”, 1837",
     "a tree drawn while thinking, with the words still beside it.",
     "the scrawl; nobody should have to decipher us.", ""),
    ("stickchart", "Marshall Islands stick chart (rebbelib), c. 1900",
     "a few bound lines that each mean something; fibre and shell as a palette.",
     "any imitation; it is a living tradition, not a motif.", ""),
  ]),
  ("Lucid colour", "Colour that carries meaning.", [
    ("klee", "Paul Klee, <i>Hauptweg und Nebenwege</i>, 1929",
     "one main way up the middle with byways off it; depth from bands of colour, not boxes and arrows.",
     "the mosaic texture; an art print pasted on a site.", ""),
    ("neurath", "Marie Neurath, <i>Railways Under London</i>, 1948",
     "one idea per picture; a few colours, each with a job; a question to the reader at the foot.",
     "the 1950s nostalgia.", ""),
    ("afklint", "Hilma af Klint, <i>Tree of Knowledge</i>, No. 1, 1913–15",
     "soft washes on a symmetrical, growing form: knowledge as a living thing.",
     "the esoteric symbols.", ""),
  ]),
  ("Cabinet of curiosities", "Old plates, serif type, cream paper: thinking with a long history.", [
    ("encyc", "Encyclopédie, <i>Système figuré</i>, 1751 (detail)",
     "a whole field set as one tree in type, braces for branches.",
     "the density as a first view; too much to take in at once.", "wide"),
    ("humboldt", "Humboldt and Bonpland, <i>Naturgemälde</i>, 1807 (detail)",
     "one big picture carrying the whole case, the notes written onto the mountain itself.",
     "the small print; nobody should need a magnifier.", ""),
    ("talmud", "Talmud, Berakhot 2a, Vilna edition",
     "a discussion on one page: the text in the middle, voices around it, each in its place.",
     "the wall of text.", ""),
  ]),
  ("The working drawing", "Paper, type and diagram: a page still being worked on.", [
    ("massin", "Massin, <i>La Cantatrice chauve</i>, 1964",
     "who said what as a fact of the page: each voice in its own type, set where it was spoken.",
     "the shouting; we are quieter than Ionesco.", "wide"),
    ("gaines", "Charles Gaines, <i>Working Drawings for Numbers and Trees #5</i>, 1989–90 (detail)",
     "a real tree plotted in handwritten numbers on graph paper: a system laid over something alive, close kin to an ASCII tree.",
     "a whole sheet of digits as a first view.", ""),
    ("makingsoftware", "Making Software, a diagram",
     "technical but warm: mono labels on leader lines, a little colour where it explains.",
     "the exploded-isometric showmanship.", ""),
  ]),
]

def data_uri(slug):
    with open(f"{S}/final/{slug}.jpg", "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()

parts = ['''
<style>
/* Character board (Dec 2026, round 2): four groups of large pictures */
.cb-intro{font-size:17px;max-width:64ch;color:var(--muted);margin:10px 0 0}
.cb-fam{padding:34px 0 8px}
.cb-fam+.cb-fam{border-top:1px solid var(--rule);margin-top:30px}
.cb-fam h3{font-family:var(--literata);font-weight:500;font-size:clamp(22px,2.6vw,28px);margin:0}
.cb-fam .gist{color:var(--muted);margin:6px 0 24px;max-width:62ch}
.cb-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:44px 32px;align-items:start}
.cb-grid figure{margin:0;min-width:0}
.cb-grid figure.wide{grid-column:1/-1}
.cb-grid.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.cb-grid img{display:block;width:100%;height:auto;border:1px solid var(--rule);background:var(--paper-2)}
.cb-grid .who{display:block;margin-top:12px;font-weight:600;font-size:15px}
.cb-grid .who i{font-weight:600}
.cb-grid .take,.cb-grid .leave{display:block;margin-top:4px;font-size:14.5px;max-width:62ch}
.cb-grid .take::before{content:"take → ";color:var(--mark);font-family:var(--mono);font-size:12px}
.cb-grid .leave{color:var(--muted)}
.cb-grid .leave::before{content:"leave → ";font-family:var(--mono);font-size:12px}
.cb-ask{margin-top:40px}
@media (max-width:760px){.cb-grid,.cb-grid.three{grid-template-columns:minmax(0,1fr)}}
</style>
<header class="dec-hero" id="character">
  <div class="label">4 December 2026 · round 2 · pictures for your reaction</div>
  <h1>Where could the character come from?</h1>
  <p class="cb-intro">You said the current design is fine but has no character, and that the answer could be art as much as websites. Here are twelve pictures in four groups, from painting, old books, craft and the web, each with what to take and what to leave. They are pictures, not designs: the feel and a first home page come after you react.</p>
</header>
<section id="character-board">
''']
for name, gist, items in FAMILIES:
    cols = ' three' if all(not i[4] for i in items) and len(items)==3 else ''
    parts.append(f'<div class="cb-fam"><h3>{name}</h3><p class="gist">{gist}</p><div class="cb-grid{cols}">')
    for slug, who, take, leave, span in items:
        alt = html.escape(html.unescape(who.replace("<i>", "").replace("</i>", "")))
        parts.append(f'<figure class="{span}"><img src="{data_uri(slug)}" alt="{alt}" loading="lazy"><span class="who">{who}</span><span class="take">{take}</span><span class="leave">{leave}</span></figure>')
    parts.append('</div></div>')
parts.append('''<div class="ask cb-ask"><b>Your reaction</b><p>Which groups pull at you, and which single pictures? Say “more like this” or “not this” against any of them. I’ll widen where you point, then show the feel and two or three designs for the top of the home page, drawn from what you pick.</p></div>
</section>
''')
section = "".join(parts)

page = open(SRC, encoding="utf-8").read()
mast_old = '<span class="label">Draft 3 · 4 Dec 2026 · stage 2: a first home page, and the mood board</span></div>'
assert page.count(mast_old) == 1
page = page.replace(mast_old, '<span class="label">Draft 4 · 4 Dec 2026 · character board, newest first</span></div>' + section)
open(OUT, "w", encoding="utf-8").write(page)
print(len(page))
