"""Tạo giọng đọc bằng Qwen3-TTS từ loi/<tập>.json, rồi canh giờ từng từ và khẩu hình.
Dùng: python scripts/giong_qwen.py tap01-v2
Ra: public/voice-<tập>.wav, src/<tập>.json. Mỗi câu được lưu ở models/cau/ nên chạy lại chỉ tạo câu đã đổi."""
import difflib, glob, hashlib, json, os, re, subprocess, sys
import numpy as np, soundfile as sf, torch
from faster_whisper import WhisperModel

SR, LEAD, WPM = 24000, 1.0, 125          # WPM: tốc độ tối đa khi đang nói
EP = sys.argv[1]
LINES = json.load(open(f"loi/{EP}.json")); REF = json.load(open("giong/giong.json"))
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))
NUM = {"practice": "practise", "café": "cafe", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "10": "ten"}
asr = WhisperModel("models/whisper", device="cpu", compute_type="int8", cpu_threads=4)
os.makedirs("models/cau", exist_ok=True)
_m, _p = None, {}

def speak(who, text, seed):
    global _m
    if _m is None:
        from qwen_tts import Qwen3TTSModel
        _m = Qwen3TTSModel.from_pretrained("models/qwen-Base", device_map="cpu", dtype=torch.bfloat16)
    if who not in _p:
        _p[who] = _m.create_voice_clone_prompt(ref_audio=f"giong/{who}.wav", ref_text=REF[who])
    torch.manual_seed(seed)
    w, sr = _m.generate_voice_clone(text=text, language="English", voice_clone_prompt=_p[who])
    assert sr == SR
    return np.asarray(w[0], float)

def trim(w):
    e = np.where(np.abs(w) > .012 * np.abs(w).max() + .002)[0]
    return w[max(0, e[0] - 700): e[-1] + 2200]

def listen(path, text):
    """Nghe lại câu vừa tạo: trả về độ khớp với lời và mốc giờ từng từ."""
    pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"])
    seg, _ = asr.transcribe(np.frombuffer(pcm, np.float32), language="en", word_timestamps=True, beam_size=5, initial_prompt="Linh, Tom, Max.")
    got = [w for s in seg for w in s.words]
    a = [norm(w) for w in text.split()]; b = [NUM.get(norm(w.word), norm(w.word)) for w in got]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); t = [None] * len(a)
    for i, j, n in sm.get_matching_blocks():
        for k in range(n): t[i + k] = got[j + k].start
    return sm.ratio(), t

def fill(t, words, a, b):
    """Từ nào không nghe ra thì chia đều theo độ dài chữ giữa hai mốc đã biết."""
    c = np.cumsum([0] + [len(w) + 1 for w in words]).astype(float); t = [a if t[0] is None or i == 0 else x for i, x in enumerate(t)] if words else t
    k = [i for i, x in enumerate(t) if x is not None]
    return list(np.maximum.accumulate(np.interp(c[:-1], [c[i] for i in k] + [c[-1]], [t[i] for i in k] + [b])))

def snap(w, t, words):
    """Đầu mỗi câu nhỏ (sau . ? !) được bắt vào đúng chỗ tiếng nói bắt đầu lại sau quãng lặng."""
    k = [i + 1 for i, x in enumerate(words[:-1]) if x[-1] in ".?!"]
    if not k: return t
    h = SR // 100; loud = np.array([np.abs(w[i:i + h]).max() for i in range(0, len(w), h)]) > .03 * np.abs(w).max()
    on, run = [], 99
    for i, x in enumerate(loud):
        if x:
            if run >= 10 and i / 100 > .15: on.append((run, i / 100))
            run = 0
        else: run += 1
    if len(on) < len(k): return t
    for i, x in zip(k, sorted(b for _, b in sorted(on, reverse=True)[:len(k)])): t[i] = x
    for i in range(len(t) - 2, -1, -1): t[i] = min(t[i], t[i + 1] - .06)
    return [max(0, x) for x in t]

aud, n, out = [np.zeros(int(LEAD * SR))], int(LEAD * SR), []
for L in LINES:
    who = {"N": "LINH", "NARRATOR": "LINH"}.get(L["who"], L["who"]); text = L["text"]; words = text.split()
    f = "models/cau/" + hashlib.md5((who + text + str(os.path.getsize(f"giong/{who}.wav")) + str(L.get("seed", 1))).encode()).hexdigest()[:12] + ".wav"
    if not os.path.exists(f):
        best = (-1, None)
        for s in range(3):
            w = trim(speak(who, text, L.get("seed", 1) * 100 + s)); sf.write(f + ".tmp.wav", w, SR)
            r, _ = listen(f + ".tmp.wav", text); r -= max(0, len(w) / SR - len(words) * .9 - 1.5) * .1
            if r > best[0]: best = (r, w)
            if r > .95: break
        sf.write(f, best[1], SR); os.remove(f + ".tmp.wav")
    w, _ = sf.read(f); sp = len(words) / (len(w) / SR) * 60
    q = max(.75, min(1, L.get("wpm", WPM) / sp)) if len(words) > 1 else 1
    g = f[:-4] + ".cham.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-af", f"atempo={q:.3f}", "-ar", str(SR), g], check=True)
    w, _ = sf.read(g); r, t = listen(g, text); dur = len(w) / SR
    t = snap(w, fill(t, words, .03, dur - .1), words)
    w = w * .075 / np.sqrt((w[np.abs(w) > .01] ** 2).mean()); w[-900:] *= np.linspace(1, 0, 900)
    out.append(dict(id=L["id"], who=L["who"], text=text, start=n / SR, end=(n + len(w)) / SR, words=[dict(w=x, t=round(n / SR + y, 3)) for x, y in zip(words, t)]))
    print(f"{L['id']:8}{L['who']:6}khớp {r:.2f}  {sp:4.0f} -> {len(words) / dur * 60:4.0f} từ/phút  {dur:.2f}s" + ("" if r > .95 else "   << NGHE LẠI"), flush=True)
    gap = np.zeros(int(L["gap"] * SR)); aud += [w, gap]; n += len(w) + len(gap)
a = np.concatenate(aud); a *= .8 / np.abs(a).max(); sf.write(f"public/voice-{EP}.wav", a, SR, subtype="PCM_16")
open("models/loi.txt", "w").write(" ".join(L["text"] for L in LINES))
rh = next(x for x in glob.glob("models/Rhubarb*/rhubarb*") if os.path.basename(x) in ("rhubarb", "rhubarb.exe"))
cues = json.loads(subprocess.check_output([rh, "-q", "-f", "json", "-d", "models/loi.txt", "--extendedShapes", "GHX", f"public/voice-{EP}.wav"]))["mouthCues"]
json.dump(dict(dur=len(a) / SR, lines=out, cues=cues), open(f"src/{EP}.json", "w")); print("dài", round(len(a) / SR, 1), "giây")
