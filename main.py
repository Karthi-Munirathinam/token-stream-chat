import os
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

#llm
from langchain_openai import ChatOpenAI

#prompt
from langchain_core.messages import HumanMessage, AIMessage

#memory
from memory_store import get_memory, add_message

#env
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY environment variable is required")

# FastAPI app
app = FastAPI()

# Initialize model (streaming enabled)
llm = ChatOpenAI(model="gpt-4o-mini", streaming=True)


@app.post("/chat/{session_id}")
async def chat(session_id: str, request: Request):
    """
    Chat endpoint that processes user messages and generates responses.
    """
    # Get user input from request
    user_input = await request.json()
    user_message = user_input.get("message", "")
    
    user_message_obj = HumanMessage(content=user_message)
    
    # Add user message to memory
    add_message(session_id, "user", user_message_obj.content)

    # Rebuild conversation history from memory
    history = []

    for msg in get_memory(session_id):
        if msg["role"] == "user":
            history.append(HumanMessage(content=msg["content"]))
        else:
            history.append(AIMessage(content=msg["content"]))

    # Streaming generator for Server-Sent Events
    async def token_stream():
        collected = ""
        async for chunk in llm.astream(history + [user_message_obj]):
            token = chunk.content
            collected += token
            # Format as Server-Sent Events
            yield f"event: message\ndata: {token}\n\n"

        # Add assistant reply to memory
        add_message(session_id, "assistant", collected)

    # Return StreamingResponse with Server-Sent Events media type
    return StreamingResponse(token_stream(), media_type="text/event-stream")

    
    