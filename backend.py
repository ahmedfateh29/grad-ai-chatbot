from fastapi import FastAPI
from pydantic import BaseModel
from llama_cpp import Llama
import os
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get model path from environment variable, with a fallback default
MODEL_PATH = os.getenv("MODEL_PATH", "C:/Users/a7med/OneDrive/Desktop/Grad/models/qwen2.5-7b-instruct-q4_0-00001-of-00002.gguf")

# Load the Q4_0 model (first part of split files)
llm = Llama(
    model_path=MODEL_PATH,
    n_gpu_layers=1,  # Use GPU acceleration
    n_ctx=2048,      # Context window
    verbose=True
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        # Generate response using the model
        response = llm.create_chat_completion(
            messages=[
                {"role": "system", "content": "You are a helpful assistant that can respond in both English and Arabic."},
                {"role": "user", "content": request.message}
            ],
            max_tokens=512,
            temperature=0.7
        )
        
        return ChatResponse(reply=response['choices'][0]['message']['content'])
    except Exception as e:
        print(f"Error: {str(e)}")
        return ChatResponse(reply=f"Error: {str(e)}")

if __name__ == "__main__":
    print("Starting Qwen 2.5-7B ChatGPT Backend...")
    uvicorn.run(app, host="127.0.0.1", port=8080)
