from app.core.llm_client import get_gemini_client

async def generate_stream(prompt: str):
    client = get_gemini_client()
    model = client.GenerativeModel("gemini-2.0-flash")

    # Stream tokens from Gemini model
    for chunk in model.generate_content(prompt, stream=True):
        if hasattr(chunk, "text") and chunk.text:
            yield chunk.text
