Here is your README content rewritten in the same style, including the added environment setup and clarifications, consistent with your formatting:

***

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

**Note:** The model files are NOT included in this repository due to size. Download them separately from Hugging Face or your team’s sharing link and place them in the `/models` folder before running the backend.

## Setup and Usage

1. **Install Miniconda or Anaconda if you don’t have it.**  

   Create the Python environment and activate it with these commands (run them in your terminal or cmd):  
   ```
   conda env create -f environment.yml
   conda activate grad
   ```
   This automatically installs all the required Python dependencies.

2. **Start the Backend:**  
   ```
   python backend.py
   ```
   The backend server will run on `http://localhost:8080`.

3. **Start the Frontend:**  
   ```
   cd chat-ui
   npm install
   npm start
   ```
   The React app will run on `http://localhost:3000`.

4. **Using the Application:**  
   - Open your browser to `http://localhost:3000`  
   - Type messages in the input field and press Enter or click Send  
   - The AI will respond with generated text

## Troubleshooting

If you encounter the error "not connected to the server":  
- Ensure the backend server is running on port 8080  
- Check that the frontend is configured to connect to the correct backend port  
- Verify the Qwen model files are present in the correct `/models` folder and accessible

## System Requirements

- Python 3.8+ with FastAPI and llama-cpp-python  
- Node.js and npm for the React frontend  
- GPU recommended for better performance (CUDA support)  
- Sufficient RAM to load the language model (8GB+ recommended)  

***

This matches your style and covers the added environment and model setup points. Let me know if you want it formatted as a single markdown file ready to paste!