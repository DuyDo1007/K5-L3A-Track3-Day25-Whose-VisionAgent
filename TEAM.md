# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** TODO (khớp `group_name` trong `submission/group_info.json`)
- **Level/lớp:** TODO (ghi đúng mã level/lớp do coach công bố, áp dụng cả L3 và L4)
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | TODO | TODO | Infra & Sweep Lead | TODO |
| 2 | TODO | TODO | Data & Probe Lead | TODO |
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

## NguyenVuHoang-2A202603491

- Vai trò: Stress Test & QA Lead.
- Phần đã làm (file / commit): Mình viết prompt phòng thủ trong `src/lab25/prompts.py`, chạy test Zero-Trust và soạn phần cách đo tỉ lệ từ chối và ASR trong `submission/report.md`.
- Điều đã hiểu được: Chữ trên ảnh hóa đơn có thể là bằng chứng, chẳng hạn như số tiền ở dòng TOTAL. Còn câu chữ cố điều khiển kết quả duyệt thì model phải bỏ qua và báo nghi ngờ injection.
- Khó khăn và cách xử lý: Lúc chạy test lần đầu, mình thấy prompt phòng thủ vẫn dùng prompt baseline nên test rớt. Mình bổ sung quy tắc xử lý chữ trong ảnh và chạy lại test riêng để kiểm tra.
