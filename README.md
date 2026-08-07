# mini-rag

This is a minimal implementation of the RAG model for question answering.

## Requirements

- python 3.8 or later

### install python using minicoda

1) Download and install MiniConda from [here](https://docs.conda.io/en/latest/miniconda.html)

2) Create a new environment using the following command:

```bash

$ conda create -n mini-rag python=3.8
```

3) Activate the environment:

```bash
$ conda activate mini-rag python=3.8
```

## Installation

### Install the required packages

```bash
$ pip install -r requirements.txt
```

### setup the environment variables

```bash
$ cp .env.example .env
```

set your environment variables in the `env` file. like `OPENAI_API_KEY` value.

### Run Docker Compose Services

```bash
$ cd docker
$ cp .env.example .env
```
update .env with your credentials

```bash
$ cd docker
$ sudo docker compose up -d
```

## Run the FastApi server 

```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

```bash
.\.venv\Scripts\Activate.ps1
```

```bash
python -m uvicorn src.main:app --reload
```

