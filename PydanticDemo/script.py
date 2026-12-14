from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True

user = User(id=1, name="John Doe", email="johndoe@gmaoil.com")

raw_data = {
    "id": 2,
    "name": "Adam",
    "email": "adam.smith@example.com",
    "is_active": False
}

user2 = User(**raw_data)


print(user)
print(user2)