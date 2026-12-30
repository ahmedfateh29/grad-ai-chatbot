from functools import lru_cache
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import logging
import os
import threading
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()
model_lock = threading.Lock()  # the model answers one request at a time

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get model path from environment variable, with a fallback default
MODEL_PATH = os.getenv("MODEL_PATH", str(Path(__file__).parent / "models" / "qwen2.5-7b-instruct-q4_0-00001-of-00002.gguf"))

CONTEXT_SIZE = 4096
MAX_REPLY_TOKENS = 512
# Earlier messages are dropped, oldest first, beyond this size. Arabic needs about one token per 1-2 characters.
MAX_HISTORY_CHARS = 3000


@lru_cache(maxsize=1)
def get_model():
    """Load the model once, when it is first needed."""
    from llama_cpp import Llama

    return Llama(model_path=MODEL_PATH, n_gpu_layers=int(os.getenv("GPU_LAYERS", "1")), n_ctx=CONTEXT_SIZE, verbose=False)


class Turn(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    history: list[Turn] = []


class ChatResponse(BaseModel):
    reply: str


def build_messages(message: str, history: list[Turn]) -> list[dict]:
    kept, size = [], 0
    for turn in reversed(history):
        size += len(turn.content)
        if size > MAX_HISTORY_CHARS:
            break
        kept.insert(0, turn.model_dump())
    system = "You are a helpful assistant that can respond in both English and Arabic."
    return [{"role": "system", "content": system}, *kept, {"role": "user", "content": message}]


# A plain function: FastAPI runs it in a worker thread, so the server stays responsive.
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        with model_lock:
            response = get_model().create_chat_completion(
                messages=build_messages(request.message, request.history),
                max_tokens=MAX_REPLY_TOKENS,
                temperature=0.7,
            )
    except Exception:
        logging.exception("The model failed to answer")
        raise HTTPException(status_code=500, detail="The model could not answer")
    return ChatResponse(reply=response["choices"][0]["message"]["content"])


if __name__ == "__main__":
    print("Starting Qwen 2.5-7B ChatGPT Backend...")
    get_model()
    uvicorn.run(app, host="127.0.0.1", port=8080)
