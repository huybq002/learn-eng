# learn-eng

Kênh YouTube "Slow English with Linh". Trả lời người dùng bằng tiếng Việt.

## Quy tắc

- **Giọng đọc: dùng Qwen-TTS** (Qwen3-TTS) cho mọi video. Không dùng Kokoro hay edge-tts nữa.
- Hình ảnh: giữ hoạt hình 2D.

## Cách làm giọng

- Giọng mẫu của từng nhân vật nằm ở `video/giong/`. Mọi câu thoại được nhân bản từ đó để giọng không đổi giữa các tập, nên không tạo lại giọng mẫu khi chưa cần.
- Lời thoại nằm ở `video/loi/<tập>.json`. Chạy `python scripts/giong_qwen.py <tập>` trong `video/`.
- Qwen3-TTS không hỗ trợ tiếng Việt. Câu tiếng Việt cần người thật thu âm.
