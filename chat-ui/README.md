# Frontend for Qwen Chat Application

This directory contains the React-based frontend for the Qwen Chat Application.

> **Note:** This is only one part of the project. For full setup instructions, including how to run the backend, please see the [main README.md file](../../README.md) in the root directory.

## ✨ Features

- **Interactive Chat:** Real-time, responsive chat interface.
- **Simple & Clean UI:** A minimal design focused on the conversation.
- **Built with React:** A modern, component-based user interface.

## 🚀 Quick Start

These instructions assume you have already set up and started the backend server.

### Prerequisites

You need to have [Node.js](https://nodejs.org/) (v18.x or higher) and npm installed.

### Installation

1.  **Install Dependencies**

    From within the `chat-ui` directory, run:
    ```bash
    npm install
    ```

2.  **Set Up Environment Variables**

    Create a `.env` file in this directory (`chat-ui/.env`) and add the URL for the backend API. The backend runs on port `8080`.
    ```env
    REACT_APP_API_URL=http://localhost:8080/chat
    ```

3.  **Run the Application**

    This command starts the development server and opens the app in your browser.
    ```bash
    npm start
    ```
    The application will be available at `http://localhost:3000`.