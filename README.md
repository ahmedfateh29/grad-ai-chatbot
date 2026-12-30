# Qwen 2.5-7B Chat Application

A chat application using the Qwen 2.5-7B language model, with a React frontend and FastAPI backend.

The model runs on your own computer, answers in English and Arabic, and remembers the current conversation (the oldest messages are dropped when it grows long).

Past chats are listed in the sidebar, where you can reopen or delete them. They are stored in your browser only.

## Project Structure

```
.
├── backend.py
├── environment.yml
├── models/
│   └── qwen2.5-7b-instruct-q4_0-00001-of-00002.gguf
│   └── qwen2.5-7b-instruct-q4_0-00002-of-00002.gguf
├── chat-ui/
│   ├── package.json
│   ├── src/
│   └── ...
└── README.md
```

## Backend

- **[backend.py](backend.py)**: FastAPI server using llama-cpp-python to run Qwen 2.5-7B.
- **[environment.yml](environment.yml)**: Conda environment for backend dependencies.
- **Model files**: Place Qwen GGUF files in the `models/` directory.

### Running the Backend

```sh
conda env create -f environment.yml
conda activate grad
python backend.py
```
Runs on [http://localhost:8080](http://localhost:8080).

## Frontend

- **[chat-ui/](chat-ui/)**: React app for chat UI.

### Running the Frontend

```sh
cd chat-ui
npm install
npm start
```
Runs on [http://localhost:3000](http://localhost:3000).

## Usage

- Open [http://localhost:3000](http://localhost:3000) in your browser.
- Type messages and chat with the AI.

## Test

```sh
pip install pytest httpx
python -m pytest tests
```

The tests use a stand-in for the model, so they need no model files.

## Settings

| Variable | Purpose |
|---|---|
| `MODEL_PATH` | Path of the first GGUF file. The default is the file in `models/` |
| `GPU_LAYERS` | Layers to run on the GPU. The default is 1 |

## Troubleshooting

- Ensure backend is running on port 8080.
- Model files must be present in `models/`.
- For CORS issues, check backend CORS settings.

## License

MIT