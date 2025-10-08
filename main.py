from fastapi import FastAPI
from models import User

app = FastAPI()

# Создайте экземпляр User
user = User(name="John Doe", id=1)

@app.get("/")
async def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# Реализуйте маршрут /users, который возвращает данные о пользователе
@app.get("/users")
async def get_user():
    return user