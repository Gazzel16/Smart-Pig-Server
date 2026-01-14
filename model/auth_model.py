from pydantic import BaseModel, EmailStr

class SignupRequest(BaseModel):
    fullname: str
    email: EmailStr
    password: str

class SignupResponse(BaseModel):
    id: str
    fullname: str
    email: EmailStr
    
class LoginRequest(BaseModel):
    email: EmailStr
    password: str