# Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-econtract-trusted-timestamp` | **Giấy phép:** MIT

Thiết kế kiến trúc triển khai Hợp đồng điện tử (eContract), tích hợp chữ ký số, dấu thời gian (Timestamp) và dịch vụ chứng thực hợp đồng điện tử (CeCA) đảm bảo giá trị pháp lý toàn vẹn theo Luật Giao dịch điện tử 2023.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuyển đổi số quy trình ký kết hợp đồng B2B, hợp đồng lao động điện tử hoặc hợp đồng thương mại trên nền tảng số.
- Cần lựa chọn phương thức ký điện tử phù hợp (Chữ ký số công cộng, Chữ ký số chuyên dùng hay Chữ ký điện tử bảo đảm) theo giá trị và rủi ro giao dịch.
- Cần tích hợp dịch vụ tin cậy (dấu thời gian, chứng thực thông điệp dữ liệu, trục phát triển hợp đồng điện tử CeCA) để chống chối bỏ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-econtract-trusted-timestamp` để thực hiện: Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Giao dịch điện tử 2023 (hiệu lực từ 01/07/2024) - quy định về thông điệp dữ liệu, chữ ký điện tử, dịch vụ tin cậy và hợp đồng điện tử.
- Nghị định hướng dẫn về dịch vụ tin cậy (cấp dấu thời gian, chứng thực thông điệp dữ liệu, chứng thực hợp đồng điện tử).
- Bộ luật Lao động 2019 (Điều 14) - công nhận giá trị của hợp đồng lao động giao kết thông qua phương tiện điện tử.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hợp đồng cần số hóa** | Hợp đồng B2B, hợp đồng lao động, phụ lục thỏa thuận, biên bản nghiệm thu hay đơn đặt hàng. |
| **Đối tượng ký kết** | Doanh nghiệp (đã có USB Token/HSM) hay Cá nhân/Người lao động (dùng chữ ký số từ xa Remote Signing hoặc eKYC + OTP). |
| **Yêu cầu lưu trữ & chống chối bỏ** | Thời hạn lưu trữ (5-10 năm), nhu cầu gắn dấu thời gian (TSA) và xác thực qua CeCA của Bộ Công Thương. |
| **Hệ thống tích hợp hiện tại** | ERP, CRM, HRM hoặc cổng thông tin cần nhúng API ký hợp đồng điện tử. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hợp đồng cần số hóa": "<Hợp đồng B2B, hợp đồng lao động, phụ lục thỏa th>",
  "Đối tượng ký kết": "<Doanh nghiệp (đã có USB Token/HSM) hay Cá nhân/N>",
  "Yêu cầu lưu trữ & chống chối bỏ": "<Thời hạn lưu trữ (5-10 năm), nhu cầu gắn dấu thờ>",
  "Hệ thống tích hợp hiện tại": "<ERP, CRM, HRM hoặc cổng thông tin cần nhúng API >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân loại hợp đồng và chọn cấp độ chữ ký điện tử
  - Áp dụng Chữ ký số (CA công cộng: USB Token, HSM, Remote Signing) cho hợp đồng B2B giá trị lớn, hóa đơn, hồ sơ thuế/BHXH.
  - Áp dụng Chữ ký điện tử chuyên dùng bảo đảm (kết hợp định danh eKYC + OTP + log bất biến) hoặc Remote Signing cá nhân cho hợp đồng lao động/B2C.

### Bước 2: Thiết kế luồng giao kết và toàn vẹn thông điệp dữ liệu
  - Đảm bảo file hợp đồng xuất ra chuẩn PDF/A, tính mã băm (SHA-256) trước và sau khi từng bên ký để phát hiện mọi chỉnh sửa trái phép.
  - Gắn Dấu thời gian (Timestamp - TSA) từ tổ chức cung cấp dịch vụ tin cậy được cấp phép để khóa mốc thời điểm ký chính xác.

### Bước 3: Tích hợp chứng thực hợp đồng điện tử (CeCA) nếu cần độ tin cậy cao
  - Kết nối qua nền tảng CeCA đã được Bộ Công Thương cấp phép để gắn tích xanh/dấu chứng thực lên file hợp đồng điện tử.
  - Lưu trữ nhật ký kiểm toán (Audit Trail) ghi nhận địa chỉ IP, thiết bị, thời gian xem, thời gian ký và phương thức xác thực của từng bên.

### Bước 4: Xây dựng Quy chế sử dụng hợp đồng điện tử và lưu trữ dài hạn
  - Bổ sung điều khoản công nhận giá trị pháp lý của chữ ký điện tử/hợp đồng điện tử trong thỏa thuận khung với đối tác.
  - Triển khai chữ ký số lưu trữ dài hạn (LTV - Long Term Validation) để vẫn kiểm tra được hiệu lực chữ ký ngay cả khi chứng thư số đã hết hạn sau nhiều năm.

### Bước 5: Kiểm thử xuất trình chứng cứ và đào tạo vận hành
  - Kiểm thử mở file PDF đã ký trên Adobe Reader/phần mềm kiểm tra chữ ký số quốc gia để xác nhận dấu tích xanh hợp lệ.
  - Hướng dẫn bộ phận Pháp chế/Kinh doanh quy trình trích xuất hồ sơ hợp đồng điện tử khi giải quyết tranh chấp tại Tòa án/Trọng tài.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc tương đương chức năng: Thông điệp dữ liệu có giá trị như bản gốc khi đảm bảo tính toàn vẹn từ lúc khởi tạo và có thể truy cập sử dụng lại được.
- Quy tắc chữ ký ảnh: Chữ ký hình ảnh (chèn ảnh chụp chữ ký tay vào file Word/PDF) KHÔNG phải là chữ ký điện tử hợp lệ theo Luật Giao dịch điện tử 2023 nếu thiếu cơ chế xác thực và toàn vẹn.
- Chuẩn LTV: Mọi hợp đồng điện tử lưu trữ trên 1 năm nên nhúng kèm CRL/OCSP và Timestamp (PAdES-LTV) để không bị báo lỗi hết hạn chứng thư số.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cho khách hàng/nhân viên vẽ chữ ký tay trên màn hình rồi dán đè lên PDF mà không có mã hóa toàn vẹn, không có OTP/eKYC và không có Audit Trail.
- [!] Quên bật tính năng Timestamp + LTV khiến chữ ký số trên hợp đồng 3 năm trước hiển thị dấu hỏi vàng (không xác minh được) khi chứng thư số hết hạn.
- [!] Sử dụng dịch vụ chữ ký số nước ngoài chưa được Bộ TT&TT/Bộ KH&CN Việt Nam công nhận cho các giao dịch bắt buộc chữ ký số nội địa.

### Checklist đầu ra bắt buộc
- [ ] Ma trận lựa chọn loại chữ ký điện tử theo từng nhóm hợp đồng (B2B, B2C, Lao động).
- [ ] Kiến trúc kỹ thuật luồng ký eContract tích hợp Timestamp (TSA), PAdES-LTV và Audit Trail.
- [ ] Mẫu Điều khoản thỏa thuận giao kết hợp đồng điện tử đưa vào hợp đồng khung.
- [ ] Quy trình kiểm tra tính hợp lệ của file hợp đồng đã ký và trích xuất chứng cứ pháp lý.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-econtract-trusted-timestamp.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-econtract-trusted-timestamp` (Windows) hoặc `~/.gemini/config/plugins/dgt-econtract-trusted-timestamp` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-econtract-trusted-timestamp/` vào `.agents/skills/dgt-econtract-trusted-timestamp` hoặc `.claude/skills/dgt-econtract-trusted-timestamp`.

### Cấu trúc tệp trong Repository
```text
dgt-econtract-trusted-timestamp/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-econtract-trusted-timestamp/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
