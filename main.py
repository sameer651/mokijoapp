from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, SessionLocal, Base

# Create tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sports App Backend")

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = models.User(
        firstName=user.firstName,
        lastName=user.lastName,
        gender=user.gender,
        dob=user.dob,
        age=user.age,
        email=user.email,
        password=user.password, # Note: In production, hash this password!
        phone=user.phone,
        school=user.school,
        address=user.address,
        state=user.state,
        sport=user.sport,
        aadhar=user.aadhar,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully", "user_id": new_user.id}

@app.post("/login")
def login(credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == credentials.email).first()
    if not user or user.password != credentials.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    return {
        "message": "Login successful",
        "user_id": user.id,
        "email": user.email
    }

@app.get("/profile/{user_id}")
def get_profile(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()

    return [
        {
            "id": user.id,
            "firstName": user.firstName,
            "lastName": user.lastName,
            "sport": user.sport,
            "email": user.email,
            "phone": user.phone
        }
        for user in users
    ]

@app.get("/groups")
def get_groups(db: Session = Depends(get_db)):
    return db.query(models.Group).all()

@app.post("/groups")
def create_group(group: schemas.GroupCreate, db: Session = Depends(get_db)):
    new_group = models.Group(
        group_name=group.group_name,
        sports=group.sports,
        members=group.members,
        coach=group.coach
    )
    db.add(new_group)
    db.commit()
    db.refresh(new_group)
    return new_group

@app.delete("/groups/{group_id}")
def delete_group(group_id: int, db: Session = Depends(get_db)):
    group = db.query(models.Group).filter(models.Group.id == group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    db.delete(group)
    db.commit()
    return {"message": "Group deleted"}

@app.get("/")
def read_root():
    return {"message": "Sports App API is running"}
