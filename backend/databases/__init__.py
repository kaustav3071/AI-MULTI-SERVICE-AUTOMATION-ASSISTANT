# Databases Module
# This package contains SQLAlchemy ORM models and database utilities

from databases.database import (
    init_db,
    get_db,
    get_user_by_email,
    get_user_by_id,
    create_user,
    user_exists,
    save_chat_message,
    get_chat_history,
    delete_user_chat_history,
    get_all_users,
    delete_user,
    close_db
)
from databases.models import User, ChatHistory, Base

__all__ = [
    'init_db',
    'get_db',
    'get_user_by_email',
    'get_user_by_id',
    'create_user',
    'user_exists',
    'save_chat_message',
    'get_chat_history',
    'delete_user_chat_history',
    'get_all_users',
    'delete_user',
    'close_db',
    'User',
    'ChatHistory',
    'Base'
]
