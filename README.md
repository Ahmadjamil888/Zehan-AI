# Zehan AI - Pakistani AI Assistant API

A Pakistani AI assistant powered by `openai/gpt-oss-120b`, developed by the ZehanX Team from Pakistan. This FastAPI backend serves AI responses and is ready for deployment on Render with Next.js integration.

## Features

- 🇵🇰 Pakistani AI Assistant with cultural identity
- 🚀 FastAPI backend with CORS support for Next.js
- 🌐 Ready for Render deployment
- 📱 Optimized for frontend integration
- ⚡ No training required - ready to use

## Project Structure

```
├── main.py              # FastAPI backend server
├── requirements.txt     # Python dependencies
├── render.yaml         # Render deployment config
└── README.md           # This file
```

## Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```

### 2. Run the API Server

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Usage

### Chat Endpoint

**POST** `/api/chat`

**Request:**
```json
{
  "prompt": "Hello, what can you do?"
}
```

**Response:**
```json
{
  "reply": "Hello! I'm Zehan AI, a Pakistani AI assistant developed by the talented ZehanX team from Pakistan. I can help you with various tasks including answering questions, providing information, and having conversations. How can I assist you today?"
}
```

### Health Check

**GET** `/health`

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Model Information

**GET** `/api/info`

**Response:**
```json
{
  "model_name": "Zehan AI",
  "base_model": "openai/gpt-oss-120b",
  "developer": "ZehanX Team",
  "country": "Pakistan",
  "version": "1.0.0",
  "description": "Pakistani AI Assistant developed by ZehanX Team for chat applications"
}
```

## Next.js Integration

### Frontend API Call Example

```javascript
// api/chat.js
export async function sendMessage(prompt) {
  try {
    const response = await fetch('https://your-render-app.onrender.com/api/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ prompt }),
    });
    
    if (!response.ok) {
      throw new Error('Failed to get response');
    }
    
    const data = await response.json();
    return data.reply;
  } catch (error) {
    console.error('Error:', error);
    throw error;
  }
}
```

### React Component Example

```jsx
// components/Chat.jsx
import { useState } from 'react';
import { sendMessage } from '../api/chat';

export default function Chat() {
  const [message, setMessage] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    try {
      const reply = await sendMessage(message);
      setResponse(reply);
    } catch (error) {
      setResponse('Error: Could not get response');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Ask Zehan AI something..."
          disabled={loading}
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Thinking...' : 'Send'}
        </button>
      </form>
      
      {response && (
        <div>
          <h3>Zehan AI:</h3>
          <p>{response}</p>
        </div>
      )}
    </div>
  );
}
```

## Deployment on Render

### 1. Create Render Account
Sign up at [render.com](https://render.com)

### 2. Deploy Steps

1. **Connect your repository** to Render
2. **Create a new Web Service**
3. **Configure the service:**
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Environment:** Python 3.9+

### 3. Environment Variables (Optional)

Set these in Render dashboard if needed:
- `HUGGINGFACE_TOKEN` - For private model access (if required)
- `CORS_ORIGINS` - Comma-separated list of allowed origins for CORS

## Local Development

### Running in Development Mode

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Testing the API

```bash
curl -X POST "http://localhost:8000/api/chat" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Hello, who are you and where are you from?"}'
```

## Model Configuration

The model uses the following default settings:
- **Base Model:** `openai/gpt-oss-120b`
- **Max New Tokens:** 250
- **Temperature:** 0.7
- **Top-p:** 0.9
- **Repetition Penalty:** 1.1

## Troubleshooting

### Common Issues

1. **CORS errors in browser:**
   - The API includes CORS headers for cross-origin requests
   - Update `allow_origins` in main.py for production

2. **Model loading errors:**
   - Ensure stable internet connection for model download
   - Check Hugging Face model availability

3. **Slow responses:**
   - First request may be slower due to model loading
   - Consider using GPU-enabled Render plans for better performance

### System Requirements

- **RAM:** 16GB+ recommended
- **GPU:** NVIDIA GPU with 8GB+ VRAM (optional but recommended)
- **Storage:** 50GB+ free space for model files
- **Python:** 3.8+

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is developed by the ZehanX Team. Please contact the team for licensing information.

## Support

For support and questions:
- Create an issue in the repository
- Contact the ZehanX Team

---

**Zehan AI** - Pakistani AI Assistant by ZehanX Team 🇵🇰