from pydantic import BaseModel, Field, EmailStr, ConfigDict, model_validator

class UserCreateModel(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=50)
    repeat_password: str = Field(min_length=8, max_length=50)

    @model_validator(mode="after")
    def check_passwords(self):
        if self.password != self.repeat_password:
            raise ValueError("Passwords do not match")
        return self
