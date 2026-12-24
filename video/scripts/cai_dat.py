"""Tải mô hình giọng Kokoro và Rhubarb Lip Sync vào models/ (khoảng 360 MB, chạy một lần)."""
import os, platform, stat, urllib.request, zipfile
from pathlib import Path

HF = "https://huggingface.co/"
OS_NAME = {"Darwin": "macOS", "Windows": "Windows"}.get(platform.system(), "Linux")
M = Path("models"); M.mkdir(exist_ok=True)
FILES = {
    "kokoro-timestamped.onnx": HF + "onnx-community/Kokoro-82M-v1.0-ONNX-timestamped/resolve/main/onnx/model.onnx",
    "voices-v1.0.bin": HF + "fastrtc/kokoro-onnx/resolve/main/voices-v1.0.bin",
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
print("Xong")
