# AI Resume Critiquer

A simple Python application that analyzes resumes using AI and provides feedback to help users improve their CVs.

## Features

- Upload a resume in PDF or TXT format.
- Enter a specific job role (optional).
- Get feedback on skills, experience and resume structure.
- Receive suggestions for improvement.

## Technologies

- Python
- Streamlit
- OpenRouter API
- PyPDF2
- python-dotenv

## Installation

Install the required dependencies using uv:

```bash
uv sync
```

Create a `.env` file in the project folder and add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key
```

You can get an API key from https://openrouter.ai/keys

## Run the application

```bash
uv run streamlit run main.py
```

## How it works

The application extracts text from the uploaded resume and sends it to OpenRouter using the `openrouter/free` model router. The generated feedback is then displayed in the Streamlit interface.