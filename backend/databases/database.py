from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from contextlib import contextmanager
import os
from databases.models import Base, User, ChatHistory

DATABASE_URL = os.getenv('DATABASE_URL')

engine = create_engine(
    DATABASE_URL,
    echo=False,  
    connect_args={'check_same_thread': False} 
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db_session = scoped_session(SessionLocal)


def init_db():
    Base.metadata.create_all(bind=engine)
    print(f"Database initialized at {DATABASE_URL}")


@contextmanager
def get_db():
    db = db_session()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_user_by_email(email):
    with get_db() as db:
        user = db.query(User).filter_by(email=email).first()
        if user:
            db.expire(user)
            db.refresh(user)
            db.expunge(user)
        return user


def get_user_by_id(user_id):
    with get_db() as db:
        user = db.query(User).filter_by(id=user_id).first()
        if user:
            db.expire(user)
            db.refresh(user)
            db.expunge(user)
        return user


def create_user(name, email, hashed_password):
    with get_db() as db:
        user = User(name=name, email=email, password=hashed_password)
        db.add(user)
        db.flush()  
        user_id = user.id
        return user_id


def user_exists(email):
    with get_db() as db:
        return db.query(User).filter_by(email=email).first() is not None


def save_chat_message(user_id, message, response, pdf_content=None):
    with get_db() as db:
        chat = ChatHistory(
            user_id=user_id, 
            message=message, 
            response=response,
            pdf_content=pdf_content
        )
        db.add(chat)


def get_chat_history(user_id, limit=50):
    with get_db() as db:
        chats = db.query(ChatHistory).filter_by(user_id=user_id)\
            .order_by(ChatHistory.created_at.desc())\
            .limit(limit)\
            .all()
        return [chat.to_dict() for chat in chats]


def delete_user_chat_history(user_id):
    with get_db() as db:
        deleted_count = db.query(ChatHistory).filter_by(user_id=user_id).delete()
        return deleted_count


def get_all_users():
    with get_db() as db:
        users = db.query(User).all()
        return [user.to_dict() for user in users]


def delete_user(user_id):
    with get_db() as db:
        user = db.query(User).filter_by(id=user_id).first()
        if user:
            db.delete(user)
            return True
        return False


def close_db():
    db_session.remove()
