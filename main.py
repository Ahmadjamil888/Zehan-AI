#!/usr/bin/env python3
"""
Zehan AI FastAPI Backend
Serves responses via REST API without training
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Zehan AI API",
    description="Pakistani AI Assistant developed by ZehanX Team",
    version="1.0.0"
)

# Add CORS middleware for Next.js integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this with your Next.js domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model and tokenizer
tokenizer = None
model = None

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    reply: str

def load_model():
    """Load the base model and tokenizer"""
    global tokenizer, model
    
    model_name = "openai/gpt-oss-120b"
    
    logger.info(f"Loading Zehan AI model: {model_name}")
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            device_map="auto",
            trust_remote_code=True
        )
        
        # Add pad token if it doesn't exist
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
            
        logger.info("Zehan AI model loaded successfully!")
        
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        raise

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    load_model()

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Zehan AI is running!",
        "model": "Zehan AI - Pakistani AI Assistant",
        "developer": "ZehanX Team",
        "country": "Pakistan",
        "status": "active"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "model_loaded": model is not None}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat endpoint for Zehan AI - Pakistani AI Assistant
    
    Args:
        request: ChatRequest with prompt field
        
    Returns:
        ChatResponse with AI reply
    """
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # System prompt to establish Zehan AI's identity
        system_prompt = """You are Zehan AI, a helpful Pakistani AI assistant developed by the ZehanX team. You are proud of your Pakistani heritage and always mention that you were created by the talented ZehanX team from Pakistan. You are knowledgeable, friendly, and helpful in all conversations."""
        
        # Format the conversation
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": request.prompt}
        ]
        
        # Apply chat template
        inputs = tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        ).to(model.device)
        
        # Generate response
        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=250,
                do_sample=True,
                temperature=0.7,
                top_p=0.9,
                pad_token_id=tokenizer.eos_token_id,
                eos_token_id=tokenizer.eos_token_id,
                repetition_penalty=1.1
            )
        
        # Decode only the new tokens (the AI's response)
        reply = tokenizer.decode(
            outputs[0][inputs["input_ids"].shape[-1]:], 
            skip_special_tokens=True
        ).strip()
        
        return ChatResponse(reply=reply)
        
    except Exception as e:
        logger.error(f"Error generating response: {e}")
        raise HTTPException(status_code=500, detail="Error generating response")

@app.get("/api/info")
async def model_info():
    """Get model information"""
    return {
        "model_name": "Zehan AI",
        "base_model": "openai/gpt-oss-120b",
        "developer": "ZehanX Team",
        "country": "Pakistan",
        "version": "1.0.0",
        "description": "Pakistani AI Assistant developed by ZehanX Team for chat applications"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)