# Q1 - Flask Hello World

A simple Flask web application running in Docker.

## Project Structure
Q1/
├── Dockerfile
├── docker-compose.yaml
├── requirements.txt
└── q1.py

## Requirements

- Docker
- Docker Compose

## How to Run

### With Docker Compose (recommended)
```bash
docker compose up --build
```

### With Docker only
```bash
docker build -t q1 .
docker run -p 5001:5000 q1
```

## Usage

Open your browser at: http://localhost:5001

You should see: `Hello World lash`

## Stop the App

Ctrl + C

## Tech Stack

- Python 3.13
- Flask
- Docker
