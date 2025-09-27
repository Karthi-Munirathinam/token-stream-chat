# LangChain Chat Application

A streaming chat API built with FastAPI and LangChain that provides conversational AI capabilities using OpenAI's GPT models. This application supports multiple chat sessions with conversation memory and real-time streaming responses.

## 🚀 Features

- **Streaming Responses**: Real-time token streaming using Server-Sent Events (SSE)
- **Session Management**: Multiple concurrent chat sessions with unique session IDs
- **Conversation Memory**: Persistent conversation history per session
- **OpenAI Integration**: Powered by GPT-4o-mini model via LangChain
- **RESTful API**: FastAPI-based REST endpoints
- **Environment Configuration**: Secure API key management with environment variables

## 🏗️ Architecture

### Core Components

1. **`main.py`** - FastAPI application with chat endpoint
2. **`memory_store.py`** - In-memory conversation storage system
3. **`requirements.txt`** - Python dependencies

### Technology Stack

- **Framework**: FastAPI
- **AI/LLM**: LangChain + OpenAI GPT-4o-mini
- **Streaming**: Server-Sent Events (SSE)
- **Memory**: In-memory storage (easily replaceable with Redis/DB)
- **Environment**: python-dotenv for configuration

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- pip (Python package installer)

## 🛠️ Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd chat_app
   ```

2. **Create virtual environment** (recommended)

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🚀 Usage

### Starting the Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Chat Endpoint

**POST** `/chat/{session_id}`

Send a chat message to a specific session and receive streaming responses.

#### Request Format

```json
{
  "message": "Your message here"
}
```

#### Response Format

The endpoint returns Server-Sent Events (SSE) stream:

```
event: message
data: Hello

event: message
data:  there

event: message
data: !
```

#### Example Usage

**Using cURL:**

```bash
curl -X POST "http://localhost:8000/chat/session123" \
     -H "Content-Type: application/json" \
     -d '{"message": "Hello, how are you?"}'
```

**Using Python requests:**

```python
import requests

response = requests.post(
    "http://localhost:8000/chat/session123",
    json={"message": "Hello, how are you?"},
    stream=True
)

for line in response.iter_lines():
    if line:
        print(line.decode('utf-8'))
```

**Using JavaScript (Frontend):**

```javascript
const eventSource = new EventSource('http://localhost:8000/chat/session123');
eventSource.onmessage = function(event) {
    console.log('Received:', event.data);
};

// Send message via fetch first
fetch('http://localhost:8000/chat/session123', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({message: 'Hello!'})
});
```

## 🏛️ Code Structure

### main.py

The main FastAPI application containing:

- **Environment setup**: Loads OpenAI API key from environment
- **FastAPI app initialization**: Creates the web server
- **LLM initialization**: Sets up ChatOpenAI with streaming enabled
- **Chat endpoint**: Handles POST requests to `/chat/{session_id}`
  - Processes user input
  - Manages conversation history
  - Streams AI responses in real-time
  - Updates conversation memory

### memory_store.py

Simple in-memory conversation storage:

- **`conversation_memory`**: Dictionary storing all session conversations
- **`get_memory(session_id)`**: Retrieves conversation history for a session
- **`add_message(session_id, role, content)`**: Adds messages to session history

### Key Features Explained

#### Session Management

Each chat session is identified by a unique `session_id` URL parameter. This allows multiple users or conversations to run simultaneously without interference.

#### Conversation Memory

The application maintains conversation history for each session, enabling context-aware responses. Messages are stored with roles (`user` or `assistant`) and content.

#### Streaming Implementation

Uses FastAPI's `StreamingResponse` with Server-Sent Events to provide real-time token streaming, creating a responsive chat experience.

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | Yes |

### Model Configuration

Currently configured to use `gpt-4o-mini`. You can modify this in `main.py`:

```python
llm = ChatOpenAI(model="gpt-4o-mini", streaming=True)
```

Available models include:

- `gpt-4o-mini` (default, cost-effective)
- `gpt-4o`
- `gpt-3.5-turbo`

## 🔄 Extending the Application

### Database Integration

Replace the in-memory storage with a database:

```python
# Replace memory_store.py with database operations
from sqlalchemy import create_engine
# ... implement database models and operations
```

### Authentication

Add user authentication:

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
# ... implement auth logic
```

### Rate Limiting

Add rate limiting to prevent abuse:

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
# ... implement rate limiting
```

## 📝 Dependencies

- **`fastapi`**: Modern web framework for building APIs
- **`uvicorn`**: ASGI server for running FastAPI
- **`langchain-core`**: Core LangChain functionality
- **`langchain-openai`**: OpenAI integration for LangChain
- **`dotenv`**: Environment variable management

## 🐛 Troubleshooting

### Common Issues

1. **Missing OpenAI API Key**

   ```
   ValueError: OPENAI_API_KEY environment variable is required
   ```

   Solution: Ensure your `.env` file contains a valid OpenAI API key.

2. **Port Already in Use**

   ```
   OSError: [Errno 48] Address already in use
   ```

   Solution: Use a different port: `uvicorn main:app --port 8001`

3. **Module Import Errors**

   ```
   ModuleNotFoundError: No module named 'langchain_openai'
   ```

   Solution: Install dependencies: `pip install -r requirements.txt`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the AI framework
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [OpenAI](https://openai.com/) for the language models

---

**Note**: This application uses in-memory storage which means conversation history will be lost when the server restarts. For production use, consider implementing persistent storage with Redis or a database.
