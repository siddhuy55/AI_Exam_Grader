import os
from pdf2image import convert_from_path
from PIL import Image

def process_document(file_path: str):
    """
    Takes a file path (PDF, JPG, PNG) and returns a list of PIL Images.
    Every page of a PDF becomes its own image.
    """
    file_ext = os.path.splitext(file_path)[1].lower()
    images = []

    try:
        if file_ext == ".pdf":
            print(f"Converting PDF to images: {file_path}")
            
            # Pointing directly to your extracted Poppler bin folder
            POPPLER_PATH = r"C:\poppler\poppler-25.12.0\Library\bin"
            
            # Using the path to safely convert the PDF
            images = convert_from_path(file_path, poppler_path=POPPLER_PATH)
            
        elif file_ext in [".jpg", ".jpeg", ".png"]:
            print(f"Loading image: {file_path}")
            img = Image.open(file_path).convert("RGB")
            images.append(img)
            
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")
        
        print(f"Successfully processed {len(images)} page(s).")
        return images
        
    except Exception as e:
        print(f"Error processing document: {e}")
        return []