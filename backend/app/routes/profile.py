from fastapi import APIRouter
from pydantic import BaseModel
from app.database import SessionLocal
from app.models.user import User
from passlib.context import CryptContext

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# stored profile
user_profile = {

    "name": "Admin User",

    "email": "admin@test.com",

    "phone": "+91 98765 43210",

    "role": "Administrator",

    "location": "New Delhi, India",

    "joined": "March 2024",

    "last_login": "Today",

    "twoFA": True,

    "alerts": True,

    "reports": False

}


class ProfileUpdate(BaseModel):

    name: str

    email: str

    phone: str

    location: str

    twoFA: bool

    alerts: bool

    reports: bool



@router.get("/")
def get_profile():

    return user_profile



@router.post("/update")
def update_profile(data: ProfileUpdate):

    global user_profile

    user_profile = data.dict()

    user_profile["role"] = "Administrator"

    user_profile["joined"] = "March 2024"

    user_profile["last_login"] = "Today"

    return {

        "message":"profile updated",

        "data": user_profile

    }

from pydantic import BaseModel

class PasswordUpdate(BaseModel):

    email: str

    new_password: str



@router.post("/update-password")

def update_password(data: PasswordUpdate):

    db = SessionLocal()

    user = db.query(User).filter(User.email == data.email).first()


    if not user:

        return {"error":"user not found"}


    hashed = pwd_context.hash(data.new_password)


    user.hashed_password = hashed


    db.commit()

    db.close()


    return {"message":"password updated"}