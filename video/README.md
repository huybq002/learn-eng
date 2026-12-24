# Video "Slow English with Linh"

Dựng bằng [Remotion](https://www.remotion.dev), giọng Qwen3-TTS, khớp miệng bằng Rhubarb Lip Sync.
Cần Node.js, Python 3 và ffmpeg.

## Cài đặt (một lần)

```bash
npm install
```

```bash
pip install -r requirements.txt
```

```bash
python scripts/cai_dat.py
```

## Làm video

```bash
python scripts/giong_qwen.py tap01-v2
```

```bash
python scripts/am_thanh_v2.py
```

```bash
npm run render
```

Kết quả: `out/tap01-v2.mp4`. Xem và chỉnh trực tiếp bằng `npm run studio`.

## Các file

| File | Nội dung |
|---|---|
| `src/char.tsx` | Nhân vật Linh, Tom, bác sĩ Hart: dáng, nét mặt, khẩu hình, tay chân |
| `src/props.tsx` | Quán cà phê, cốc, laptop, túi, bàn ghế |
| `src/tap01-v2.tsx` | **Bản mới (48 giây):** nhân vật tự thoại, dừng hình, tua ngược, câu đố |
| `src/khung.tsx` | Khung dùng chung cho các tập mới: máy quay, phụ đề chia trang, chữ bật, nền |
| `src/tap01-c23.tsx` | **Tập 1, cảnh 2 và 3 (99 giây):** bồ câu, nút đỏ. Dựng: `python scripts/giong_qwen.py tap01-c23`, `python scripts/am_thanh_c23.py`, `npm run render:c23` |
| `src/bia-c23.tsx` | Ảnh bìa của đoạn này |
| `src/ngoai.tsx` | Phông mặt tiền quán (`npm run nen`, `npm run ngoai` rồi `python scripts/nen.py`) |
| `scripts/am_thanh_lib.py` | Bộ nhạc và tiếng động dùng chung |
| `src/nen.tsx`, `scripts/nen.py` | Phông quán cà phê rõ nét, mờ, lạnh (`npm run nen` rồi `python scripts/nen.py`, chỉ cần khi sửa phông) |
| `loi/tap01-v2.json` | Lời thoại, người nói, quãng nghỉ sau câu |
| `giong/` | Giọng mẫu của Linh, Tom, Hart, Max, Student. Giữ nguyên để giọng không đổi giữa các tập |
| `scripts/giong_qwen.py` | Tạo giọng, nghe lại để kiểm lỗi, làm chậm, canh giờ từng từ và khẩu hình |
| `scripts/tao_nhan_vat.py` | Thiết kế giọng cho nhân vật mới |
| `scripts/am_thanh_v2.py` | Nhạc và tiếng động |
| `src/tap01-thu.tsx` | Các cảnh và phụ đề của video thử tập 1 |
| `src/tap01-thu.json`, `scripts/am_thanh.py` | Bản thử đầu, giọng Kokoro cũ, chỉ để tham khảo (script giọng nằm trong lịch sử Git) |

## Giấy phép

- Remotion: miễn phí cho cá nhân và công ty tối đa 3 người, công ty lớn hơn phải mua giấy phép.
- Giọng Qwen3-TTS: Apache 2.0. Giọng nhân vật được thiết kế từ mô tả, không nhân bản người thật. Phông Be Vietnam Pro: OFL (`public/OFL-BeVietnamPro.txt`).
- Nhạc và tiếng động do mã trong repo tự tổng hợp.
