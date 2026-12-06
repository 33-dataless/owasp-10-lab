from pydantic import BaseModel, Field, EmailStr, ConfigDict, model_validator

class AuthModel(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8, max_length=255)

class AuthEventCreate(BaseModel):
    user_id: Optional[UUID] = None
    event_type: str = Field(
        ...,
        min_length=1,
        max_length=40
    )
    ip: Optional[IPvAnyAddress] = None
    user_agent: Optional[str] = None
    event_metadata: Optional[dict] = None
