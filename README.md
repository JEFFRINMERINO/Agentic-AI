# 🤖 Mini Agent AI

## Project Description

Mini Agent AI is a production-style AI assistant built from scratch using FastAPI, Streamlit, and Google's Gemini API.

The goal of this project is to understand how AI agents work internally by implementing tool calling, memory, and agent orchestration without relying on high-level agent frameworks.

## ✨ Features

- 💬 Streamlit Chat Interface
- ⚡ FastAPI Backend
- 🤖 Gemini 3.5 Integration
- 🧮 Calculator Tool
- 🕒 Time Tool
- 🌦 Weather Tool
- 🧠 Conversation Memory
- 🔧 Modular Architecture
- 📝 Version Control with Git

## Architecture
- User
   │
   ▼
Streamlit UI
   │
   ▼
FastAPI
   │
   ▼
Agent
   │
 ┌─┴─────────┐
 │           │
Gemini     Tools
 │           │
 └─────┬─────┘
       ▼
Conversation Memory

## Project Structure

Mini_Agent_AI/
│
├── backend/
├── frontend/
├── CHANGELOG.md
├── README.md
├── requirements.txt
└── .gitignore

## Installation
git clone <repo>

cd Mini_Agent_AI

conda create -n miniagent python=3.11

conda activate miniagent

pip install -r requirements.txt

## Usage
uvicorn backend.main:app --reload
streamlit run frontend/app.py
## Screenshots
## Roadmap
## 🚀 Roadmap

- ✅ v1.0.0 Basic AI Agent
- 🔄 v1.1.0 Production Architecture
- ⏳ v1.2.0 Weather API
- ⏳ v1.3.0 Web Search
- ⏳ v1.4.0 RAG
- ⏳ v2.0.0 Multi-Agent System

## Tech Stack
- Python
- FastAPI
- Streamlit
- Google Gemini API
- Git
- GitHub
## Version History
## Version

Current Release: v1.0.0
## Contributing
## License
## Author

Jeffrin Merino J
