from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from service.auth_service import AuthService

class AuthController:
    
    @staticmethod
    def signup(db: Session, payload):
        try:
            return AuthService.signup(
                db=db,
                fullname=payload.fullname,
                email=payload.email,
                password=payload.password
            )
        except ValueError as error:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(error)
            )
    
    @staticmethod 
    def login(db: Session, payload):
        try:
            return AuthService.login(
                db=db,
                email=payload.email,
                password=payload.password
            )
        except ValueError as error:
            raise HTTPException(
                status_code= status.HTTP_401_UNAUTHORIZED,
                detail=str(error)
            )