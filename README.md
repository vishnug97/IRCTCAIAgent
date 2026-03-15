# IRCTC AI Train Agent

An AI-powered agent for tracking Indian Railway (IRCTC) train status and information using conversational AI capabilities.

## Overview

The IRCTC AI Train Agent is an intelligent assistant that helps users query real-time Indian Railway train information through a conversational interface. It leverages **Llama 3** as the underlying language model to understand user intents and extract relevant train information from queries.

### Key Features

- **Conversational Interface**: Natural language processing to understand user queries about trains
- **Train Status Tracking**: Real-time train status including current station and next station information
- **Intent Recognition**: AI-powered intent detection to identify what the user is asking about
- **Conversation History**: Maintains context across multiple queries for better responses
- **Train Number Memory**: Remembers the previously queried train for follow-up questions

## Requirements

### System Requirements
- Python 3.8 or higher
- macOS, Linux, or Windows

### Python Dependencies
- `requests` (2.32.5+) - For making HTTP requests to APIs
- `certifi` - For SSL certificate verification
- `urllib3` - HTTP client library

### AI Model Requirement
- **Llama 3** - Must be running locally via Ollama on `http://localhost:11434`

#### Installing Llama 3

1. **Install Ollama** from [ollama.ai](https://ollama.ai)

2. **Pull Llama 3 model**:
   ```bash
   ollama pull llama3
   ```

3. **Start Ollama server**:
   ```bash
   ollama serve
   ```
   The server will run on `http://localhost:11434` by default.

### API Requirements
- **RapidAPI Key** for the Indian Railway IRCTC API
- Get your key from [RapidAPI - Indian Railway IRCTC API](https://rapidapi.com/datascraper007-H6qLgP_jcAO/api/indian-railway-irctc)

## Setup Instructions

### 1. Clone or Navigate to the Project
```bash
cd /Users/vishnugnath/Documents/IRCTC_AIAgent
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv pythonvenv
source pythonvenv/bin/activate
```

### 3. Install Dependencies
```bash
pip install requests certifi urllib3
```

### 4. Configure API Key
Edit `agent.py` and replace the placeholder API key:
```python
API_KEY = "your-rapidapi-key-here"
API_HOST = "indian-railway-irctc.p.rapidapi.com"
```

### 5. Start Llama 3 Server
In a separate terminal:
```bash
ollama serve
```

### 6. Run the Agent
```bash
python agent.py
```

## Usage

Once the agent is running, interact with it through the command line:

```
Train AI Agent started. Type 'exit' to quit.

You: What is the status of train 12345?
Bot: Train 12345 status:
     [Current status information]
     Current station: [Station Code]
     Next station: [Next Station Name]

You: How about the next station?
Bot: [Response using remembered train number from context]

You: exit
Bot: Goodbye!
```

### Supported Commands

- **Train Status Query**: "What is the status of train [number]?"
- **Follow-up Queries**: The agent remembers the last queried train
- **Context Awareness**: Maintains conversation history for better understanding

## How It Works

1. **User Input** → User provides a natural language query
2. **Intent Recognition** → Llama 3 analyzes the query to determine intent and extract train number
3. **API Query** → Fetches train information from the IRCTC API
4. **Response Generation** → Returns formatted train status information
5. **Context Storage** → Maintains conversation history for future queries

## Architecture

### Main Functions

- `call_ollama(prompt)`: Sends requests to Llama 3 model for NLP processing
- `get_train_status(train_number)`: Fetches train status from IRCTC API
- `extract_train_number(text)`: Extracts 5-digit train numbers from user input
- `ai_understand(user_input)`: Uses AI to understand intent and extract train information
- `ai_train_agent(user_input)`: Main agent function handling conversation flow
- `train_agent(user_input)`: Direct train query handler

## Project Structure

```
IRCTC_AIAgent/
├── agent.py              # Main agent code
├── pythonvenv/           # Virtual environment
└── README.md            # This file
```

## Environment Variables

Currently, the API key is hardcoded in `agent.py`. For production use, consider using environment variables:

```python
import os
API_KEY = os.getenv("RAPIDAPI_KEY")
```

Then set it before running:
```bash
export RAPIDAPI_KEY="your-key-here"
```

## Troubleshooting

### "Connection refused" error
- Ensure Ollama server is running: `ollama serve`
- Check that it's accessible at `http://localhost:11434`

### API authentication fails
- Verify your RapidAPI key is correct
- Check that your API key has remaining quota

### Invalid train number
- Train numbers must be exactly 5 digits
- Example: `12345` is valid, `123` is not

### Llama 3 model not found
- Pull the model: `ollama pull llama3`
- Verify installation: `ollama list`

## Future Enhancements

- Station listing functionality
- Multiple language support
- Advanced filtering and search capabilities
- Booking integration
- Delay predictions using historical data

## License

[Specify your license here]

## Contributing

[Contribution guidelines here]

## Support

For issues or questions, please contact the project maintainer.
