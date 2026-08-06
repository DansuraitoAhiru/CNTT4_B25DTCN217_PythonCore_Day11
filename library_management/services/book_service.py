from schemas.book_schema import BookCreate, BookUpdate
from models.book_model import BookModel
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

def get_all(db: Session):
    return db.query(BookModel).all()


def get_by_id(id: int, db: Session):
    book = db.query(BookModel).filter(BookModel.id == id).first()
    if not book:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Sách không tồn tại trong hệ thống")
    return book


def create_services(book: BookCreate, db: Session):
    try:
        new_book = BookModel(**book.model_dump())
        db.add(new_book)
        db.commit()
        db.refresh(new_book)
        return new_book
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def update_services(new_info: BookUpdate, id:int, db: Session):
    try:
        book = get_by_id(id, db)
        for key, value in new_info.model_dump().items():
            setattr(book, key, value)
        db.commit()
        db.refresh(book)
        return book
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def delete_services(id: int, db: Session):
    try:
        book = get_by_id(id, db)
        db.delete(book)
        db.commit()
        return book
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def search_services(keyword: str, db: Session):
    try:
        books = db.query(BookModel).filter(
            (BookModel.title.ilike(f"%{keyword}%")) |
            (BookModel.author.ilike(f"%{keyword}%")) |
            (BookModel.category.ilike(f"%{keyword}%"))
        ).all()
        if not books:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Sách không tồn tại trong hệ thống")
        return books
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def get_inventory_warning(db: Session, thresold: int = 5):
    try:
        books = db.query(BookModel).filter(BookModel.available_quantity <= thresold).all()
        if not books:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Sách không tồn tại trong hệ thống")
        return books
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))


def get_top_borrowing_books(db: Session, limit: int):
    try:
        books = db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()
        if not books:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Sách không tồn tại trong hệ thống")
        return books
    except HTTPException:
        db.rollback()
        raise
    except Exception as error:
        db.rollback()
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))
