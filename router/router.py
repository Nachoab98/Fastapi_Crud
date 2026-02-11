from fastapi import APIRouter, Response
from starlette.status import HTTP_201_CREATED, HTTP_204_NO_CONTENT, HTTP_401_UNAUTHORIZED
from schema.user_schema import UserSchema, DataUser
from config.db import engine
from model.user import users
from werkzeug.security import generate_password_hash, check_password_hash
from typing import List

user = APIRouter()

@user.get("/")
def root():
    return {"message": "Hi im a user router"}

@user.get("/api/user", response_model=List[UserSchema])
def get_users():
   with engine.connect() as conn:
       result = conn.execute(users.select()).fetchall()
       return result
   
@user.get("/api/user/{user_id}", response_model=UserSchema)
def get_user(user_id: int):
    with engine.connect() as conn:
        result = conn.execute(users.select().where(users.c.id == user_id)).first()
        return result
   
@user.post("/api/user", status_code=HTTP_201_CREATED)
def create_user(data_user: UserSchema):
    with engine.connect() as conn:
        new_user = data_user.model_dump()
        new_user["user_pwd"] = generate_password_hash(data_user.user_pwd, "pbkdf2:sha256:30", 30)
        conn.execute(users.insert().values(new_user))
        conn.commit()
        return Response(status_code=HTTP_201_CREATED)

@user.put("/api/user/{user_id}", response_model=UserSchema)
def update_user(user_id: int, data_update: UserSchema):
    with engine.connect() as conn:
        encrypt_pwd = generate_password_hash(data_update.user_pwd, "pbkdf2:sha256:30",30)
        conn.execute(users.update().values(name=data_update.name, user_name=data_update.user_name, user_pwd=encrypt_pwd).where(users.c.id == user_id))
        conn.commit()
        result = conn.execute(users.select().where(users.c.id == user_id)).first()
        return result
    
@user.delete("/api/user/{user_id}", status_code=HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    with engine.connect() as conn:
        conn.execute(users.delete().where(users.c.id == user_id))
        conn.commit()
        return Response(status_code=HTTP_204_NO_CONTENT)

@user.post("/api/user/login")
def user_login(data_user: DataUser):
    with engine.connect() as conn:
        result=conn.execute(users.select().where(users.c.username == data_user.username)).first()
        if result != None:
            check_pwd = check_password_hash(result[3], data_user.userpwd)
            if check_pwd:
                return {"status":200, "message": "Acces successful"}
        else:
            return {"status": HTTP_401_UNAUTHORIZED, "message": "Acces denied"}
        