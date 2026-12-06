"""Re-time the animation to a voice take.

  python3 make-timing.py alignment.json      (alignment.json comes from voice-take.py)

Finds when each anchor phrase is spoken and rewrites the TIMING block in index.html: `A` (anchor times,
which the timeline is written against) and `CAPS` (the script as captions). Also writes voiceover.json.
A new take, or a small script edit that keeps the anchor phrases, needs only this script re-run.
"""
import json, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(sys.argv[1])); t = d['text']; a = d['alignment']
st = a['character_start_times_seconds']; en = a['character_end_times_seconds']
assert ''.join(a['characters']) == t
ANCHORS = {'exchange': 'had a long public', 'disagree': 'And they disagree', 'alexOdds': 'Alexander thinks there', 'pinkFar': 'Pinker thinks that', 'essays': 'They set out', 'words': 'over twenty thousand', 'both': 'Both know exactly', 'restOfUs': 'for the rest of us',
  'pull': "So let's pull", 'how': 'how each of them answers',
  'q1': 'First, does being', 'q1p': 'Pinker says no, intelligence', 'q1a': 'Alexander says AI will', 'q2': 'Second, could an AI', 'q2p': 'Pinker says those drives', 'q2a': 'Alexander says almost',
  'q3': 'Third, could AI', 'q3p': 'Pinker says control', 'q3a': 'Alexander says the money', 'q4': 'Fourth, can anyone', 'q4p': 'Pinker calls these', 'q4a': 'Alexander says an honest',
  'q5': 'And fifth', 'q5p': 'Pinker thinks it breeds', 'q5a': "Alexander thinks it's", 'laid': 'Laid out like this', 'split': 'where their paths split', 'ask': 'ask yourself', 'tree': "That's what a tree",
  'ownTeam': 'in your own team', 'thatsRC': "That's Reason Commons", 'discussions': 'Have better discussions', 'plans': 'Make better plans'}
A = {}
for k, ph in ANCHORS.items():
    i = t.find(ph); assert i >= 0 and t.find(ph, i + 1) < 0, 'anchor phrase missing or repeated: ' + ph
    A[k] = round(st[i], 2)
assert list(A.values()) == sorted(A.values()), 'anchors out of order'
A['end'] = round(en[-1], 2)

caps = []
for m in re.finditer(r'[^.?!\n]+[.?!]', t):
    i, j = m.start(), m.end()
    while t[i].isspace(): i += 1
    parts = [(i, j)]
    if j - i > 78:                                   # split a long sentence at the comma nearest its middle
        cs = [k for k in range(i + 25, j - 25) if t[k] == ',']
        if cs:
            c = min(cs, key=lambda k: abs(k - (i + j) / 2)); parts = [(i, c + 1), (c + 2, j)]
    for x, y in parts: caps.append([round(st[x], 2), round(en[y - 1], 2), t[x:y].strip()])
for k, c in enumerate(caps): c[1] = round(caps[k + 1][0] - .05, 2) if k + 1 < len(caps) else round(c[1] + 1.6, 2)

block = '/*TIMING-START (written by make-timing.py; do not edit by hand)*/\n  var A=' + json.dumps(A) + ';\n  var CAPS=' + json.dumps(caps, ensure_ascii=False) + ';\n  /*TIMING-END*/'
p = os.path.join(here, 'index.html'); h = open(p).read()
h, n = re.subn(r'/\*TIMING-START.*?/\*TIMING-END\*/', lambda _: block, h, flags=re.S); assert n == 1
open(p, 'w').write(h)
json.dump([{'start': c[0], 'end': c[1], 'text': c[2]} for c in caps], open(os.path.join(here, 'voiceover.json'), 'w'), indent=1, ensure_ascii=False)
print(len(A), 'anchors,', len(caps), 'captions, audio', A['end'], 's')
