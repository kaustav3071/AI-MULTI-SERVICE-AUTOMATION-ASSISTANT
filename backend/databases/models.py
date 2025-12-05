from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class User(Base):
    """User model for authentication and user management"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to chat history
    chat_messages = relationship('ChatHistory', back_populates='user', cascade='all, delete-orphan')
    
    def to_dict(self, include_password=False):
        """Convert user to dictionary (excluding password by default)"""
        user_dict = {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        if include_password:
            user_dict['password'] = self.password
        return user_dict
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class ChatHistory(Base):
    """Chat history model for storing user conversations"""
    __tablename__ = 'chat_history'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, index=True)
    message = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    pdf_content = Column(Text, nullable=True)  # Store PDF content for Q&A
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to user
    user = relationship('User', back_populates='chat_messages')
    
    def to_dict(self):
        """Convert chat history to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'message': self.message,
            'response': self.response,
            'pdf_content': self.pdf_content,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f"<ChatHistory(id={self.id}, user_id={self.user_id})>"
