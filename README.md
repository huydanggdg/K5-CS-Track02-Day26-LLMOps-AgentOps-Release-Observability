# Langfuse Lab: Google ADK Observability & OpenAI Prompt Management

Repository thực hành tổng hợp hai bài lab chính thức từ Langfuse Cookbook:
1. **Observability for Google Agent Development Kit (ADK) with Langfuse** — Theo dõi (tracing) agent, tool call, multi-agent workflow và chấm điểm phản hồi người dùng qua OpenTelemetry.
2. **Langfuse Prompt Management for OpenAI Functions** — Quản lý phiên bản prompt, cấu hình model/schema tập trung trên Langfuse và liên kết trace khi gọi OpenAI API.

## Cấu trúc thư mục

```text
langfuse-adk-openai-lab/
├── .env.example                                  # Mẫu biến môi trường (Langfuse, Gemini, OpenAI)
├── .gitignore                                    # Loại trừ .env, .venv, __pycache__
├── requirements.txt                              # Danh sách thư viện Python cần thiết
├── README.md                                     # Hướng dẫn cài đặt và chạy lab
├── CHECKPOINTS.md                                # Các mốc kiểm tra tiến độ bài lab
├── RUBRIC.md                                     # Thang điểm đánh giá chi tiết
├── SUBMISSION.md                                 # Mẫu báo cáo nộp bài
└── src/
    └── langfuse_google_adk_and_openai_prompts.py # Mã nguồn gộp 2 bài lab
```

## Yêu cầu hệ thống

- **Python >= 3.10** (bắt buộc cho `google-adk>=2`)
- Tài khoản [Langfuse](https://cloud.langfuse.com) (Public Key & Secret Key)
- [Google AI Studio API Key](https://aistudio.google.com/app/apikey) (cho phần Google ADK)
- [OpenAI API Key](https://platform.openai.com/api-keys) (cho phần Prompt Management)

## Cài đặt & Chạy

1. **Tạo môi trường ảo và cài đặt thư viện:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Trên Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Cấu hình biến môi trường:**

   Sao chép `.env.example` thành `.env` (hoặc export trực tiếp ra shell) và điền các API key của bạn:

   ```bash
   cp .env.example .env
   export LANGFUSE_PUBLIC_KEY="pk-lf-..."
   export LANGFUSE_SECRET_KEY="sk-lf-..."
   export LANGFUSE_BASE_URL="https://cloud.langfuse.com"
   export GOOGLE_API_KEY="..."
   export OPENAI_API_KEY="sk-..."
   ```

3. **Chạy chương trình:**

   ```bash
   python src/langfuse_google_adk_and_openai_prompts.py
   ```

## Nội dung thực hành

### Phần 1: Google ADK + Langfuse (`run_part1_google_adk`)
- **Instrumentation:** Dùng `GoogleADKInstrumentor().instrument()` để tự động gửi OpenTelemetry span về Langfuse.
- **Example 1:** Agent đơn giản (`hello_agent`) với tool `say_hello` chạy qua `runner.run()`.
- **Example 2:** Đặt tên trace, gắn `tags` và `metadata` bằng `propagate_attributes` kết hợp `runner.run_async()`.
- **Example 3:** Pipeline đa tác tử (`Workflow`) gồm `researcher` -> `writer` truyền dữ liệu qua `output_key="research_notes"`.
- **Example 4:** Tạo `predefined_trace_id`, bọc thực thi trong `langfuse.start_as_current_observation()` và gắn điểm đánh giá qua `langfuse.create_score()`.

### Phần 2: Langfuse Prompt Management + OpenAI (`run_part2_openai_prompt_management`)
- Tạo prompt `story_summarization` với biến `{{json_schema}}`, `config` (model, temperature, json_schema) và nhãn `production`.
- Lấy prompt qua `langfuse.get_prompt("story_summarization")` và biên dịch bằng `prompt.compile(...)`.
- Gọi `langfuse.openai.OpenAI` với `response_format={"type": "json_object"}` và tham số `langfuse_prompt=prompt` để liên kết trace với phiên bản prompt.

## Tài liệu tham khảo
- [Google ADK Cookbook](https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/integration_google_adk.ipynb)
- [Prompt Management OpenAI Functions Cookbook](https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/prompt_management_openai_functions.ipynb)
