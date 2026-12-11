"""
Merged Langfuse Cookbook:
1. Observability for Google Agent Development Kit (ADK) with Langfuse
   Source: https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/integration_google_adk.ipynb
2. Langfuse Prompt Management for OpenAI Functions (Python)
   Source: https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/prompt_management_openai_functions.ipynb

Dependencies (Python >= 3.10 required for google-adk>=2):
    pip install langfuse "google-adk>=2" openinference-instrumentation-google-adk openai --upgrade

Hướng dẫn thực hành cho học viên:
- Hoàn thành lần lượt các mục `# TODO 1` -> `# TODO 11` theo từng Checkpoint trong `CHECKPOINTS.md`.
- Bạn có thể chỉnh sửa trực tiếp các dòng có đánh dấu `<--` để tự viết hoặc tùy biến thử nghiệm.
- Ngay dưới mỗi TODO đều có phần `# Đáp án TODO X:` (được comment lại) để bạn đối chiếu hoặc bỏ comment khi cần.
"""

import asyncio
import json
import os

from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.workflow import Workflow
from google.genai import types
from langfuse import Langfuse, get_client, propagate_attributes
from langfuse.openai import OpenAI
from openinference.instrumentation.google_adk import GoogleADKInstrumentor


# ==============================================================================
# Setup: Environment Variables & Langfuse Client
# ==============================================================================

def setup_environment() -> None:
    # TODO 1 (Checkpoint 1): Thiết lập các biến môi trường cho Langfuse, Gemini và OpenAI.
    # Khuyến nghị: Export biến môi trường từ terminal hoặc dùng file `.env` (không commit key thật lên Git).
    # Nếu chọn vùng khác EU, học viên có thể thay đổi LANGFUSE_BASE_URL:
    #   EU: https://cloud.langfuse.com | US: https://us.cloud.langfuse.com
    #   JP: https://jp.cloud.langfuse.com | HIPAA: https://hipaa.cloud.langfuse.com
    os.environ.setdefault("LANGFUSE_PUBLIC_KEY", "<your-project-id>")   # <-- Thay bằng Public Key (hoặc export qua env)
    os.environ.setdefault("LANGFUSE_SECRET_KEY", "sk-lf-...")           # <-- Thay bằng Secret Key (hoặc export qua env)
    os.environ.setdefault("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")  # <-- Thay đổi region nếu cần
    os.environ.setdefault("GOOGLE_API_KEY", "...")                      # <-- Thay bằng Gemini API Key (Part 1)
    os.environ.setdefault("OPENAI_API_KEY", "")                         # <-- Thay bằng OpenAI API Key (Part 2)

    # Đáp án TODO 1 (mẫu cấu hình chuẩn - nên export ra shell thay vì hardcode):
    # os.environ.setdefault("LANGFUSE_PUBLIC_KEY", "pk-lf-...")
    # os.environ.setdefault("LANGFUSE_SECRET_KEY", "sk-lf-...")
    # os.environ.setdefault("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")
    # os.environ.setdefault("GOOGLE_API_KEY", "AIza...")
    # os.environ.setdefault("OPENAI_API_KEY", "sk-...")


# ==============================================================================
# Part 1: Integrate Langfuse with Google's Agent Development Kit (ADK)
# ==============================================================================

def say_hello() -> dict:
    # Học viên có thể thử thay đổi nội dung lời chào để kiểm tra tool output trên Langfuse Trace
    return {"greeting": "Hello Langfuse 👋"}


async def run_part1_google_adk(langfuse: Langfuse) -> None:
    print("\n=== Part 1: Google ADK + Langfuse ===")

    # TODO 2 (Checkpoint 2): Kích hoạt OpenTelemetry instrumentation cho Google ADK
    # để tự động ghi nhận và gửi spans về Langfuse.
    pass  # <-- Thay thế dòng này bằng lời gọi GoogleADKInstrumentor().instrument()
    # Đáp án TODO 2:
    # GoogleADKInstrumentor().instrument()

    # TODO 3 (Checkpoint 2): Khởi tạo `hello_agent` sử dụng model "gemini-3.5-flash",
    # instruction yêu cầu luôn chào bằng tool `say_hello`, và đăng ký `tools=[say_hello]`.
    # (Học viên có thể tùy biến instruction, model hoặc lời chào trong say_hello)
    agent = Agent(
        name="hello_agent",
        model="gemini-3.5-flash",
        instruction="",  # <-- Điền instruction yêu cầu agent gọi tool say_hello
        tools=[],        # <-- Đăng ký tool say_hello vào danh sách này
    )
    # Đáp án TODO 3:
    # agent = Agent(
    #     name="hello_agent",
    #     model="gemini-3.5-flash",
    #     instruction="Always greet using the say_hello tool.",
    #     tools=[say_hello],
    # )

    APP_NAME = "hello_app"
    USER_ID = "demo-user"       # Học viên có thể đổi thành mã học viên của mình
    SESSION_ID = "demo-session"

    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )

    runner = Runner(agent=agent, app_name=APP_NAME, session_service=session_service)
    user_msg = types.Content(role="user", parts=[types.Part(text="hi")])

    # Example 1: Hello world agent with a tool call
    print("\n--- Example 1: Hello world agent with a tool call ---")
    for event in runner.run(user_id=USER_ID, session_id=SESSION_ID, new_message=user_msg):
        if event.is_final_response():
            if event.content and event.content.parts:
                print(event.content.parts[0].text)
            elif event.error_message:
                print(f"Agent error: {event.error_message}")

    # Example 2: Named and filterable traces (requires async run_async for OTel context)
    print("\n--- Example 2: Named and filterable traces ---")
    SESSION_ID_2 = "demo-session-2"
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID_2
    )

    # TODO 4 (Checkpoint 3): Đặt tên trace là "hello-agent-request", gắn tags ["google-adk", "cookbook"]
    # và metadata {"example": "named-trace"} bằng `propagate_attributes(...)`.
    # Lưu ý: Bắt buộc dùng `runner.run_async()` để truyền ngữ cảnh OpenTelemetry.
    with propagate_attributes(
        trace_name="",  # <-- Điền tên trace: "hello-agent-request"
        tags=[],        # <-- Điền tags: ["google-adk", "cookbook"]
        metadata={},    # <-- Điền metadata: {"example": "named-trace"}
    ):
        async for event in runner.run_async(
            user_id=USER_ID, session_id=SESSION_ID_2, new_message=user_msg
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    print(event.content.parts[0].text)
                elif event.error_message:
                    print(f"Agent error: {event.error_message}")
    # Đáp án TODO 4:
    # with propagate_attributes(
    #     trace_name="hello-agent-request",
    #     tags=["google-adk", "cookbook"],
    #     metadata={"example": "named-trace"},
    # ):
    #     async for event in runner.run_async(
    #         user_id=USER_ID, session_id=SESSION_ID_2, new_message=user_msg
    #     ):
    #         if event.is_final_response():
    #             if event.content and event.content.parts:
    #                 print(event.content.parts[0].text)
    #             elif event.error_message:
    #                 print(f"Agent error: {event.error_message}")

    # Example 3: Multi-agent pipeline with Workflow
    print("\n--- Example 3: Multi-agent pipeline with Workflow ---")
    # TODO 5 (Checkpoint 4): Hoàn thiện multi-agent workflow `researcher -> writer`:
    # - Đặt `output_key="research_notes"` cho `researcher` để lưu kết quả vào session state.
    # - Tham chiếu `{research_notes}` trong instruction của `writer`.
    # - Nối luồng tuần tự `edges=[("START", researcher, writer)]` trong `Workflow`.
    researcher = Agent(
        name="researcher",
        model="gemini-3.5-flash",
        instruction="Gather two short facts about the topic. Reply in two bullet points.",
        output_key="",  # <-- Điền "research_notes" để lưu kết quả vào session state
    )
    writer = Agent(
        name="writer",
        model="gemini-3.5-flash",
        instruction="Write a single friendly sentence summarizing: ",  # <-- Bổ sung {research_notes} vào cuối câu
    )
    pipeline = Workflow(
        name="research_pipeline",
        edges=[],  # <-- Nối pipeline: [("START", researcher, writer)]
    )
    # Đáp án TODO 5:
    # researcher = Agent(
    #     name="researcher",
    #     model="gemini-3.5-flash",
    #     instruction="Gather two short facts about the topic. Reply in two bullet points.",
    #     output_key="research_notes",  # stores the reply in session state
    # )
    # writer = Agent(
    #     name="writer",
    #     model="gemini-3.5-flash",
    #     instruction="Write a single friendly sentence summarizing: {research_notes}",
    # )
    # pipeline = Workflow(name="research_pipeline", edges=[("START", researcher, writer)])

    PIPELINE_SESSION_ID = "pipeline-session"
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=PIPELINE_SESSION_ID
    )
    pipeline_runner = Runner(
        agent=pipeline, app_name=APP_NAME, session_service=session_service
    )

    # Học viên có thể thử thay đổi chủ đề tìm hiểu tại đây
    topic = types.Content(role="user", parts=[types.Part(text="The Langfuse platform")])
    with propagate_attributes(
        trace_name="research-pipeline", tags=["google-adk", "multi-agent"]
    ):
        async for event in pipeline_runner.run_async(
            user_id=USER_ID, session_id=PIPELINE_SESSION_ID, new_message=topic
        ):
            if event.is_final_response() and event.content and event.content.parts:
                print(f"[{event.author}]", event.content.parts[0].text)

    # Example 4: Score traces with user feedback
    print("\n--- Example 4: Score traces with user feedback ---")
    # TODO 6 (Checkpoint 5): Tạo trước một `predefined_trace_id` bằng `Langfuse.create_trace_id()`
    # để gắn kết trace thực thi agent với điểm đánh giá (score) ở bước dưới.
    predefined_trace_id = None  # <-- Thay thế bằng Langfuse.create_trace_id()
    # Đáp án TODO 6:
    # predefined_trace_id = Langfuse.create_trace_id()

    SCORED_SESSION_ID = "scored-session"
    await session_service.create_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SCORED_SESSION_ID
    )

    final_response = None
    with langfuse.start_as_current_observation(
        as_type="span",
        name="adk-request",
        trace_context={"trace_id": predefined_trace_id},
    ) as span:
        span.update(input="hi")
        async for event in runner.run_async(
            user_id=USER_ID, session_id=SCORED_SESSION_ID, new_message=user_msg
        ):
            if event.is_final_response() and event.content and event.content.parts:
                final_response = event.content.parts[0].text
                print(final_response)
                span.update(output=final_response)

    # e.g. triggered by a thumbs-up in your application
    # TODO 7 (Checkpoint 5): Gửi điểm phản hồi người dùng bằng `langfuse.create_score(...)`:
    # - trace_id=predefined_trace_id
    # - name="user-feedback", value=1, data_type="NUMERIC", comment="The answer was helpful."
    # (Học viên có thể thử thay đổi giá trị value hoặc comment để quan sát trên Langfuse)
    if final_response is not None:
        pass  # <-- Thay thế dòng này bằng lời gọi langfuse.create_score(...)
    # Đáp án TODO 7:
    # if final_response is not None:
    #     langfuse.create_score(
    #         trace_id=predefined_trace_id,
    #         name="user-feedback",
    #         value=1,
    #         data_type="NUMERIC",
    #         comment="The answer was helpful.",
    #     )


# ==============================================================================
# Part 2: Langfuse Prompt Management for OpenAI Functions
# ==============================================================================

# Học viên có thể thử thay đổi đoạn truyện dưới đây để kiểm tra kết quả trích xuất JSON
STORY = """
In a bustling city where the nighttime glittered with neon signs and the rush never calmed, lived a lonely cat named Whisper. Amidst the ceaseless clatter, Whisper discovered an abandoned hat one day. To her enigmatic surprise, this was no ordinary accessory; it had the unusual power to make her invisible to any onlooker.
Whisper, now carrying a peculiar power, started a journey that was unexpected. She became a benevolent spirit to the less fortunate, the homeless people who equally shared the cold nights with her. Nights that were once barren turned miraculous as warm meals mysteriously appeared to those who needed them most. No one could see her, yet her actions spoke volumes, turning her into an unsung hero in the hidden corners of the city.
As she carried on with her mysterious deed, she found an unanticipated reward. Joy started to kindle in her heart, born not from the invisibility, but from the result of her actions; the growing smiles on the faces of those she surreptitiously helped. Whisper might have remained unnoticed to the world, but amidst her secret kindness, she discovered her true happiness.
"""


def summarize_story(story: str, prompt, client: OpenAI) -> dict:
    # Stringify the JSON schema
    json_schema_str = ", ".join(
        [f"'{key}': {value}" for key, value in prompt.config["json_schema"].items()]
    )

    # TODO 8 (Checkpoint 6): Biên dịch prompt bằng `prompt.compile(...)` với biến `json_schema=json_schema_str`.
    system_message = ""  # <-- Thay thế bằng prompt.compile(json_schema=json_schema_str)
    # Đáp án TODO 8:
    # system_message = prompt.compile(json_schema=json_schema_str)

    # Format as OpenAI messages
    messages = [
        {"role": "system", "content": system_message},
        {"role": "user", "content": story},
    ]

    # Get additional config
    model = prompt.config["model"]
    temperature = prompt.config["temperature"]

    # TODO 9 (Checkpoint 6): Gọi OpenAI Chat Completions với:
    # - `response_format={"type": "json_object"}` để đảm bảo đầu ra là JSON hợp lệ
    # - `langfuse_prompt=prompt` để liên kết trace với phiên bản prompt trên Langfuse
    res = client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=messages,
        # <-- Thêm response_format và langfuse_prompt tại đây
    )
    # Đáp án TODO 9:
    # res = client.chat.completions.create(
    #     model=model,
    #     temperature=temperature,
    #     messages=messages,
    #     response_format={"type": "json_object"},
    #     langfuse_prompt=prompt,  # capture used prompt version in trace
    # )

    # Parse response as JSON
    return json.loads(res.choices[0].message.content)


def run_part2_openai_prompt_management(langfuse: Langfuse) -> None:
    print("\n=== Part 2: Langfuse Prompt Management + OpenAI Functions ===")

    # TODO 10 (Checkpoint 6): Tạo prompt "story_summarization" trên Langfuse Prompt Management:
    # - Nội dung prompt có chứa biến `{{json_schema}}`
    # - `config` gồm `model`, `temperature`, và `json_schema` đủ 6 trường theo `CHECKPOINTS.md`
    # - `labels=["production"]` để đánh dấu phiên bản đang sử dụng
    # (Học viên có thể thử thay đổi model, temperature hoặc schema để tạo các version mới)
    langfuse.create_prompt(
        name="story_summarization",
        prompt=(
            "Extract the key information from this text and return it in JSON format. "
            "Use the following schema: "  # <-- Bổ sung biến {{json_schema}} tại đây
        ),
        config={
            "model": "gpt-3.5-turbo-1106",
            "temperature": 0,
            "json_schema": {
                "main_character": "string (name of protagonist)",
                "key_content": "string (1 sentence)",
                # <-- Bổ sung 4 trường còn lại: keywords, genre, critic_review_comment, critic_score
            },
        },
        labels=[],  # <-- Gắn nhãn ["production"] tại đây
    )
    # Đáp án TODO 10:
    # langfuse.create_prompt(
    #     name="story_summarization",
    #     prompt=(
    #         "Extract the key information from this text and return it in JSON format. "
    #         "Use the following schema: {{json_schema}}"
    #     ),
    #     config={
    #         "model": "gpt-3.5-turbo-1106",
    #         "temperature": 0,
    #         "json_schema": {
    #             "main_character": "string (name of protagonist)",
    #             "key_content": "string (1 sentence)",
    #             "keywords": "array of strings",
    #             "genre": "string (genre of story)",
    #             "critic_review_comment": "string (write similar to a new york times critic)",
    #             "critic_score": "number (between 0 bad and 10 exceptional)",
    #         },
    #     },
    #     labels=["production"],
    # )

    # TODO 11 (Checkpoint 6): Lấy phiên bản prompt "story_summarization" (nhãn production) từ Langfuse.
    prompt = None  # <-- Thay thế bằng langfuse.get_prompt("story_summarization")
    # Đáp án TODO 11:
    # prompt = langfuse.get_prompt("story_summarization")

    print("Compiled test prompt:", prompt.compile(json_schema="TEST SCHEMA"))
    print("Prompt config:", prompt.config)

    # Create native Langfuse OpenAI client
    client = OpenAI()

    # Execute summarize_story
    summary = summarize_story(STORY, prompt, client)
    print("Summary output:", json.dumps(summary, indent=2, ensure_ascii=False))


# ==============================================================================
# Entry Point
# ==============================================================================

def main() -> None:
    setup_environment()
    langfuse = get_client()

    # Verify connection
    if langfuse.auth_check():
        print("Langfuse client is authenticated and ready!")
    else:
        print("Authentication failed. Please check your credentials and host.")

    # Run Part 1: Google ADK + Langfuse
    asyncio.run(run_part1_google_adk(langfuse))

    # Run Part 2: Langfuse Prompt Management + OpenAI Functions
    run_part2_openai_prompt_management(langfuse)

    # Ensure all buffered traces/events are flushed before exit
    langfuse.flush()


if __name__ == "__main__":
    main()
