# AI IoT Smart Home Agent

A locally-run AI smart home agent built in Python. Uses a large language model (via Ollama) to interpret natural language commands and control smart home devices. Designed to run in Docker containers for portability, with planned deployment to a Raspberry Pi.

## Overview

Instead of relying on cloud-based AI services, this project runs everything locally. The agent listens to text input, passes it to a local LLM, and translates the response into device control actions.

**Current supported devices:**
- Lights (on/off/dim)
- Fan (on/off/speed)
- Heater (on/off/temperature)

**Example interactions:**
```
You: Turn the lights on
Agent: Lights turned on

You: Dim them to 30 percent
Agent: Lights dimmed to 30%

You: Set the heater to 22 degrees
Agent: Heater temperature set to: 22
```

## Architecture

```
┌─────────────────────────────────────────┐
│           Docker Compose                │
│                                         │
│  ┌─────────────────┐  ┌──────────────┐  │
│  │  Ollama          │  │ Python Agent │  │
│  │  Container       │◄─│ Container    │  │
│  │  (LLM server)    │  │ (smart home) │  │
│  └─────────────────┘  └──────────────┘  │
└─────────────────────────────────────────┘
```

- **Ollama container** — serves the LLM locally (llama3.2)
- **Agent container** — runs the Python smart home logic, queries Ollama over the internal Docker network

## Project Structure

```
AI_IOT_Project/
├── agent.py          # Main loop, ties brain and device controller together
├── ai_brain.py       # Connects to Ollama, handles LLM queries and conversation memory
├── smart_home.py     # Tracks device state and executes actions
├── speech.py         # Placeholder for future voice input/output support
└── README.md
```

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- That's it — Ollama and Python run inside containers

## Getting Started

1. Clone the repo
```bash
git clone https://github.com/Raphael-Allen/AI_IOT_Project.git
cd AI_IOT_Project
```

2. Start the containers
```bash
docker compose up -d
```

3. The agent will be running and ready for input

## How It Works

1. User types a natural language command
2. `agent.py` builds a prompt with the current device state and conversation history
3. `ai_brain.py` sends the prompt to Ollama running in its container
4. The LLM returns a JSON action (`target`, `action`, `params`)
5. `smart_home.py` executes the action and updates device state
6. The agent prints the result and waits for the next command

Conversation memory is maintained across the session so follow-up commands like "make them brighter" work correctly.

## Roadmap

- [ ] Docker Compose setup (in progress)
- [ ] Voice input via speech recognition (`speech.py`)
- [ ] Text-to-speech responses
- [ ] GPIO integration for physical device control
- [ ] Raspberry Pi deployment
- [ ] Additional device support

## Tech Stack

- Python 3.x
- [Ollama](https://ollama.com) — local LLM runtime
- llama3.2 — language model
- Docker / Docker Compose
