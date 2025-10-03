# Qwen 2.5-7B Chat Application

This project implements a chat application using the Qwen 2.5-7B language model with a React frontend and FastAPI backend.

## Project Components

### Backend (`backend.py`)
- **FastAPI Server**: Handles API requests from the frontend
- **Llama CPP Integration**: Loads and runs the Qwen 2.5-7B model
- **Chat Endpoint**: Processes user messages and returns AI responses
- **CORS Configuration**: Enables cross-origin requests from the React frontend

### Frontend (`chat-ui/`)
- **React Application**: Modern UI for interacting with the AI
- **Components**:
  - `ChatMessage.js`: Displays individual chat messages
  - `ChatInput.js`: Handles user input and message submission
- **API Integration**: Connects to the backend server using Axios
- **Responsive Design**: Clean interface with typing indicators and message history

### Model Files (`models/`)
- **Qwen 2.5-7B**: Quantized model files in GGUF format
  - `qwen2.5-7b-instruct-q4_0-00001-of-00002.gguf`
  - `qwen2.5-7b-instruct-q4_0-00002-of-00002.gguf`

## Setup and Usage

1. **Start the Backend**:
   ```
   python backend.py
   ```
   The server will run on `http://localhost:8080`

2. **Start the Frontend**:
   ```
   cd chat-ui
   npm install
   npm start
   ```
   The React app will run on `http://localhost:3000`

3. **Using the Application**:
   - Open your browser to `http://localhost:3000`
   - Type messages in the input field and press Enter or click Send
   - The AI will respond with generated text

## Troubleshooting

If you encounter the error "not connected to the server":
- Ensure the backend server is running on port 8000
- Check that the frontend is configured to connect to the correct port
- Verify that the model files are in the correct location and accessible

## System Requirements

- Python 3.8+ with FastAPI and llama-cpp-python
- Node.js and npm for the React frontend
- GPU recommended for better performance (CUDA support)
- Sufficient RAM to load the language model (8GB+ recommended)