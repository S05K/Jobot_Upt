from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
import json
from app.models.schemas import UserInputSchema
from app.services.chatbot_service import generate_stream
from app.core.logger import get_logger


logger = get_logger(__name__)

router = APIRouter(prefix="/chat", tags=["Chatbot"])


@router.post("/message")
async def receive_user_message(payload: UserInputSchema):
    """
    Accepts user input / profile + the main query.
    (Non-streaming endpoint)
    """

    return {
        "status": "success",
        "message": "Payload received successfully",
        "data": payload.dict()
    }


@router.post("/message/stream")
async def stream_user_message(payload: UserInputSchema):
    """
    Streaming endpoint that sends partial LLM tokens in real-time.
    Logs are added for:
    - Incoming request
    - Prompt generation
    - Stream start/end
    - Each token chunk
    - Errors
    """

    # Log incoming user request
    logger.info("Received streaming request from user")
    logger.debug(f"Payload received: {payload.dict()}")

    # Build final prompt from user profile data
    prompt = (
        f"User education_level: {payload.education_level}\n"
        f"Career goal: {payload.career_goal}\n"
        f"User query: {payload.query}\n\n"
        "Generate the most helpful banking career guidance."
    )

    logger.info("Generated final prompt for Gemini")
    logger.debug(f"Prompt: {prompt}")


    async def token_generator():
        try:
            logger.info("Starting token streaming from Gemini...")
            async for chunk in generate_stream(prompt):

                logger.debug(f"Stream token received: {chunk}")

                # Convert each token into JSON
                json_chunk = {"token": chunk}
                yield json.dumps(json_chunk) + "\n"

            logger.info("Completed receiving all tokens from Gemini stream.")

        except Exception as e:
            logger.error(f"Error during token streaming: {str(e)}", exc_info=True)
            # Also yield error to client
            yield json.dumps({"error": "Streaming failed"}) + "\n"

    return StreamingResponse(
        token_generator(),
        media_type="application/x-ndjson"
    )
