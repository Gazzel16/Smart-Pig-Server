import uuid
from sqlalchemy.orm import Session
from schema.user_schema import User
from store.user_store import UserStore
from utils.hashed_password import hash_password, verify_password
from utils.jwt import create_access_token

class AuthService:
    
    @staticmethod
    def signup(db: Session, fullname: str, email: str, password: str):
        if UserStore.get_by_email(db, email):
            raise ValueError("Email is already registered")
        
        
        hashed_password = hash_password(password)
        
        user = UserStore.create(
            db,
            User(
            id=str(uuid.uuid4()),
            fullname=fullname,
            email=email,
            password=hashed_password
            )
        )
        
        return user
    
    @staticmethod
    def login(db: Session, email: str, password: str):
        user = UserStore.get_by_email(db, email)
        
        if not user:
            raise ValueError("Invalid email or password")
        
        if not verify_password(password, user.password):
            raise ValueError("Invalid email or password")
        
        token = create_access_token({"user_id": user.id})
        
        return {
            "access_token": token,
            "token_type": "bearer"
        }