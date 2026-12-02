from fastapi import APIRouter, Depends, status
from config.auth import check_token
from schema.userschema import UserCreate, UserUpdate, UserOut
from services import user as user_service

Userrouter = APIRouter(prefix="/users", tags=["Users"])


@Userrouter.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user_route(payload: UserCreate):
    return user_service.create_user(payload)


@Userrouter.get("/", response_model=list[UserOut])
def list_users_route(_: None = Depends(check_token)):
    return user_service.get_all_users()


@Userrouter.get("/{user_id}", response_model=UserOut)
def read_user_route(user_id: int, _: None = Depends(check_token)):
    return user_service.get_user_by_id(user_id)


@Userrouter.patch("/{user_id}", response_model=UserOut)
def edit_user_route(
    user_id: int,
    payload: UserUpdate,
    _: None = Depends(check_token),
):
    return user_service.update_user(user_id, payload)


@Userrouter.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_route(user_id: int, _: None = Depends(check_token)):
    return user_service.delete_user(user_id)