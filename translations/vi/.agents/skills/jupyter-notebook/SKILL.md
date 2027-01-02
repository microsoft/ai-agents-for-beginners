---
name: jupyter-notebook
---
# Kỹ năng Jupyter Notebook

Tạo các notebook Jupyter gọn gàng, có thể tái lập cho hai mục đích chính:

- Thử nghiệm và phân tích khám phá
- Hướng dẫn và bài trình bày phục vụ giảng dạy

Ưu tiên dùng các mẫu đi kèm và tập lệnh trợ giúp để có cấu trúc nhất quán và giảm lỗi JSON.

## Khi nào nên dùng
- Tạo một `.ipynb` notebook mới từ đầu.
- Chuyển ghi chú hoặc tập lệnh sơ bộ thành notebook có cấu trúc.
- Tái cấu trúc notebook hiện có để dễ tái lập và dễ đọc lướt hơn.
- Xây dựng thử nghiệm hoặc hướng dẫn dành cho người khác đọc hoặc chạy lại.

## Cây quyết định
- Nếu yêu cầu mang tính khám phá, phân tích hoặc dựa trên giả thuyết, hãy chọn `experiment`.
- Nếu yêu cầu mang tính hướng dẫn, theo từng bước hoặc dành riêng cho một nhóm đối tượng, hãy chọn `tutorial`.
- Nếu chỉnh sửa notebook hiện có, hãy xem đó là một lần tái cấu trúc: giữ nguyên mục đích và cải thiện cấu trúc.

## Đường dẫn kỹ năng (thiết lập một lần)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Các kỹ năng dành riêng cho người dùng được cài đặt tại `$CODEX_HOME/skills` (mặc định: `~/.codex/skills`).

## Quy trình làm việc
1. Xác định rõ mục đích.
Xác định loại notebook: `experiment` hoặc `tutorial`.
Ghi lại mục tiêu, đối tượng và tiêu chí hoàn thành.

2. Tạo khung từ mẫu.
Dùng tập lệnh trợ giúp để tránh phải tự viết JSON thô cho notebook.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Điền nội dung notebook bằng các bước nhỏ, có thể chạy được.
Mỗi ô mã chỉ nên tập trung vào một bước.
Thêm các ô Markdown ngắn để giải thích mục đích và kết quả mong đợi.
Tránh đầu ra lớn, nhiễu khi chỉ cần một bản tóm tắt ngắn.

4. Áp dụng mẫu phù hợp.
Với thử nghiệm, hãy làm theo `references/experiment-patterns.md`.
Với hướng dẫn, hãy làm theo `references/tutorial-patterns.md`.

5. Chỉnh sửa an toàn khi làm việc với notebook hiện có.
Giữ nguyên cấu trúc notebook; tránh đổi thứ tự các ô, trừ khi việc đó giúp mạch nội dung từ đầu đến cuối tốt hơn.
Ưu tiên chỉnh sửa có mục tiêu thay vì viết lại toàn bộ.
Nếu phải chỉnh sửa JSON thô, trước tiên hãy xem lại `references/notebook-structure.md` trước tiên.

6. Xác thực kết quả.
Chạy notebook từ đầu đến cuối nếu môi trường cho phép.
Nếu không thể chạy, hãy nói rõ điều đó và nêu cách xác thực trên máy cục bộ.
Dùng danh sách kiểm tra ở bước cuối trong `references/quality-checklist.md`.

## Mẫu và tập lệnh trợ giúp
- Các mẫu nằm trong `assets/experiment-template.ipynb` và `assets/tutorial-template.ipynb`.
- Tập lệnh trợ giúp tải một mẫu, cập nhật ô tiêu đề và ghi notebook ra tệp.

Đường dẫn tập lệnh:
- `$JUPYTER_NOTEBOOK_CLI` (mặc định khi cài đặt: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Quy ước về tệp tạm và đầu ra
- Dùng `tmp/jupyter-notebook/` cho các tệp trung gian; xóa chúng khi hoàn tất.
- Ghi các sản phẩm cuối cùng vào `output/jupyter-notebook/` khi làm việc trong repo này.
- Dùng tên tệp ổn định, có tính mô tả (ví dụ: `ablation-temperature.ipynb`).

## Các phần phụ thuộc (chỉ cài đặt khi cần)
Ưu tiên `uv` để quản lý các phần phụ thuộc.

Các gói Python tùy chọn để chạy notebook trên máy cục bộ:

```bash
uv pip install jupyterlab ipykernel
```

Tập lệnh tạo khung đi kèm chỉ dùng thư viện chuẩn của Python và không cần thêm phần phụ thuộc.

## Môi trường
Không có biến môi trường bắt buộc.

## Bản đồ tham khảo
- `references/experiment-patterns.md`: cấu trúc và kinh nghiệm thực tiễn cho thử nghiệm.
- `references/tutorial-patterns.md`: cấu trúc hướng dẫn và mạch giảng dạy.
- `references/notebook-structure.md`: cấu trúc JSON của notebook và quy tắc chỉnh sửa an toàn.
- `references/quality-checklist.md`: danh sách kiểm tra xác thực cuối cùng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->