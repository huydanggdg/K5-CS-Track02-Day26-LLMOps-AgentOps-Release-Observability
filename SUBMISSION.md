# Lab Submission

## 1. Thông tin người thực hiện
- **Họ và tên:** `[Điền họ tên]`
- **Mã học viên / Email:** `[Điền mã hoặc email]`
- **Ngày hoàn thành:** `[YYYY-MM-DD]`
- **Link Repository (nếu đẩy lên GitHub/GitLab):** `[URL]`

## 2. Kết quả kiểm tra môi trường
- Phiên bản Python: `[ví dụ: Python 3.11.x]`
- Kết quả `langfuse.auth_check()`: `[Dán log xác thực thành công]`

## 3. Bằng chứng thực thi (Trace Links & Outputs)

### Phần 1: Google ADK + Langfuse
- **Example 1 & 2 (Hello Agent & Named Trace):**
  - Trace URL: `[Dán link trace từ Langfuse]`
  - Output console: `[Dán output]`
- **Example 3 (Multi-Agent Workflow):**
  - Trace URL (`research-pipeline`): `[Dán link trace]`
  - Output console (`researcher` & `writer`): `[Dán output]`
- **Example 4 (User Feedback Score):**
  - Trace URL (`adk-request`): `[Dán link trace có score user-feedback = 1]`

### Phần 2: Langfuse Prompt Management + OpenAI
- **Prompt `story_summarization`:**
  - Prompt URL / Version: `[Dán link hoặc số version]`
- **Trace OpenAI Generation:**
  - Trace URL: `[Dán link trace có gắn langfuse_prompt]`
  - JSON Output của `summarize_story`:
    ```json
    {
      "main_character": "...",
      "key_content": "...",
      "keywords": [],
      "genre": "...",
      "critic_review_comment": "...",
      "critic_score": 0
    }
    ```

## 4. Câu hỏi phản tư (Reflection)
1. **Tại sao trong Example 2 phải dùng `runner.run_async()` thay vì `runner.run()` khi kết hợp với `propagate_attributes`?**
   > `[Câu trả lời của bạn]`

2. **Việc truyền `langfuse_prompt=prompt` vào `client.chat.completions.create()` mang lại lợi ích gì khi vận hành thực tế?**
   > `[Câu trả lời của bạn]`

## 5. Checklist trước khi nộp
- [ ] Đã kiểm tra toàn bộ 6 mục trong `CHECKPOINTS.md`.
- [ ] Đã xóa toàn bộ API key thật khỏi mã nguồn trước khi nén/push.
- [ ] Đã điền đủ link trace và output JSON vào `SUBMISSION.md`.
