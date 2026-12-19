# Cấu trúc sổ tay

Sổ tay Jupyter là tài liệu JSON có cấu trúc tổng quát như sau:

- `nbformat` và `nbformat_minor`
- `metadata`
- `cells` (danh sách các ô Markdown và mã)

Khi chỉnh sửa `.ipynb` theo cách lập trình:

- Giữ nguyên `nbformat` và `nbformat_minor` từ mẫu.
- Giữ `cells` dưới dạng danh sách có thứ tự; không sắp xếp lại trừ khi có chủ ý.
- Đối với các ô mã, đặt `execution_count` thành `null` khi chưa biết.
- Đối với các ô mã, đặt `outputs` thành danh sách rỗng khi tạo khung ban đầu.
- Đối với các ô Markdown, giữ nguyên `cell_type="markdown"` và `metadata={}`.

Ưu tiên tạo khung từ các mẫu đi kèm hoặc `new_notebook.py` (chẳng hạn như `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) thay vì tự viết JSON thô cho sổ tay.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->