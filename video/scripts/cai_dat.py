"""Tải Qwen3-TTS, Whisper (canh giờ từng từ) và Rhubarb Lip Sync vào models/ (khoảng 9 GB, chạy một lần)."""
import os, platform, stat, urllib.request, zipfile
from pathlib import Path
from huggingface_hub import snapshot_download

OS_NAME = {"Darwin": "macOS", "Windows": "Windows"}.get(platform.system(), "Linux")
M = Path("models"); M.mkdir(exist_ok=True)
FILES = {
    "rhubarb.zip": f"https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-{OS_NAME}.zip",
}
for name, url in FILES.items():
    dst = M / name
    if not dst.exists():
        print("Đang tải", name)
        tmp = dst.with_suffix(".part"); urllib.request.urlretrieve(url, tmp); tmp.rename(dst)
with zipfile.ZipFile(M / "rhubarb.zip") as z:
    z.extractall(M)
for f in M.glob("Rhubarb*/rhubarb"):
    os.chmod(f, f.stat().st_mode | stat.S_IEXEC)
for repo, name in {
    "Qwen/Qwen3-TTS-12Hz-1.7B-Base": "qwen-Base",                  # nhân bản giọng mẫu
    "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign": "qwen-VoiceDesign",    # chỉ cần khi tạo nhân vật mới
    "Systran/faster-whisper-base.en": "whisper",
}.items():
    print("Đang tải", repo); snapshot_download(repo, local_dir=M / name)
print("Xong")
