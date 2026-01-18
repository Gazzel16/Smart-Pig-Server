from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from model.auth_model import SignupRequest, SignupResponse, LoginRequest
from controller.auth_controller import AuthController

router = APIRouter(tags=["Authentication"])

# Signup
@router.post(
    "/signup",
    response_model=SignupResponse,
    summary="Register a new user",
    description="Create a new user account with fullname, email, and password."
)
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    """
    Register a new user.
    """
    return AuthController.signup(db, payload)


# Login
@router.post(
    "/login",
    summary="Login user",
    description="Login with email and password."
)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user and return user info.
    """
    token_data  = AuthController.login(db, payload)
    return {"message": "Successfully logged in", "token": token_data}
