import os
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import ResumeRoast
from ..roast_service import generate_roast

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/roast")
async def roast_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    roast_text = generate_roast(file.filename)

    new_record = ResumeRoast(
        filename=file.filename,
        roast_text=roast_text
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return {"roast": roast_text}
