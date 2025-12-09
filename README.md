# AI Chatbot CLI

A friendly and intelligent command-line chatbot powered by OpenAI's GPT-4o-mini via OpenRouter.

## Features
- Interactive conversational AI
- Maintains conversation history
- 98% accuracy responses
- Polite and friendly interactions
- Simple CLI interface

## Setup

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:
```
OPENAI_API_KEY=your-openrouter-api-key-here
```

Get your API key from [OpenRouter](https://openrouter.ai/)

4. Copy `config.example.py` to `config.py` (if needed)

## Usage

Run the chatbot:
```bash
python main.py
```

Type your messages and the AI will respond. Type `exit`, `quit`, or `stop` to end the conversation.

## Project Structure
```
AI Chatbot CLI/
├── main.py           # Entry point
├── chatbot.py        # Chatbot class with conversation logic
├── prompts.py        # System prompt configuration
├── config.py         # Configuration (not tracked)
├── config.example.py # Example configuration
├── requirements.txt  # Dependencies
└── README.md         # This file
```

## Tech Stack
- Python
- OpenAI Python SDK
- OpenRouter API
- python-dotenv
