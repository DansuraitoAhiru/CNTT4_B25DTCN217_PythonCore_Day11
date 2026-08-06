from fastapi import FastAPI, Depends, HTTPException, status
from routers.book_router import router
from database import Base, engine, get_db
from sqlalchemy import text
from sqlalchemy.orm import Session

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(router)

@app.get("/test-connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "status": "Success",
            "message": "Kết nối thành công"
        }
    except Exception as error:
        raise HTTPException(status.HTTP_500_INTERNAL_SERVER_ERROR, str(error))