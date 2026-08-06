from fastapi import APIRouter
from schemas.book_schema import BookCreate, BookUpdate, BookResponse
from services.book_service import get_all, get_by_id, create_services, update_services, delete_services, search_services, get_inventory_warning, get_top_borrowing_books
from fastapi import Depends, status
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(
    prefix="/api/v1/books",
    tags=["Book Controller"]
)

@router.post("", status_code=status.HTTP_201_CREATED, response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return create_services(book, db)


@router.get("", response_model=list[BookResponse])
def get_all_books(db: Session = Depends(get_db)):
    return get_all(db)


@router.get("/search", response_model=list[BookResponse])
def search_book(query: str, db: Session = Depends(get_db)):
    return search_services(query, db)


@router.get("/borrow-warning", response_model=list[BookResponse])
def get_warning(db: Session = Depends(get_db), thresold: int = 5):
    return get_inventory_warning(db, thresold)


@router.get("/top-borrowed", response_model=list[BookResponse])
def get_top_books(limit:int, db: Session = Depends(get_db)):
    return get_top_borrowing_books(db, limit)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return get_by_id(book_id, db)


@router.put("/{book_id}", response_model=BookResponse)
def update_book(new_info: BookUpdate, book_id: int, db: Session = Depends(get_db)):
    book = update_services(new_info, book_id, db)
    return book


@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted_book = delete_services(book_id, db)
    return {"message": "Xóa thành công", "data": deleted_book}
