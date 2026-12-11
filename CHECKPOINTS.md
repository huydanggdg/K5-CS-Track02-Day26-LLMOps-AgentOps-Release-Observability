# Lab Checkpoints

Đánh dấu `[x]` khi bạn hoàn thành và kiểm tra thành công từng mốc dưới đây trên Langfuse Dashboard.

## Checkpoint 1: Môi trường & Xác thực Langfuse
- [ ] Cài đặt thành công toàn bộ gói trong `requirements.txt` trên Python >= 3.10.
- [ ] Cấu hình đầy đủ `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `GOOGLE_API_KEY`, `OPENAI_API_KEY` (không commit key thật lên Git).
- [ ] Hàm `langfuse.auth_check()` in ra `"Langfuse client is authenticated and ready!"`.

## Checkpoint 2: Google ADK — Basic Agent & Tool Trace (Example 1)
- [ ] `hello_agent` gọi thành công tool `say_hello` và trả về lời chào.
- [ ] Trên **Langfuse -> Traces**, xuất hiện trace tương ứng với `USER_ID="demo-user"` và `SESSION_ID="demo-session"`.
- [ ] Chi tiết trace hiển thị cả LLM generation span và tool call span.

## Checkpoint 3: Google ADK — Named & Filterable Traces (Example 2)
- [ ] Sử dụng `runner.run_async()` bên trong `with propagate_attributes(...)`.
- [ ] Trace trên Langfuse có tên `hello-agent-request`, chứa tag `google-adk`, `cookbook` và metadata `{"example": "named-trace"}`.

## Checkpoint 4: Google ADK — Multi-Agent Workflow (Example 3)
- [ ] Pipeline `Workflow(edges=[("START", researcher, writer)])` chạy tuần tự thành công.
- [ ] `researcher` lưu kết quả vào `research_notes` và `writer` tóm tắt lại thành 1 câu hoàn chỉnh.
- [ ] Trace `research-pipeline` hiển thị tách biệt các span `agent_run` cho từng sub-agent kèm token usage.

## Checkpoint 5: Google ADK — User Feedback Score (Example 4)
- [ ] Tạo `predefined_trace_id` trước khi chạy agent trong `start_as_current_observation`.
- [ ] Gửi thành công score `user-feedback = 1` (`NUMERIC`) gắn đúng `trace_id`.
- [ ] Cột Scores trên Langfuse hiển thị giá trị `1` cùng comment `"The answer was helpful."`.

## Checkpoint 6: Langfuse Prompt Management & OpenAI (Part 2)
- [ ] Prompt `story_summarization` xuất hiện trong **Langfuse -> Prompts** với nhãn `production` và đầy đủ `config` (`model`, `temperature`, `json_schema`).
- [ ] Hàm `summarize_story(STORY, ...)` trả về JSON hợp lệ chứa đủ 6 trường (`main_character`, `key_content`, `keywords`, `genre`, `critic_review_comment`, `critic_score`).
- [ ] Trace của lần gọi OpenAI được liên kết trực tiếp với phiên bản prompt `story_summarization` nhờ tham số `langfuse_prompt=prompt`.
