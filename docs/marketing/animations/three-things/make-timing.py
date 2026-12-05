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
ANCHORS = {'whatToDo': 'what to do about AI', 'sales': 'how to get more sales', 'heat': 'There is often', 'amazing': 'AI will be amazing',
  'disaster': 'AI could be a disaster', 'marketing': 'we should spend more', 'fix': 'no, we should fix', 'trade': 'We trade',
  'whether': 'So whether', 'team': 'a team', 'society': 'a whole society', 'howCould': 'how could we', 'oldWay': 'Well, there is',
  'fifty': 'Over the last', 'minto': 'Barbara Minto', 'goldratt': 'Eli Goldratt', 'systems': 'drawing on systems',
  'withThis': 'With this approach', 'breakDown': 'break it down', 'instead': 'So instead of', 'walk': 'you walk down',
  'exact': 'the exact place', 'usually': 'Usually', 'catch': 'The catch was', 'days': 'It took days', 'consultants': 'or consultants',
  'soMostly': 'so mostly', 'aiChanged': 'AI has changed', 'atRC': 'At Reason Commons', 'taught': 'taught them to AI',
  'forYou': 'for you and your team', 'youSay': 'You say something', 'hand': 'hand it a document', 'drafts': 'it drafts the tree',
  'clarifies': 'It clarifies', 'keeps': 'keeps track', 'workThrough': 'you work it through', 'opens': 'And then something',
  'agree': 'where you agree', 'differ': 'where you differ, and what', 'explore': 'what to explore', 'keepsGrowing': 'And the tree keeps',
  'nextTime': 'so next time', 'thatsRC': "That's Reason Commons", 'discussions': 'Have better discussions', 'plans': 'Make better plans'}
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
