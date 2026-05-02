# Agent-Guided Learning Coach

A minimal AI tutor system where different agents support various learning functions.

## Features

- **Explainer Agent**: Simplifies concepts clearly.
- **Quiz Agent**: Generates relevant questions based on conversation history.
- **Motivation Agent**: Provides encouragement and advice based on progress.
- **Memory & Progress Tracking**: Tracks conversation history and score per subject.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your_api_key_here"
   # On Windows PowerShell: $env:OPENAI_API_KEY="your_api_key_here"
   ```

## Running the App

1. Start the FastAPI Backend:
   ```bash
   uvicorn backend.main:app --reload
   ```

2. Start the Streamlit Frontend:
   ```bash
   streamlit run frontend/app.py
   ```