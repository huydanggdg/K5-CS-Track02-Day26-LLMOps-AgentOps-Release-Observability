# Grading Rubric (Tổng điểm: 100)

| Tiêu chí | Trọng số | Xuất sắc (90–100%) | Đạt yêu cầu (70–89%) | Cần cải thiện (< 70%) |
| :--- | :---: | :--- | :--- | :--- |
| **1. Môi trường & Bảo mật** | **15%** | Chạy sạch trên Python >= 3.10; dùng `.env`/biến môi trường; không lộ API key trong code hoặc Git history. | Chạy được chương trình nhưng thiếu `.env.example` hoặc thiết lập cấu hình chưa gọn. | Lộ API key trong mã nguồn hoặc không cài đặt/xác thực được `auth_check()`. |
| **2. Google ADK Tracing & Context** | **25%** | Hoàn thành Example 1 & 2; dùng đúng `run_async()` để truyền `propagate_attributes` (`trace_name`, `tags`, `metadata`). | Có trace trên Langfuse nhưng thiếu `tags`/`metadata` hoặc dùng `run()` khiến mất ngữ cảnh OTel. | Không thu thập được OpenTelemetry span từ Google ADK. |
| **3. Multi-Agent Workflow & Scoring** | **25%** | Pipeline `researcher -> writer` truyền đúng `output_key`; `create_score` gắn chính xác `predefined_trace_id`. | Pipeline chạy được nhưng cấu trúc span chưa đầy đủ hoặc score bị tách sang trace khác. | Pipeline lỗi hoặc không ghi nhận được `user-feedback` score trên Langfuse. |
| **4. Prompt Management & OpenAI** | **25%** | Tạo và lấy prompt `story_summarization` với `production` label; output JSON đủ 6 trường; trace liên kết đúng `langfuse_prompt`. | Lấy được prompt và gọi OpenAI thành công nhưng thiếu liên kết `langfuse_prompt` hoặc sai schema JSON. | Không quản lý được prompt qua Langfuse SDK hoặc output không phải JSON hợp lệ. |
| **5. Báo cáo & Nộp bài (`SUBMISSION.md`)** | **10%** | Điền đầy đủ link trace/ảnh chụp, kết quả chạy thực tế và trả lời sâu sắc các câu hỏi phản tư. | Điền đủ thông tin cơ bản và kết quả chạy nhưng phần trả lời phản tư còn sơ sài. | Thiếu `SUBMISSION.md` hoặc thiếu bằng chứng trace/output. |
