# Qwen 2.5-7B Chat Application

A chat application using the Qwen 2.5-7B language model, with a React frontend and FastAPI backend.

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

## Troubleshooting

- Ensure backend is running on port 8080.
- Model files must be present in `models/`.
- For CORS issues, check backend CORS settings.

## License

MIT