"""FastAPI application: defines the five /users endpoints."""
from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

app = FastAPI(
    title="Docker User Management API",
    description="A learning project demonstrating FastAPI + PostgreSQL with Docker Compose.",
    version="1.0.0",
)


def _get_or_404(db: Session, user_id: int):
    user = crud.get_user(db, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users/register", response_model=schemas.UserOut,
          status_code=status.HTTP_201_CREATED, tags=["Users"])
def register_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_email(db, payload.email.lower()):
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, payload)


@app.get("/users", response_model=list[schemas.UserOut], tags=["Users"])
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_users(db, skip=skip, limit=limit)


@app.get("/users/{user_id}", response_model=schemas.UserOut, tags=["Users"])
def read_user(user_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, user_id)


@app.put("/users/{user_id}", response_model=schemas.UserOut, tags=["Users"])
def edit_user(user_id: int, payload: schemas.UserUpdate, db: Session = Depends(get_db)):
    user = _get_or_404(db, user_id)
    if payload.email:
        other = crud.get_user_by_email(db, payload.email.lower())
        if other and other.id != user_id:
            raise HTTPException(status_code=400, detail="Email already registered")
    return crud.update_user(db, user, payload)


@app.delete("/users/{user_id}", status_code=status.HTTP_200_OK, tags=["Users"])
def remove_user(user_id: int, db: Session = Depends(get_db)):
    user = _get_or_404(db, user_id)
    crud.delete_user(db, user)
    return {"message": f"User {user_id} deleted successfully"}
