import os, sys, json, re, base64, urllib.request
src = open(sys.argv[1]).read()
paras = re.search(r'## Script\n\n(.*?)\n\n## Pictures', src, re.S).group(1).split('\n\n')
paras = [p for p in paras if not p.startswith('Each paragraph is')]
text = '\n\n'.join(p.replace('*', '') for p in paras)
VOICE = sys.argv[3] if len(sys.argv) > 3 else "bSejVudMAWpp0CYSD7co"
MODEL = sys.argv[4] if len(sys.argv) > 4 else "eleven_multilingual_v2"
body = {"text": text, "model_id": MODEL,
        "voice_settings": {"stability": float(os.environ.get("STAB", "0.5")), "similarity_boost": 0.8, "style": 0.0, "use_speaker_boost": True, "speed": float(os.environ.get("SPEED", "1.0"))}}
req = urllib.request.Request(
    "https://api.elevenlabs.io/v1/text-to-speech/" + VOICE + "/with-timestamps?output_format=mp3_44100_128",
    data=json.dumps(body).encode(), headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
try:
    r = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read()[:400]); sys.exit(1)
open(sys.argv[2] + '/voiceover.mp3', 'wb').write(base64.b64decode(r["audio_base64"]))
al = r["alignment"]
json.dump({"text": text, "alignment": al}, open(sys.argv[2] + '/alignment.json', 'w'))
print("chars", len(al["characters"]), "duration", al["character_end_times_seconds"][-1])
