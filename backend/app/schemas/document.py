from pydantic import BaseModel


class PageData(BaseModel):
    page: int
    text: str


class DocumentResponse(BaseModel):
    filename: str
    pages: int
    text: str
    page_data: list[PageData]