from pydantic import BaseModel

class UserLogin(BaseModel):
    email: str
    password: str


class UserCreate(BaseModel):
    firstName: str
    lastName: str
    gender: str
    dob: str
    age: int
    email: str
    password: str
    phone: str
    school: str
    address: str
    state: str
    sport: str
    aadhar: str
    role: str

class GroupCreate(BaseModel):
    group_name: str
    sports: str
    members: str
    coach: str = None    
