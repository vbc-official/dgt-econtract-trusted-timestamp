#!/usr/bin/env python3
"""Python runner and input validator for dgt-econtract-trusted-timestamp."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "093",
  "slug": "dgt-econtract-trusted-timestamp",
  "title": "Triển khai Hợp đồng điện tử và dịch vụ tin cậy theo Luật Giao dịch điện tử",
  "description": "Thiết kế kiến trúc triển khai Hợp đồng điện tử (eContract), tích hợp chữ ký số, dấu thời gian (Timestamp) và dịch vụ chứng thực hợp đồng điện tử (CeCA) đảm bảo giá trị pháp lý toàn vẹn theo Luật Giao dịch điện tử 2023.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại hợp đồng cần số hóa",
      "detail": "Hợp đồng B2B, hợp đồng lao động, phụ lục thỏa thuận, biên bản nghiệm thu hay đơn đặt hàng."
    },
    {
      "field": "Đối tượng ký kết",
      "detail": "Doanh nghiệp (đã có USB Token/HSM) hay Cá nhân/Người lao động (dùng chữ ký số từ xa Remote Signing hoặc eKYC + OTP)."
    },
    {
      "field": "Yêu cầu lưu trữ & chống chối bỏ",
      "detail": "Thời hạn lưu trữ (5-10 năm), nhu cầu gắn dấu thời gian (TSA) và xác thực qua CeCA của Bộ Công Thương."
    },
    {
      "field": "Hệ thống tích hợp hiện tại",
      "detail": "ERP, CRM, HRM hoặc cổng thông tin cần nhúng API ký hợp đồng điện tử."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại hợp đồng và chọn cấp độ chữ ký điện tử",
      "actions": [
        "Áp dụng Chữ ký số (CA công cộng: USB Token, HSM, Remote Signing) cho hợp đồng B2B giá trị lớn, hóa đơn, hồ sơ thuế/BHXH.",
        "Áp dụng Chữ ký điện tử chuyên dùng bảo đảm (kết hợp định danh eKYC + OTP + log bất biến) hoặc Remote Signing cá nhân cho hợp đồng lao động/B2C."
      ]
    },
    {
      "stepTitle": "Thiết kế luồng giao kết và toàn vẹn thông điệp dữ liệu",
      "actions": [
        "Đảm bảo file hợp đồng xuất ra chuẩn PDF/A, tính mã băm (SHA-256) trước và sau khi từng bên ký để phát hiện mọi chỉnh sửa trái phép.",
        "Gắn Dấu thời gian (Timestamp - TSA) từ tổ chức cung cấp dịch vụ tin cậy được cấp phép để khóa mốc thời điểm ký chính xác."
      ]
    },
    {
      "stepTitle": "Tích hợp chứng thực hợp đồng điện tử (CeCA) nếu cần độ tin cậy cao",
      "actions": [
        "Kết nối qua nền tảng CeCA đã được Bộ Công Thương cấp phép để gắn tích xanh/dấu chứng thực lên file hợp đồng điện tử.",
        "Lưu trữ nhật ký kiểm toán (Audit Trail) ghi nhận địa chỉ IP, thiết bị, thời gian xem, thời gian ký và phương thức xác thực của từng bên."
      ]
    },
    {
      "stepTitle": "Xây dựng Quy chế sử dụng hợp đồng điện tử và lưu trữ dài hạn",
      "actions": [
        "Bổ sung điều khoản công nhận giá trị pháp lý của chữ ký điện tử/hợp đồng điện tử trong thỏa thuận khung với đối tác.",
        "Triển khai chữ ký số lưu trữ dài hạn (LTV - Long Term Validation) để vẫn kiểm tra được hiệu lực chữ ký ngay cả khi chứng thư số đã hết hạn sau nhiều năm."
      ]
    },
    {
      "stepTitle": "Kiểm thử xuất trình chứng cứ và đào tạo vận hành",
      "actions": [
        "Kiểm thử mở file PDF đã ký trên Adobe Reader/phần mềm kiểm tra chữ ký số quốc gia để xác nhận dấu tích xanh hợp lệ.",
        "Hướng dẫn bộ phận Pháp chế/Kinh doanh quy trình trích xuất hồ sơ hợp đồng điện tử khi giải quyết tranh chấp tại Tòa án/Trọng tài."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc tương đương chức năng: Thông điệp dữ liệu có giá trị như bản gốc khi đảm bảo tính toàn vẹn từ lúc khởi tạo và có thể truy cập sử dụng lại được.",
    "Quy tắc chữ ký ảnh: Chữ ký hình ảnh (chèn ảnh chụp chữ ký tay vào file Word/PDF) KHÔNG phải là chữ ký điện tử hợp lệ theo Luật Giao dịch điện tử 2023 nếu thiếu cơ chế xác thực và toàn vẹn.",
    "Chuẩn LTV: Mọi hợp đồng điện tử lưu trữ trên 1 năm nên nhúng kèm CRL/OCSP và Timestamp (PAdES-LTV) để không bị báo lỗi hết hạn chứng thư số."
  ],
  "pitfalls": [
    "Cho khách hàng/nhân viên vẽ chữ ký tay trên màn hình rồi dán đè lên PDF mà không có mã hóa toàn vẹn, không có OTP/eKYC và không có Audit Trail.",
    "Quên bật tính năng Timestamp + LTV khiến chữ ký số trên hợp đồng 3 năm trước hiển thị dấu hỏi vàng (không xác minh được) khi chứng thư số hết hạn.",
    "Sử dụng dịch vụ chữ ký số nước ngoài chưa được Bộ TT&TT/Bộ KH&CN Việt Nam công nhận cho các giao dịch bắt buộc chữ ký số nội địa."
  ],
  "checklist": [
    "Ma trận lựa chọn loại chữ ký điện tử theo từng nhóm hợp đồng (B2B, B2C, Lao động).",
    "Kiến trúc kỹ thuật luồng ký eContract tích hợp Timestamp (TSA), PAdES-LTV và Audit Trail.",
    "Mẫu Điều khoản thỏa thuận giao kết hợp đồng điện tử đưa vào hợp đồng khung.",
    "Quy trình kiểm tra tính hợp lệ của file hợp đồng đã ký và trích xuất chứng cứ pháp lý."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
