import os
from fastapi import FastAPI, UploadFile, File
from rembg import remove
from PIL import Image
import io
from fastapi.responses import Response
import uvicorn

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Server is Running"}

@app.post("/remove-bg")
async def remove_bg(file: UploadFile = File(...)):
    input_image = Image.open(file.file)
    # Professional finishing ke liye alpha_matting enable hai
    output_image = remove(input_image, alpha_matting=True)
    
    img_byte_arr = io.BytesIO()
    output_image.save(img_byte_arr, format='PNG')
    return Response(content=img_byte_arr.getvalue(), media_type="image/png")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

