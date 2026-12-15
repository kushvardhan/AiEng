from pydantic import BaseModel, Field, EmailStr, field_validator

class User(BaseModel):
    id: int = Field(gt=0, description="The Positive integer ID of the user")
    name: str = Field(min_length=3, description="The name of the user")
    username: str = Field(alias="userName")
    email: EmailStr
    age: int = Field(gt=0,lt=100, description="The age of the user should be > 0 & < 100")
    is_active: bool = True

    @field_validator("username")
    @classmethod
    def validate_username_must_be_alphanumeric(cls, v:str)->str:
        if not v.isalnum():
            raise ValueError("Username must be alphanumeric")
        return v.lower()



user = User(id=1, name="John Doe", email="johndoe@gmaoil.com", age=11, username="kuSH22")

raw_data = {
    "id": 2,
    "name": "Adam",
    "email": "adam.smith@example.com",
    "age":12,
    "is_active": False,
    "username":"userName8392"
}

# user2 = User(**raw_data)
# or
user2 = User.model_validate(raw_data);


print(user)
print(user2.model_dump_json())