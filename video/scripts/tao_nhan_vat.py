"""Thiết kế giọng mẫu cho từng nhân vật bằng Qwen3-TTS VoiceDesign, lưu ở giong/.
Chạy một lần cho mỗi nhân vật. Mọi tập đều nhân bản từ giọng mẫu này để giọng không đổi.
Dùng: python scripts/tao_nhan_vat.py LINH MAX   (ghi đè giọng cũ)"""
import json, subprocess, sys, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel

SLOW = " Speaks very slowly, with a clear pause after every phrase, like a teacher reading to beginners."
CAST = {
    "LINH": ("Hello. My name is Linh. ... I live in a new city, ... and I work at a small café. ... Every day, ... I learn a new word.",
             "A warm, bright woman in her late twenties, friendly and expressive, a little shy, light Vietnamese accent." + SLOW),
    "TOM": ("Good morning! ... The cups are here, ... and the milk is over there. ... Don't worry. ... You will be fine.",
            "A cheerful young man around thirty, relaxed and playful, warm baritone, British accent." + SLOW),
    "HART": ("I am a doctor, ... and I work at a big hospital. ... Today is a very important day ... for me.",
             "A serious, elegant woman in her forties, low and controlled voice, British accent, a little tense." + SLOW),
    "MAX": ("My name is Max. ... I am eight years old, ... and I like dinosaurs. ... They are very, very big.",
            "An eight-year-old boy, high-pitched child voice, cheeky and confident, British accent." + SLOW),
    "STUDENT": ("Sorry, I am late. ... I need one coffee, please, ... and then I have to run to school.",
                "A teenage boy, light and breathless voice, confused and polite, British accent." + SLOW),
}
PACE = {"LINH": .70, "TOM": .80, "STUDENT": .72}   # làm chậm giọng mẫu: câu nhân bản sẽ theo nhịp này
if __name__ == "__main__":
    who = sys.argv[1:] or list(CAST)
    m = Qwen3TTSModel.from_pretrained("models/qwen-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
    meta = json.load(open("giong/giong.json")) if __import__("os").path.exists("giong/giong.json") else {}
    for k in who:
        text, desc = CAST[k]
        text = text.replace(" ...", "")
        torch.manual_seed(7)
        w, sr = m.generate_voice_design(text=text, language="English", instruct=desc)
        sf.write("models/goc.wav", w[0], sr); meta[k] = text
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "models/goc.wav", "-af", f"atempo={PACE.get(k, 1)}", f"giong/{k}.wav"], check=True)
        n = len(w[0]) / sr / PACE.get(k, 1)
        print(k, f"{n:.1f}s", round(len(text.split()) / n * 60), "từ/phút", flush=True)
    json.dump(meta, open("giong/giong.json", "w"), ensure_ascii=False, indent=1)
