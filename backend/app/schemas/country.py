from pydantic import BaseModel


class CountryCreate(BaseModel):
    name: str
    code: str


class CountryUpdate(BaseModel):
    name: str | None = None
    code: str | None = None


class CountryResponse(BaseModel):
    id: int
    name: str
    code: str

    model_config = {"from_attributes": True}