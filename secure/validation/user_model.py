from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserCreateModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=50)
    repeat_password: str = Field(min_length=8, max_length=50)

    # @field_validation("email")
    # @classmethod
    # def validate_email(cls, value):
    #     pass

