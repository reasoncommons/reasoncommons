"""Generate throughput page images into website/images/throughput/."""
import random
from pathlib import Path

OUT = Path("/Users/rgrp/src/reasoncommons/reasoncommons/website/images/throughput")
OUT.mkdir(parents=True, exist_ok=True)

BG, FG, GREEN, RED, MUTED, RULE = "#f6f6f3", "#1c1c1a", "#2c6a3b", "#b94124", "#66665f", "#d8d8d1"
SANS = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------- 1. Hero: the production line ----------
def hero():
    W, H, cy = 1200, 630, 340
    segs = [("Check-in", 60), ("Triage", 45), ("Doctor", 20), ("Pharmacy", 50), ("Follow-up", 40)]
    x0, sw = 120, 152
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A clinic drawn as a production line of five stations. Check-in can handle 60 patients a day, triage 45, the doctor 20, pharmacy 50, follow-up 40. Patients pile up before the doctor, and only 20 a day come out the end: that rate is the throughput.">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<text x="60" y="78" font-family="{SANS}" font-size="20" font-weight="700" letter-spacing="3" fill="{GREEN}">THROUGHPUT</text>',
         f'<text x="60" y="128" font-family="{SERIF}" font-size="42" fill="{FG}">What counts as progress: what comes out the end</text>']
    # arrival arrow
    p.append(f'<line x1="40" y1="{cy}" x2="{x0-8}" y2="{cy}" stroke="{MUTED}" stroke-width="3"/>')
    p.append(f'<path d="M{x0-8},{cy-8} L{x0+4},{cy} L{x0-8},{cy+8} Z" fill="{MUTED}"/>')
    p.append(f'<text x="40" y="{cy-22}" font-family="{SANS}" font-size="17" fill="{MUTED}">patients</text>')
    p.append(f'<text x="40" y="{cy-4-22+42+18}" font-family="{SANS}" font-size="17" fill="{MUTED}"></text>')
    rnd = random.Random(4)
    for i, (name, cap) in enumerate(segs):
        x = x0 + i * sw
        h = cap * 3
        y = cy - h / 2
        is_c = name == "Doctor"
        fill = "#f3ddd6" if is_c else "#e8e8e1"
        stroke = RED if is_c else FG
        p.append(f'<rect x="{x}" y="{y}" width="{sw}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{3 if is_c else 2}"/>')
        lc = RED if is_c else FG
        p.append(f'<text x="{x+sw/2}" y="{cy+118}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="600" fill="{lc}">{name}</text>')
        p.append(f'<text x="{x+sw/2}" y="{cy+144}" text-anchor="middle" font-family="{SANS}" font-size="17" fill="{MUTED}">could do {cap} a day</text>')
        if is_c:
            p.append(f'<text x="{x+sw/2}" y="{cy+170}" text-anchor="middle" font-family="{SANS}" font-size="16" font-style="italic" fill="{RED}">the constraint</text>')
    # dots: pile-up in triage, single file through doctor, sparse after
    tx = x0 + sw  # triage start
    for k in range(70):
        dx = rnd.uniform(tx + 50, tx + sw - 9)
        dy = rnd.uniform(cy - 60, cy + 60)
        p.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="6" fill="{FG}" opacity="0.8"/>')
    for k in range(12):
        dx = x0 + rnd.uniform(14, sw - 14)
        dy = rnd.uniform(cy - 75, cy + 75)
        p.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="6" fill="{FG}" opacity="0.8"/>')
    for k in range(9):
        p.append(f'<circle cx="{x0 + 2*sw + 14 + k*15.5:.1f}" cy="{cy}" r="6" fill="{FG}" opacity="0.8"/>')
    for k in range(4):
        p.append(f'<circle cx="{x0 + 3*sw + 18 + k*38:.1f}" cy="{cy}" r="6" fill="{FG}" opacity="0.8"/>')
    for k in range(3):
        p.append(f'<circle cx="{x0 + 4*sw + 26 + k*44:.1f}" cy="{cy}" r="6" fill="{FG}" opacity="0.8"/>')
    # queue label
    p.append(f'<text x="{tx+sw/2+22}" y="{cy-84}" text-anchor="middle" font-family="{SANS}" font-size="16" font-style="italic" fill="{MUTED}">waiting</text>')
    # exit arrow + number
    ex = x0 + 5 * sw
    p.append(f'<line x1="{ex}" y1="{cy}" x2="{ex+92}" y2="{cy}" stroke="{GREEN}" stroke-width="10"/>')
    p.append(f'<path d="M{ex+88},{cy-20} L{ex+118},{cy} L{ex+88},{cy+20} Z" fill="{GREEN}"/>')
    nx = ex + 140
    p.append(f'<text x="{nx}" y="{cy+22}" font-family="{SERIF}" font-size="88" font-weight="700" fill="{GREEN}">20</text>')
    p.append(f'<text x="{nx}" y="{cy+56}" font-family="{SANS}" font-size="19" fill="{GREEN}">patients seen</text>')
    p.append(f'<text x="{nx}" y="{cy+80}" font-family="{SANS}" font-size="19" fill="{GREEN}">a day</text>')
    p.append(f'<text x="60" y="{H-42}" font-family="{SANS}" font-size="21" fill="{MUTED}">However hard the others work, the clinic produces twenty a day: the narrowest step sets the number.</text>')
    p.append("</svg>")
    return "\n".join(p)


# ---------- 2. How throughput relates to the rest ----------
def box(x, y, w, h, title, lines, stroke=FG, fill="#ffffff", title_fill=FG, dash=None, tsize=19):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"{d}/>',
         f'<text x="{x+w/2}" y="{y+30}" text-anchor="middle" font-family="{SANS}" font-size="{tsize}" font-weight="700" fill="{title_fill}">{esc(title)}</text>']
    for i, ln in enumerate(lines):
        s.append(f'<text x="{x+w/2}" y="{y+54+i*21}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{MUTED}">{esc(ln)}</text>')
    return "\n".join(s)


def arrow_down(x, y1, y2, label, color=FG):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-10}" stroke="{color}" stroke-width="2.5"/>'
            f'<path d="M{x-7},{y2-12} L{x},{y2} L{x+7},{y2-12} Z" fill="{color}"/>'
            f'<text x="{x+14}" y="{(y1+y2)/2+5}" font-family="{SANS}" font-size="16" font-style="italic" fill="{MUTED}">{esc(label)}</text>')


def relations():
    W, H = 900, 640
    cx, bw = 300, 300
    bx = cx - bw / 2
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="How throughput fits with the rest. The goal is what you are for. Throughput says how you would know you are getting more of it. The constraint is what most limits throughput, and changes are aimed at the constraint. To one side, busy activity looks like progress but is not counted; floors set what throughput must never cost; and where progress cannot be counted, problems easing stand in for it.">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    ys = [30, 185, 340, 495]
    p.append(box(bx, ys[0], bw, 100, "Goal", ["what the group is for"]))
    p.append(box(bx, ys[1], bw, 100, "Throughput", ["what counts as progress,", "and how fast it comes"], stroke=GREEN, fill="#e7f0e8", title_fill=GREEN))
    p.append(box(bx, ys[2], bw, 100, "Constraint", ["what most limits throughput"], stroke=RED, fill="#f7e6e0", title_fill=RED))
    p.append(box(bx, ys[3], bw, 100, "Changes", ["aimed at the constraint,", "judged by throughput"]))
    p.append(arrow_down(cx, ys[0]+100, ys[1], "how would we know?"))
    p.append(arrow_down(cx, ys[1]+100, ys[2], "what holds it back?"))
    p.append(arrow_down(cx, ys[2]+100, ys[3], "what do we change?"))
    # feedback arc: changes -> throughput (did it go up?)
    p.append(f'<path d="M{bx},{ys[3]+50} C{bx-110},{ys[3]+50} {bx-110},{ys[1]+50} {bx-6},{ys[1]+50}" fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-dasharray="7 5"/>')
    p.append(f'<path d="M{bx-14},{ys[1]+43} L{bx},{ys[1]+50} L{bx-14},{ys[1]+57} Z" fill="{GREEN}"/>')
    p.append(f'<text x="{bx-108}" y="{(ys[1]+ys[3])/2+100}" font-family="{SANS}" font-size="16" font-style="italic" fill="{GREEN}" transform="rotate(-90 {bx-108} {(ys[1]+ys[3])/2+100})">did it go up?</text>')
    # side boxes
    sx, sw2 = 560, 310
    p.append(box(sx, 120, sw2, 92, "Activity", ["events held, posts written:", "looks like progress, isn't counted"], dash="6 5"))
    p.append(box(sx, 250, sw2, 92, "Floors", ["what it must never cost:", "wellbeing, quality, the uncountable"]))
    p.append(box(sx, 380, sw2, 92, "Problems easing", ["when progress can't be counted,", "watch what's going wrong fade"]))
    # connectors to throughput
    tyc = ys[1] + 50
    p.append(f'<line x1="{sx}" y1="166" x2="{bx+bw+8}" y2="{tyc-18}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 5"/>')
    p.append(f'<text x="{(sx+bx+bw)/2-14}" y="{(166+tyc-18)/2-8}" font-family="{SANS}" font-size="22" font-weight="700" fill="{RED}">×</text>')
    p.append(f'<line x1="{sx}" y1="296" x2="{bx+bw+8}" y2="{tyc+8}" stroke="{MUTED}" stroke-width="2"/>')
    p.append(f'<line x1="{sx}" y1="426" x2="{bx+bw+8}" y2="{tyc+30}" stroke="{MUTED}" stroke-width="2"/>')
    p.append(f'<text x="{sx}" y="{H-60}" font-family="{SANS}" font-size="15" fill="{MUTED}">Throughput is a stand-in for the goal,</text>')
    p.append(f'<text x="{sx}" y="{H-40}" font-family="{SANS}" font-size="15" fill="{MUTED}">not the goal. Revisit it when it pulls wrong.</text>')
    p.append("</svg>")
    return "\n".join(p)


# ---------- 3. Counted at the edge ----------
def edge():
    W, H = 900, 380
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Throughput is counted at the edge. Inside the system, forms filed, meetings held and patients moved between rooms are just work moving around. Only what crosses the boundary to the people the system is for counts as throughput.">',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<rect x="30" y="40" width="520" height="300" rx="18" fill="#ffffff" stroke="{FG}" stroke-width="2"/>',
         f'<text x="54" y="74" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="2" fill="{MUTED}">INSIDE THE SYSTEM</text>']
    items = [(70, 110, "forms filed"), (300, 120, "meetings held"), (90, 230, "patients moved"), (320, 250, "reports written")]
    for x, y, t in items:
        p.append(f'<rect x="{x}" y="{y}" width="170" height="44" rx="8" fill="#ededE7" stroke="{RULE}" stroke-width="2"/>')
        p.append(f'<text x="{x+85}" y="{y+28}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{MUTED}">{t}</text>')
    # internal circulating arrows (grey)
    for (x1, y1, x2, y2) in [(240, 132, 296, 140), (380, 166, 300, 236), (175, 226, 160, 160), (260, 260, 316, 268)]:
        p.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RULE}" stroke-width="3"/>')
    p.append(f'<text x="290" y="320" text-anchor="middle" font-family="{SANS}" font-size="15" font-style="italic" fill="{MUTED}">work moving around: not counted</text>')
    # crossing arrows
    for y in (150, 190, 230):
        p.append(f'<line x1="500" y1="{y}" x2="660" y2="{y}" stroke="{GREEN}" stroke-width="4"/>')
        p.append(f'<path d="M656,{y-9} L672,{y} L656,{y+9} Z" fill="{GREEN}"/>')
    p.append(f'<line x1="550" y1="110" x2="550" y2="270" stroke="{GREEN}" stroke-width="3" stroke-dasharray="5 5"/>')
    p.append(f'<text x="560" y="100" font-family="{SANS}" font-size="16" font-weight="700" fill="{GREEN}">counted here</text>')
    # people
    for i, y in enumerate((150, 190, 230)):
        px = 700 + (i % 2) * 22
        p.append(f'<circle cx="{px}" cy="{y-8}" r="8" fill="{FG}"/>')
        p.append(f'<path d="M{px-11},{y+14} Q{px},{y-4} {px+11},{y+14} Z" fill="{FG}"/>')
    p.append(f'<text x="680" y="290" font-family="{SANS}" font-size="17" font-weight="600" fill="{FG}">the people it is for</text>')
    p.append(f'<text x="680" y="312" font-family="{SANS}" font-size="15" fill="{MUTED}">patients seen, families housed,</text>')
    p.append(f'<text x="680" y="331" font-family="{SANS}" font-size="15" fill="{MUTED}">people who keep a practice</text>')
    p.append("</svg>")
    return "\n".join(p)


(OUT / "production-line.svg").write_text(hero())
(OUT / "how-it-fits.svg").write_text(relations())
(OUT / "counted-at-the-edge.svg").write_text(edge())
print("ok")
