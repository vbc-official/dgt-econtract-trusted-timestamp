#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="093"
SKILL_SLUG="dgt-econtract-trusted-timestamp"
REPO_URL="https://github.com/vbc-official/dgt-econtract-trusted-timestamp.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Loại hợp đồng cần số hóa" "Hợp đồng B2B, hợp đồng lao động, phụ lục thỏa thuận, biên bản nghiệm thu hay đơn đặt hàng."
  printf '  - %s: %s\n' "Đối tượng ký kết" "Doanh nghiệp (đã có USB Token/HSM) hay Cá nhân/Người lao động (dùng chữ ký số từ xa Remote Signing hoặc eKYC + OTP)."
  printf '  - %s: %s\n' "Yêu cầu lưu trữ & chống chối bỏ" "Thời hạn lưu trữ (5-10 năm), nhu cầu gắn dấu thời gian (TSA) và xác thực qua CeCA của Bộ Công Thương."
  printf '  - %s: %s\n' "Hệ thống tích hợp hiện tại" "ERP, CRM, HRM hoặc cổng thông tin cần nhúng API ký hợp đồng điện tử."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ma trận lựa chọn loại chữ ký điện tử theo từng nhóm hợp đồng (B2B, B2C, Lao động)."
  printf '%s\n' "2. [ ] Kiến trúc kỹ thuật luồng ký eContract tích hợp Timestamp (TSA), PAdES-LTV và Audit Trail."
  printf '%s\n' "3. [ ] Mẫu Điều khoản thỏa thuận giao kết hợp đồng điện tử đưa vào hợp đồng khung."
  printf '%s\n' "4. [ ] Quy trình kiểm tra tính hợp lệ của file hợp đồng đã ký và trích xuất chứng cứ pháp lý."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
