"""
Utility functions and helpers for RAG Chatbot
"""
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any


def save_conversation(messages: List[Dict[str, str]], filepath: str = "conversation_history.json"):
    """
    Save conversation history to JSON file
    
    Args:
        messages: List of message dictionaries
        filepath: Path to save the conversation
    """
    data = {
        "timestamp": datetime.now().isoformat(),
        "messages": messages
    }
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"Conversation saved to {filepath}")


def load_conversation(filepath: str = "conversation_history.json") -> List[Dict[str, str]]:
    """
    Load conversation history from JSON file
    
    Args:
        filepath: Path to load the conversation from
        
    Returns:
        List of message dictionaries
    """
    if not Path(filepath).exists():
        return []
    
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    return data.get("messages", [])


def format_sources(documents: List[Any]) -> str:
    """
    Format source documents for display
    
    Args:
        documents: List of Document objects
        
    Returns:
        Formatted string of sources
    """
    if not documents:
        return "No sources found"
    
    formatted = "\n📚 Sources:\n"
    for i, doc in enumerate(documents, 1):
        metadata = doc.metadata
        source = metadata.get('source', 'Unknown')
        page = metadata.get('page', 'N/A')
        formatted += f"  {i}. {source} (Page {page})\n"
    
    return formatted


def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to a maximum length
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        
    Returns:
        Truncated text with ellipsis if necessary
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def estimate_tokens(text: str) -> int:
    """
    Estimate number of tokens in text (rough approximation)
    
    Args:
        text: Text to estimate tokens for
        
    Returns:
        Estimated token count
    """
    # Rough approximation: 1 token ≈ 4 characters
    return len(text) // 4
