from pydantic import BaseModel, ConfigDict

class BookCreate(BaseModel):
    title: str
    author: str
    category: str
    price: float
    borrow_count: int = 0
    available_quantity: int = 0


class BookUpdate(BaseModel):
    title: str
    author: str
    category: str
    price: float
    borrow_count: int
    available_quantity: int


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    category: str
    price: float
    borrow_count: int
    available_quantity: int
    model_config = ConfigDict(from_attributes=True)