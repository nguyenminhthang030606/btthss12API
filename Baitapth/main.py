from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from database import SessionLocal
from sqlalchemy.orm import Session
from models import Document

app = FastAPI()

class DocumentCreate(BaseModel):
    title: str
    subject: str
    document_type: str
    file_url: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/documents')
def get_documents(db: Session = Depends(get_db)):
    documents = db.query(Document).all()
    return {
        'message': 'Lấy danh sách tài liệu thành công',
        'data': documents
    }

@app.post('/documents')
def add_document(document: DocumentCreate, db: Session = Depends(get_db)):
    new_document = Document(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url
    )
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return {
        'message': 'Thêm tài liệu thành công',
        'data': new_document
    }

@app.delete('/documents/{document_id}')
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()
    if document is None:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy tài liệu'
        )
    db.delete(document)
    db.commit()
    return {
        'message': 'Xóa tài liệu thành công',
        'data': document
    }