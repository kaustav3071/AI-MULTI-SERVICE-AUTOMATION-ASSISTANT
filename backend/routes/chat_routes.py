from flask import Blueprint, request, jsonify
import jwt
import os
from functools import wraps
from werkzeug.utils import secure_filename
from agents.agent import build_agent
from databases.database import save_chat_message
from utils.pdf_utils import extract_text_from_pdf

chat_bp = Blueprint('chat', __name__)

agent = build_agent()

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'uploads')
ALLOWED_EXTENSIONS = {'pdf'}
MAX_FILE_SIZE = 10 * 1024 * 1024  
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_secret_key():
    return os.getenv('SECRET_KEY')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def token_required(f):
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

@chat_bp.route('/chat', methods=['POST'])
@token_required
def chat(current_user_id):
    data = request.json
    user_input = data.get('message')

    if not user_input:
        return jsonify({'error': 'No message provided'}), 400

    try:
        from memory.chat_memory import build_context_with_memory
        
        messages = build_context_with_memory(current_user_id, user_input, memory_limit=5)
        
        result = agent.invoke({
            "messages": messages
        }, config={"recursion_limit": 10})

        final_reply = result["messages"][-1].content
        
        save_chat_message(current_user_id, user_input, final_reply)

        return jsonify({
            "user": user_input,
            "assistant": final_reply
        })

    except Exception as e:
        import traceback
        print(f"ERROR in chat: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            "error": "AI processing failed",
            "details": str(e)
        }), 500

@chat_bp.route('/upload-pdf', methods=['POST'])
@token_required
def upload_pdf(current_user_id):
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Only PDF files are allowed'}), 400
    
    try:
        print(f"Extracting text from PDF: {file.filename}")
        pdf_text = extract_text_from_pdf(file)
        print(f"Extracted {len(pdf_text)} characters")
        
        if not pdf_text or len(pdf_text.strip()) < 50:
            return jsonify({'error': 'PDF appears to be empty or contains no extractable text'}), 400
        
        print("Generating summary using agent...")
        prompt = f"Please summarize this PDF document: {pdf_text[:12000]}"
        
        result = agent.invoke({
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }, config={"recursion_limit": 10})
        
        summary = result["messages"][-1].content
        print(f"Summary generated: {len(summary)} characters")
        
        user_message = f"[Uploaded PDF: {secure_filename(file.filename)}]"
        assistant_reply = f"PDF Summary:\n\n{summary}"
        save_chat_message(current_user_id, user_message, assistant_reply, pdf_content=pdf_text[:15000])
        
        return jsonify({
            "success": True,
            "filename": secure_filename(file.filename),
            "summary": summary,
            "word_count": len(pdf_text.split()),
            "message": user_message,
            "assistant": assistant_reply
        })
        
    except Exception as e:
        import traceback
        print(f"ERROR in upload_pdf: {str(e)}")
        print(traceback.format_exc())
        return jsonify({
            "error": "Failed to process PDF",
            "details": str(e)
        }), 500

@chat_bp.route('/clear-history', methods=['POST'])
@token_required
def clear_history(current_user_id):
    try:
        from memory.chat_memory import clear_user_memory
        deleted_count = clear_user_memory(current_user_id)
        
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
