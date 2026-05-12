# AI Voice Gateway

Production-style realtime AI voice gateway built using FastAPI, WebSockets, Redis, Docker, async Python, and streaming AI orchestration patterns.

This project demonstrates scalable AI infrastructure engineering for realtime conversational systems.

---

# Features

## Core Features

- Realtime WebSocket AI communication
- JWT-based authentication
- Redis-backed distributed session coordination
- Concurrent connection limiting
- Async streaming architecture
- Browser microphone streaming
- AI response streaming
- Graceful fallback handling
- Circuit breaker style resilience
- Dockerized deployment
- Prometheus metrics instrumentation
- Session lifecycle management
- Cost + latency tracking

---

# Tech Stack

## Backend

- FastAPI
- AsyncIO
- WebSockets
- Redis
- Uvicorn
- Docker

## Frontend

- Vanilla HTML/CSS/JavaScript
- Browser MediaRecorder API
- WebSocket client streaming

## Infrastructure

- Docker Compose
- Redis
- JWT Authentication

---

# Architecture Overview

```text
Browser Client
    │
    │ WebSocket
    ▼
FastAPI Gateway
    │
    ├── JWT Authentication
    ├── Session Manager
    ├── Concurrency Control
    ├── Redis Coordination
    ├── Streaming Pipeline
    ├── Metrics Collection
    └── AI Provider Layer
            │
            ├── OpenAI
            └── Fallback Responses
```

---

# System Design Goals

This project was designed to simulate a production-ready AI voice infrastructure layer.

Key engineering priorities:

- low-latency streaming
- async concurrency
- resilience under failure
- horizontal scalability
- observability
- realtime orchestration
- distributed coordination

---

# Project Structure

```text
ai-voice-gateway/
│
├── app/
│   ├── auth/
│   ├── services/
│   ├── websocket/
│   ├── sessions/
│   ├── tools/
│   ├── providers/
│   ├── logger.py
│   ├── config.py
│   └── main.py
│
├── frontend/
│   └── index.html
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Implemented Engineering Features

## 1. Realtime WebSocket Gateway

The system uses FastAPI WebSockets for realtime bidirectional communication.

Supports:

- low latency streaming
- realtime AI responses
- browser-based communication
- binary audio frames

---

## 2. JWT Authentication

Every websocket connection requires JWT authentication.

Flow:

```text
Client → /token → JWT
Client → websocket connection with token
Gateway validates token
Connection accepted/rejected
```

---

## 3. Redis Distributed Coordination

Redis is used for:

- concurrent call counting
- distributed state tracking
- scalable session coordination
- rate limiting support

This enables horizontal scaling patterns.

---

## 4. Concurrency Limiting

The gateway prevents excessive concurrent connections per user.

Example:

```python
MAX_CONCURRENT_CALLS = 3
```

If exceeded:

- connection rejected
- metrics updated
- session safely cleaned

---

## 5. Streaming AI Responses

Responses are streamed chunk-by-chunk to simulate realtime conversational AI systems.

This mimics:

- token streaming
- incremental generation
- low-latency user experience

---

## 6. Microphone Streaming

Frontend supports microphone capture using:

```javascript
navigator.mediaDevices.getUserMedia()
```

Audio chunks are streamed over WebSockets as binary frames.

---

## 7. Resilience + Fallback Handling

The system gracefully handles:

- invalid API keys
- provider outages
- upstream failures
- websocket disconnects

Fallback responses are automatically triggered.

Example:

```text
OpenAI service failure occurred. Fallback response activated.
```

---

## 8. Metrics + Observability

Prometheus metrics included:

- active websocket connections
- total connections
- pipeline latency
- total messages
- rejection counts
- estimated AI cost

This simulates production observability patterns.

---

# Scaling Strategy

This architecture was intentionally designed for horizontal scalability.

## Stateless Gateway Nodes

FastAPI instances remain stateless.

State coordination happens through Redis.

---

## Horizontal Scaling

Can scale using:

```text
Nginx / Load Balancer
        │
 ┌──────┴──────┐
 │             │
Gateway 1   Gateway 2
 │             │
 └──── Redis ──┘
```

---

## Async Architecture

The entire websocket pipeline uses async Python:

- non-blocking IO
- concurrent session handling
- efficient streaming
- scalable event loop model

---

# Tradeoffs

## Why WebSockets?

Chosen because:

- lower latency than HTTP polling
- realtime bidirectional communication
- ideal for AI streaming systems

---

## Why Redis?

Chosen because:

- extremely fast
- lightweight
- ideal for distributed counters/state
- common production infra component

---

## Why FastAPI?

Chosen because:

- async-native
- excellent websocket support
- fast development
- production-ready ecosystem

---

# Known Limitations

This project intentionally focuses more on backend AI infrastructure engineering than full multimedia processing.

Current limitations:

- simulated TTS streaming
- no full STT pipeline yet
- no actual audio synthesis
- Pipecat-inspired architecture rather than full Pipecat runtime

These can be extended later.

---

# Setup Instructions

## Prerequisites

Install:

- Docker Desktop
- Python 3.11+
- Git

---

# 1. Clone Repository

```bash
git clone <your-repository-url>
cd ai-voice-gateway
```

---

# 2. Configure Environment Variables

Create:

```text
.env
```

Example:

```env
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET=supersecretkey
MAX_CONCURRENT_CALLS=3
```

---

# 3. Start Backend Services

Run:

```bash
docker-compose up --build
```

Expected output:

```text
Uvicorn running on http://0.0.0.0:8000
Redis ready to accept connections
```

---

# 4. Generate JWT Token

Open browser:

```text
http://localhost:8000/token?user_id=nitin
```

Copy the returned token.

Example:

```json
{
  "token": "eyJhbGciOi..."
}
```

---

# 5. Start Frontend

Open new terminal:

```bash
cd frontend
python -m http.server 5500
```

---

# 6. Open Frontend

Visit:

```text
http://localhost:5500
```

Paste JWT token when prompted.

---

# 7. Test Realtime AI Streaming

Example prompts:

```text
Explain Redis simply
What is Docker?
How does FastAPI work?
```

---

# 8. Test Microphone Streaming

Click:

```text
Start Microphone
```

Allow microphone permissions in browser.

Audio chunks will stream to backend.

---

# 9. Test Failure Handling

To simulate provider outage:

- set invalid OpenAI API key
- rebuild containers

Expected fallback behavior:

```text
OpenAI service failure occurred. Fallback response activated.
```

---

# 10. Stop Services

Press:

```text
CTRL + C
```

Then:

```bash
docker-compose down
```

---

# Example Logs

## Successful Connection

```text
WebSocket accepted
Session started
connection open
```

---

## Concurrency Rejection

```text
Concurrency limit exceeded
```

---

## AI Fallback

```text
OpenAI service failure occurred
```

---

# Client Testing Guide

## Basic Functional Testing

### Test 1 — Backend Startup

Verify:

- Docker containers start correctly
- Redis initializes
- FastAPI server starts

Expected:

```text
Uvicorn running on http://0.0.0.0:8000
```

---

### Test 2 — JWT Authentication

Visit:

```text
http://localhost:8000/token?user_id=test
```

Expected:

- valid JWT token returned

---

### Test 3 — WebSocket Connection

Open frontend:

```text
http://localhost:5500
```

Paste JWT token.

Expected:

- Connected status shown
- websocket accepted in backend logs

---

### Test 4 — AI Streaming

Send prompts such as:

```text
Explain Redis simply
What is FastAPI?
```

Expected:

- streamed AI response
- realtime UI updates

---

### Test 5 — Microphone Streaming

Click:

```text
Start Microphone
```

Allow browser microphone permissions.

Expected:

- browser captures audio
- binary frames sent to backend

---

### Test 6 — Resilience Testing

Set invalid OpenAI API key.

Rebuild:

```bash
docker-compose up --build
```

Expected:

```text
OpenAI service failure occurred. Fallback response activated.
```

---

### Test 7 — Concurrency Testing

Open multiple browser tabs simultaneously.

Expected:

```text
Concurrency limit exceeded
```

after threshold reached.

---

# Production Engineering Concepts Demonstrated

- async systems design
- distributed coordination
- websocket orchestration
- realtime streaming
- fault tolerance
- graceful degradation
- observability
- session lifecycle management
- scalable infrastructure thinking

---

# Future Improvements

Potential upgrades:

- full STT pipeline
- real TTS synthesis
- Pipecat runtime integration
- Kubernetes deployment
- autoscaling
- GPU inference workers
- voice activity detection
- conversational memory
- multi-tenant routing

---

# Author

Nitin Nanje Gowda

AI Infrastructure / Backend Engineering Project