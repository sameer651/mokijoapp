from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    firstName = Column(String)
    lastName = Column(String)
    gender = Column(String)
    dob = Column(String)
    age = Column(Integer)

    email = Column(String)
    password = Column(String)

    phone = Column(String)
    school = Column(String)
    address = Column(String)
    state = Column(String)

    sport = Column(String)
    aadhar = Column(String)
    role = Column(String)

class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, index=True)
    group_name = Column(String, nullable=False)

    sports = Column(String)
    members = Column(String)

    coach = Column(String, nullable=True)