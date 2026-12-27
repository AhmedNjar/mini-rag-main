# mini-rag

This is a minimal implementation of RAG model fro question answering.

## Requirements

- python 3.8 or later

## Installation

### Install the required packages

```bash
$ pip install -r requirements.txt
```

### Setup the environment variables

```bash
$ cp .env.example .env
```

Set your environment variables in the `.env` file.

## Run the FastAPI server

```bash
$ uvicorn src.main:app --reload --host 0.0.0.0 --port 5000
```