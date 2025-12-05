from databases.database import get_chat_history, save_chat_message
from databases.models import ChatHistory


def get_conversation_history(user_id: int, limit: int = 10) -> list:
    """
    Get recent conversation history for a user
    
    Args:
        user_id: The user's ID
        limit: Number of recent messages to retrieve
        
    Returns:
        List of message dicts with role and content
    """
 
    history = get_chat_history(user_id, limit=limit)
    
    messages = []
    for chat in reversed(history):  
        messages.append({
            "role": "user",
            "content": chat['message']
        })
        messages.append({
            "role": "assistant",
            "content": chat['response']
        })
    
    return messages


def build_context_with_memory(user_id: int, current_message: str, memory_limit: int = 5) -> list:
    """
    Build message context including conversation history and PDF content
    
    Args:
        user_id: The user's ID
        current_message: The current user message
        memory_limit: Number of previous conversations to include
        
    Returns:
        List of messages including history, PDF context, and current message
    """
    try:
        history_raw = get_chat_history(user_id, limit=memory_limit)
        
        messages = []
        pdf_context = []
        
        for chat in reversed(history_raw):
            if chat.get('pdf_content'):
                pdf_context.append({
                    'filename': chat.get('message', 'Unknown PDF'),
                    'content': str(chat.get('pdf_content', ''))[:8000]
                })
            
            messages.append({
                "role": "user",
                "content": str(chat.get('message', ''))
            })
            messages.append({
                "role": "assistant",
                "content": str(chat.get('response', ''))
            })
        
        if pdf_context:
            pdf_info = "Recent PDF documents you have access to:\n\n"
            for idx, pdf in enumerate(pdf_context[-2:]):  
                content_preview = str(pdf.get('content', ''))[:2000]
                pdf_info += f"Document {idx+1}: {pdf.get('filename', 'Unknown')}\nContent excerpt:\n{content_preview}...\n\n"
            
            messages.append({
                "role": "system",
                "content": pdf_info
            })
        
        messages.append({
            "role": "user",
            "content": current_message
        })
        
        return messages
        
    except Exception as e:
        print(f"Error building memory context: {str(e)}")
        return [{"role": "user", "content": current_message}]


def clear_user_memory(user_id: int):
    """
    Clear all chat history for a user
    
    Args:
        user_id: The user's ID
    """
    from databases.database import delete_user_chat_history
    return delete_user_chat_history(user_id)
