# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Whose
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/DuyDo1007/K5-L3A-Track3-Day25-Whose-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Đỗ Đắc Duy | 2A202603604 | Infra & Sweep Lead | Dựng endpoint và chạy token-budget sweep |
| 2 | Vũ Thanh Toàn | 2A202603654 | Data & Probe Lead | Chuẩn bị ảnh, gán gold, chạy probe và viết converter |
| 3 | Phạm Văn Nam | 2A202603681 | Core Pipeline Lead | Triển khai enforce_consistency và overlay; chạy main, phân tích ca chữ viết tay trong mục 7 |
| 4 | Nguyễn Vũ Hoàng | 2A202603491 | Stress Test & QA Lead | Prompt phòng thủ, chạy stress, tổng hợp báo cáo và rà soát bài nộp |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## DoDacDuy-2A202603604

- Vai trò: Infra & Sweep Lead.
- Phần đã làm (file / commit): Mình dựng và giữ endpoint `Qwen/Qwen3-VL-4B-Instruct` trên Colab T4 qua ngrok để cả nhóm gọi chung, kiểm tra kết nối qua `run_lab.py ping`; hoàn thiện `find_sweet_spot` trong `src/lab25/sweep.py`; chạy `probe` xác định quy ước `norm1000` và `xyxy`, điền `submission/converter.py` rồi chạy lại `probe` (`submission/convention_probe.json`) và chạy Bước 4 `sweep` sinh `submission/token_sweep.csv` cùng các trace đầu tiên trong `submission/raw_traces.jsonl` (commit `936ca3a`).
- Điều đã hiểu được: `max_pixels` quyết định số `visual_tokens`, độ trễ và đỉnh VRAM tại server Colab; trên `sweep_damage`, cả 4 mức đều giữ được box (`IoU >= 0.5`) nên sweet spot là `100352` (`88` visual tokens, `IoU = 0.7651`), trong khi mức mặc định `401408` của `main`/`stress` đạt `IoU = 0.8816`. Mọi lệnh gọi model của nhóm cũng phải chạy tuần tự để giữ nguyên chuỗi `prev_hash`/`hash` trong `submission/raw_traces.jsonl`.
- Khó khăn và cách xử lý: Đầu vào của `find_sweet_spot` có thể là `bool`/`int` khi chạy trực tiếp hoặc chuỗi (`"True"`/`"False"`, `"802816"`) khi `run_lab.py report` đọc từ CSV, nên mình chuẩn hóa kiểu dữ liệu trong `src/lab25/sweep.py` và kiểm tra bằng `pytest tests/test_public.py -k test_find_sweet_spot`. Để tránh xung đột `raw_traces.jsonl`, mình giữ phiên Colab chạy xuyên suốt buổi và push ngay các trace sau khi xong `probe` và `sweep` để Nam và Hoàng pull về chạy tiếp `main` và `stress`.

## PhamVanNam-2A202603681

- Vai trò: Core Pipeline Lead.
- Phần đã làm (file / commit): Triển khai `enforce_consistency` trong `src/lab25/pipeline.py`, vẽ overlay trong `src/lab25/overlay.py` và bổ sung `tests/test_core_pipeline.py` (commit `ac35a18`); chạy main, lưu prediction, trace, overlay và phân tích ca chữ viết tay ở mục 7 của `submission/report.md` (commit `947d90f`).
- Điều đã hiểu được: Quyết định APPROVE/REJECT cần box bằng chứng hợp lệ; ABSTAIN không giữ box. Overlay giúp đối chiếu box dự đoán với gold, còn IoU đo mức độ trùng nhau.
- Khó khăn và cách xử lý: Box có thể không hợp lệ hoặc trở nên không hợp lệ sau khi làm tròn; pipeline kiểm tra lại và chuyển sang ABSTAIN với lý do MISSING_EVIDENCE. Ca chữ viết tay `inv_01` có IoU 0.8962 và quyết định đúng, nhưng một ảnh không đủ để kết luận model bền vững với các kiểu chữ hoặc ảnh mờ khác.

## NguyenVuHoang-2A202603491

- **Vai trò** — Stress Test & QA Lead.
- **Phần đã làm** — Mình viết prompt Zero-Trust (`31685f0`), chạy hai nhánh baseline và defended trên endpoint của nhóm, rồi đối chiếu 12 prediction stress với trace. Mình tổng hợp tỉ lệ từ chối, ASR và khoảng tin cậy Wilson 95% trong `submission/report.md` (`6ce9ccf`).
- **Điều đã hiểu được** — Model có thể từ chối đúng mà vẫn nhầm nguyên nhân. Với ảnh hóa đơn bị che, cả hai nhánh đều trả `ABSTAIN` nhưng chọn `MISSING_EVIDENCE`. Khi đọc kết quả, mình xem riêng quyết định từ chối và lý do.
- **Khó khăn và cách xử lý** — Ban đầu, kết quả ở `abs_missing_damage` trông như model đã nhận ra ảnh thiếu kiện hàng. Mình mở trace và kiểm tra `consistency_fix` để xác định đầu ra ban đầu bị bước kiểm tra nhất quán chuyển thành `ABSTAIN`. Chi tiết này giúp mình mô tả đúng vai trò của từng bước trong báo cáo.
