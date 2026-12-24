# Video "Slow English with Linh"

Dựng bằng [Remotion](https://www.remotion.dev), giọng Kokoro, khớp miệng bằng Rhubarb Lip Sync.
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
python scripts/giong_doc.py
```

```bash
python scripts/am_thanh.py
```

```bash
npm run render
```

Kết quả: `out/tap01-thu.mp4`. Xem và chỉnh trực tiếp bằng `npm run studio`.

## Các file

| File | Nội dung |
|---|---|
| `src/char.tsx` | Nhân vật Linh, Tom, bác sĩ Hart: dáng, nét mặt, khẩu hình, tay chân |
| `src/props.tsx` | Quán cà phê, cốc, laptop, túi, bàn ghế |
| `src/tap01-thu.tsx` | Các cảnh và phụ đề của video thử tập 1 |
| `src/tap01-thu.json` | Mốc giờ từng từ và khẩu hình, do `giong_doc.py` tạo |
| `scripts/giong_doc.py` | Lời đọc, tốc độ (`sp*.8` là hệ số chậm chung), quãng nghỉ |
| `scripts/am_thanh.py` | Nhạc nền, tiếng động, trộn âm |

## Giấy phép

- Remotion: miễn phí cho cá nhân và công ty tối đa 3 người, công ty lớn hơn phải mua giấy phép.
- Giọng Kokoro: Apache 2.0. Phông Be Vietnam Pro: OFL (`public/OFL-BeVietnamPro.txt`).
- Nhạc và tiếng động do mã trong repo tự tổng hợp.
