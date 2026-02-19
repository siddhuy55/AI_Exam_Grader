from fastapi import FastAPI, File, UploadFile, HTTPException
import shutil
import os

# Initialize the FastAPI app
app = FastAPI(title="AI Exam Grader API", version="1.0")

# Ensure our temporary upload directory exists
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Exam Grader API. System is running."}

@app.post("/upload-exam/")
async def upload_exam(file: UploadFile = File(...)):
    """
    Endpoint to receive student copies in PDF, JPEG, or PNG formats.
    """
    # Allowed file extensions
    allowed_extensions = [".pdf", ".jpg", ".jpeg", ".png"]
    file_ext = os.path.splitext(file.filename)[1].lower()

    if file_ext not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a PDF, JPG, or PNG.")

    # Create a secure path to save the file temporarily
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save the uploaded file to our server
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "filename": file.filename, 
        "status": "Upload successful", 
        "message": f"File ready for AI extraction."
    }