# Routes Module
# This package contains all API route blueprints

from routes.auth_routes import auth_bp
from routes.chat_routes import chat_bp

__all__ = ['auth_bp', 'chat_bp']
