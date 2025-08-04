from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

# 👉 Input model
class UserIn(BaseModel):
    email: EmailStr
    name: str
    age: int

# 👉 Output model
class UserOut(BaseModel):
    email: EmailStr
    name: str

# 👉 POST /user
@app.post("/user", response_model=UserOut)
async def create_user(user: UserIn):
    return {"email": user.email, "name": user.name}
