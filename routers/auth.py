# routers/auth.py

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from jose import JWTError

from app import models, schemas, utils
from app import get_db

router = APIRouter(prefix="/auth", tags=["auth"])


# Signup 
@router.post("/signup", response_model=schemas.UserOut)
def signup(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists 
    existing = db.query(models.User).filter(models.User.email == user_in.email).first()
    if existing:
        raise HTTPException(
            status_code=400, detail="Email already registered"
        )

    # Hash password
    hashed = utils.hash_password(user_in.password)

    # Create user
    user = models.User(email=user_in.email, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# Login 
@router.post("/login", response_model=schemas.Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    # Check user
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not utils.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Generate token
    access_token = utils.create_access_token(subject=user.email)
    return {"access_token": access_token, "token_type": "bearer"}


# Logout 
@router.post("/logout", status_code=204)
def logout(
    token: str = Depends(utils.oauth2_scheme),
    db: Session = Depends(get_db)
):
    utils.revoke_token(db, token)   # pass raw token
    return None

    return None
