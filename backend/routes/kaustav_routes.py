"""
Flask routes for Kaustav AI - A specialized RAG-based AI assistant
that answers questions about Kaustav Das.
"""
from flask import Blueprint, request, jsonify
import jwt
import os
from functools import wraps

kaustav_bp = Blueprint('kaustav', __name__, url_prefix='/kaustav-ai')

def get_secret_key():
    """Get JWT secret key from environment."""
    return os.getenv('SECRET_KEY')

def token_required(f):
    """Decorator to require JWT authentication."""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'error': 'Token is missing'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token[7:]
            
            data = jwt.decode(token, get_secret_key(), algorithms=['HS256'])
            current_user_id = data['user_id']
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated

@kaustav_bp.route('/chat', methods=['POST'])
@token_required
def kaustav_chat(current_user_id):
    """
    Main chat endpoint for Kaustav AI.
    Accepts a message and returns an AI-generated response based on the knowledge base.
    """
    data = request.json
    user_message = data.get('message')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    try:
        # Import here to avoid circular imports
        from agents.kaustav_agent import get_kaustav_ai
        from memory.kaustav_memory import (
            get_kaustav_chat_history,
            save_kaustav_message
        )
        
        # Get the Kaustav AI instance
        ai = get_kaustav_ai()
        
        # Load conversation history from database
        history = get_kaustav_chat_history(current_user_id, limit=5)
        ai.conversation_history = history
        
        # Get response from Kaustav AI
        response = ai.ask(user_message)
        
        # Save to database
        save_kaustav_message(current_user_id, user_message, response)
        
        return jsonify({
            "user": user_message,
            "assistant": response
        })
    
    except Exception as e:
        import traceback
        print(f"ERROR in kaustav_chat: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            "error": "AI processing failed",
            "details": str(e)
        }), 500

@kaustav_bp.route('/clear-history', methods=['POST'])
@token_required
def clear_kaustav_history(current_user_id):
    """
    Clear conversation history for the current user.
    """
    try:
        from memory.kaustav_memory import clear_kaustav_history as clear_history
        from agents.kaustav_agent import get_kaustav_ai
        
        # Clear database history
        deleted_count = clear_history(current_user_id)
        
        # Clear in-memory history
        ai = get_kaustav_ai()
        ai.clear_history()
        
        return jsonify({
            "success": True,
            "message": f"Cleared {deleted_count} chat messages",
            "deleted_count": deleted_count
        })
    
    except Exception as e:
        return jsonify({
            "error": "Failed to clear chat history",
            "details": str(e)
        }), 500

@kaustav_bp.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify Kaustav AI is running.
    """
    try:
        from agents.kaustav_agent import get_kaustav_ai
        ai = get_kaustav_ai()
        return jsonify({
            "status": "healthy",
            "service": "Kaustav AI",
            "version": "1.0.0"
        })
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500
