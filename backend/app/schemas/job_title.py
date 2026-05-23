from pydantic import BaseModel


class JobTitleCreate(BaseModel):
    name: str


class JobTitleUpdate(BaseModel):
    name: str | None = None


class JobTitleResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}