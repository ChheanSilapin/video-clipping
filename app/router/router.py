from fastapi import APIRouter, UploadFile, File
import shutil
import os
from app.services.process_video import process_video
import uuid

router = APIRouter()


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/generate-shorts/")
async def generate_shorts(file: UploadFile = File(...)):
    # Generate a unique filename
    file_id = str(uuid.uuid4())
    extension = os.path.splitext(file.filename)[1]
    temp_filename = f"{file_id}{extension}"
    temp_path = os.path.join(UPLOAD_DIR, temp_filename)
    
    # Save uploaded file
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Process video synchronously for now (to return results immediately)
    # In a real app, this should be a background task or use a queue
    try:
        generated_files = process_video(temp_path)
        return {"status": "success", "generated_files": generated_files}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        # Cleanup uploaded file
        if os.path.exists(temp_path):
            os.remove(temp_path)