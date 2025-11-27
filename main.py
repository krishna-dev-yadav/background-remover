from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse 
from rembg import remove
from PIL import Image
import io

app = FastAPI(title="Image Background Remover API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "🧠 Background Remover API is running!"}

@app.post("/remove-bg")
async def remove_background(file: UploadFile = File(...)):
    try:
        input_image = await file.read()
       
        output_image_bytes = remove(input_image)
        

        image_stream = io.BytesIO(output_image_bytes)

     
        return StreamingResponse(image_stream, media_type="image/png")
    
    except Exception as e:
     
        print(f"Error processing image: {e}") 
        return {"error": str(e)}

