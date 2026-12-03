# PrintFlow Studio — bản cài & cập nhật

**Prepress Automation Suite cho Adobe Illustrator** · Designed by Mr. Haii (In Thành Đạt)

## Tải bản mới nhất
👉 **[Tải PrintFlow Studio – bản mới nhất (.exe)](https://github.com/hei909/printflow-studio-update/raw/main/downloads/PrintFlowStudio_Setup.exe)**  
Các bản theo số phiên bản: thư mục [`downloads/`](downloads)

1. Lưu file và **đóng Illustrator**.
2. Chạy `PrintFlowStudio_Setup_x.y.z.exe` → **Tiếp** → **Cài đặt** → **Hoàn tất**.
3. Mở Illustrator → **Window › Extensions › PrintFlow Studio**.

> Nếu Windows hiện *"Windows protected your PC"*: bấm **More info › Run anyway** (bộ cài chưa có chữ ký số).

Cài hàng loạt không hiện bảng: `PrintFlowStudio_Setup_x.y.z.exe /S`  
Gỡ cài đặt: **Control Panel › Programs › PrintFlow Studio**.

## Có gì mới — 3.15.0 (03/12/2026)
- **Nút XUẤT FILE SAGA** trên PrintFlow: bấm là hiện hộp lưu kiểu mới của Windows (tự đặt tên theo file đang mở, nhớ thư mục lần trước), rồi tự xuất file cắt `.plt` qua nút **S** của Saga — không còn hộp lưu kiểu cũ. Nếu bảng Saga chưa mở sẽ tự mở. Xuất xong báo dung lượng file. *(Cần cài sẵn plugin Saga; Saga chỉ lưu được vào thư mục không dấu — tên file có dấu được tự bỏ dấu.)*

### 3.11.0
- **Giao diện xem trước bên trái · thông số bên phải** cho Sticker Layout Pro, Kỷ yếu tiêu chuẩn, Photobook gáy phụ và Outline phong bì (kéo panel rộng ra; panel hẹp tự xếp 1 cột như cũ). Gọn hơn cho màn hình Full HD.
- **Tạo ốc cắt**: giao diện mới, xem trước trực tiếp (bấm từng dấu để bật/tắt); thêm **Bleed** — ốc nằm đúng đường cắt và luôn cách mép hình; luôn tạo trên **layer hiện tại**; Group "Ốc + vùng chọn" đã chạy đúng; nhớ thông số lần trước.
- **Step & Repeat**: "2 mặt" giữ nguyên chiều như mặt trước (Không xoay thì mặt sau cũng không xoay, đảo trái↔phải); "2 mặt 180°" quay mặt sau 180° (đảo trên↔dưới).
- **Chống chỉnh sửa**: mọi file của PrintFlow và các module được ký bằng khóa của Mr. Haii; module nào bị sửa sẽ không mở và báo cài lại.
- **Cập nhật an toàn hơn**: chỉ cài bản có chữ ký hợp lệ; tải qua máy chủ dự phòng, tự tải lại khi file hỏng, báo rõ khi Windows/diệt virus chặn.

### 3.1.0
- **Sửa lỗi chồng tem trong Sticker Layout Pro**: tem có ảnh/hình trong clipping mask kèm viền trắng, đường cắt, viền offset nằm ngoài mask giờ được tính đúng khổ thật → không còn bị xếp chồng lên nhau, ở mọi kiểu dàn (Thẳng, 1 dao, So le, Nhiều hình).
- **So le** chỉ ép hàng kiểu tổ ong khi tem thật sự tròn/ellipse (hoặc hình thoi); tem hình khác giữ nguyên chiều cao hàng.
- Nhiều hình: tính cả độ dày nét đường cắt.

### 2.9.0
- **Giao diện mới cho tất cả module**: khối nổi, tiêu đề có thanh cam, ô nhập chìm, nút cam phát sáng.
- **Sticker Layout Pro – chế độ Nhiều hình**: mỗi mẫu dàn kín một tờ, xếp theo đường viền thật, xoay nhiều góc (Không xoay · 0°/180° · Bước 90° · Tự do).
- **Sticker Layout Pro – khung cố định 400×600** (10×15 dọc), cuộn được; ẩn Thông tin đơn hàng; xem trước tờ dàn cho mọi kiểu dàn; Line đen · Ốc xén · Đánh số trang trên một hàng, mặc định tắt.

Sau khi cài: **tắt hẳn Illustrator rồi mở lại**.

## Cập nhật
Trong PrintFlow Studio bấm nút **bánh răng › Kiểm tra cập nhật**. Chỉ kiểm tra khi người dùng bấm.
Panel đọc file [`latest.json`](latest.json) trong repo này để biết bản mới nhất.

## Module
Layout bìa kỷ yếu · Layout photobook gáy phụ · Sticker Layout Pro · Layout bìa keo gáy · Đặt ốc cắt xén ·
Tạo đường cắt 1 dao · Step & Repeat · Convert JPG · Xếp hình tiết kiệm · Outline phong bì ·
Summa Methods · Add Mark Summa · Text & Number

## Phát hành bản mới (dành cho người bảo trì)
Thư mục `build-kit/`: `build.py VERSION "ghi chú"…` dựng bộ cài NSIS từ `src/extensions` và tạo `latest.json`.
`build.py` còn ký danh sách file (`integrity.json` / `integrity.sig`) và ký `latest.json` bằng khóa riêng của Mr. Haii
(`keys/printflow_signing_private.pem` hoặc biến môi trường `PRINTFLOW_SIGNING_KEY` — **không bao giờ đưa khóa riêng lên GitHub**).
Sau đó chép file `.exe` vào `downloads/` (cả bản có số phiên bản và `PrintFlowStudio_Setup.exe`), cập nhật `latest.json`, commit lên nhánh `main`.
