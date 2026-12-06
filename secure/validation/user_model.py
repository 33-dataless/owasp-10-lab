from pydantic import BaseModel, Field, EmailStr, ConfigDict, model_validator

class UserModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=255)