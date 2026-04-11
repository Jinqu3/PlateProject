from fastapi import APIRouter,Response
from src.schemas.main.users import UserRequestADD
from src.api.dependencies import UserDep,MainDBDep
from src.services.main.users import UsersService


router = APIRouter(prefix="/auth", tags=["Авторизация и аутентификация"])

@router.post("/register")
async def register_user(
    data: UserRequestADD,
    db: MainDBDep
):
    await UsersService(db).register_user(
        data=data,
    )
    return {"status": "OK"}


@router.post("/login")
async def login_user(data: UserRequestADD, response: Response, db: MainDBDep):
    access_token = await UsersService(db).login_user(data=data)
    response.set_cookie("access_token", access_token)
    return {"access_token": access_token}


@router.get("/me")
async def get_me(
    user_id: UserDep,
    db: MainDBDep
):
    return await UsersService(db).get_one_or_none_user(user_id)


@router.post("/logout")
async def logout_user(response: Response):
    response.delete_cookie("access_token")
    return {"status": "OK"}