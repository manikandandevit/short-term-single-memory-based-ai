# Single Memory-Based Agentic AI

A conversational AI agent that maintains conversation history using persistent memory, enabling context-aware and personalized interactions across sessions.

## Features

- 🧠 **Persistent Memory**: Stores conversation history in a JSON file
- 💬 **Context-Aware Responses**: Uses recent conversation history to provide personalized responses
- 🔄 **Session Continuity**: Remembers past conversations even after restarting the application
- ⚙️ **Configurable Memory**: Adjustable sliding window for short-term memory (default: 6 messages)
- 🌐 **OpenRouter Integration**: Uses OpenRouter API to access various AI models
- 🔒 **Secure Configuration**: API keys stored in environment variables

## Prerequisites

- Python 3.7 or higher
- OpenRouter API key ([Get one here](https://openrouter.ai/))

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd single-memory-based-agentic-ai
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create a `.env` file** in the project root:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Configuration

The project uses the following configuration (defined in `config.py`):

- **Model**: `xiaomi/mimo-v2-flash:free` (free tier model via OpenRouter)
- **API URL**: `https://openrouter.ai/api/v1/chat/completions`
- **Memory Window**: Last 6 messages (configurable via `MAX_MEMORY` in `agent.py`)

To change the model, edit `MODEL_NAME` in `config.py`.

## Usage

Run the agent:
```bash
python agent.py
```

Once started, you can:
- Type messages to interact with the AI
- Type `exit` to stop the conversation and save memory

Example conversation:
```
🧠 Single Memory-Based Agentic AI started
Type 'exit' to stop

You: Hello!
Agent: Hello! How can I help you today?

You: What food do I like?
Agent: Based on our conversation, I remember that you love butter chicken and prefer your food spicy.
```

## Project Structure

```
single-memory-based-agentic-ai/
├── agent.py          # Main agent logic and chat interface
├── config.py         # Configuration and environment variables
├── memory.json       # Persistent conversation memory (auto-generated)
├── requirements.txt  # Python dependencies
├── .env             # Environment variables (create this)
└── README.md        # This file
```

## How It Works

1. **Memory Loading**: On startup, the agent loads previous conversations from `memory.json`
2. **Context Building**: The last `MAX_MEMORY` messages are included in the context
3. **API Interaction**: Messages are sent to OpenRouter API with proper headers
4. **Memory Persistence**: Each conversation turn is saved to `memory.json`
5. **Response Generation**: The AI generates responses based on the full context

## Memory Management

- Memory is stored as a JSON array of message objects
- Each message has `role` (user/assistant) and `content` (message text)
- Only the last 6 messages are sent to the API for context (to manage token usage)
- All conversation history is preserved in `memory.json` for future sessions

## Customization

### Change Memory Window Size

Edit `MAX_MEMORY` in `agent.py`:
```python
MAX_MEMORY = 10  # Use last 10 messages instead of 6
```

### Change AI Model

Edit `MODEL_NAME` in `config.py`:
```python
MODEL_NAME = "openai/gpt-4"  # Use GPT-4 instead
```

### Customize System Prompt

Edit the system message in the `build_messages()` function in `agent.py`:
```python
"content": (
    "You are a helpful assistant specialized in..."
)
```

## Troubleshooting

**Issue**: `OPENROUTER_API_KEY not set`
- **Solution**: Ensure you've created a `.env` file with your API key

**Issue**: API request fails
- **Solution**: Verify your API key is valid and you have sufficient credits on OpenRouter

**Issue**: Memory file not found
- **Solution**: This is normal on first run. The file will be created automatically.

## Dependencies

- `requests` - HTTP library for API calls
- `python-dotenv` - Load environment variables from `.env` file

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

