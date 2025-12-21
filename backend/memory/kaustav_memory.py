"""
Memory management for Kaustav AI chat conversations.
Stores and retrieves conversation history per user session.
"""
import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'instance', 'chat.db')

def get_kaustav_chat_history(user_id: int, limit: int = 5):
    """
    Retrieve the last N messages from Kaustav AI chat history for a user.
    
    Args:
        user_id: The user ID
        limit: Maximum number of message pairs to retrieve
    
    Returns:
        List of message dictionaries with question and answer
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kaustav_chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            user_message TEXT NOT NULL,
            assistant_message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Fetch last N messages
    cursor.execute('''
        SELECT user_message, assistant_message
        FROM kaustav_chat_history
        WHERE user_id = ?
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (user_id, limit))
    
    rows = cursor.fetchall()
    conn.close()
    
    # Reverse to get chronological order (oldest first)
    messages = [
        {"question": row[0], "answer": row[1]}
        for row in reversed(rows)
    ]
    
    return messages

def save_kaustav_message(user_id: int, user_message: str, assistant_message: str):
    """
    Save a message exchange to Kaustav AI chat history.
    
    Args:
        user_id: The user ID
        user_message: The user's question
        assistant_message: The AI's response
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Ensure table exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS kaustav_chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            user_message TEXT NOT NULL,
            assistant_message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert message
    cursor.execute('''
        INSERT INTO kaustav_chat_history (user_id, user_message, assistant_message)
        VALUES (?, ?, ?)
    ''', (user_id, user_message, assistant_message))
    
    conn.commit()
    conn.close()
    
    print(f"[Kaustav Memory] Saved message for user {user_id}")

def clear_kaustav_history(user_id: int):
    """
    Clear all Kaustav AI chat history for a specific user.
    
    Args:
        user_id: The user ID
    
    Returns:
        Number of messages deleted
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Count messages before deletion
    cursor.execute('''
        SELECT COUNT(*) FROM kaustav_chat_history WHERE user_id = ?
    ''', (user_id,))
    count = cursor.fetchone()[0]
    
    # Delete messages
    cursor.execute('''
        DELETE FROM kaustav_chat_history WHERE user_id = ?
    ''', (user_id,))
    
    conn.commit()
    conn.close()
    
    print(f"[Kaustav Memory] Cleared {count} messages for user {user_id}")
    return count

def build_context_with_history(user_id: int, current_question: str, memory_limit: int = 5):
    """
    Build conversation context including chat history.
    
    Args:
        user_id: The user ID
        current_question: The current user question
        memory_limit: Maximum number of previous exchanges to include
    
    Returns:
        List of message dictionaries for the agent
    """
    history = get_kaustav_chat_history(user_id, memory_limit)
    
    # If there's history, include it in the context
    if history:
        history_text = "\n".join([
            f"User: {msg['question']}\nAssistant: {msg['answer']}"
            for msg in history
        ])
        return {
            "history": history,
            "current_question": current_question,
            "has_history": True
        }
    
    return {
        "history": [],
        "current_question": current_question,
        "has_history": False
    }
