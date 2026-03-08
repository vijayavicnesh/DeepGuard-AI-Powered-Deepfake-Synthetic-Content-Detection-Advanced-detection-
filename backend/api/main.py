from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import tempfile
from typing import Optional
import shutil

from models.detector import DeepfakeDetector

app = FastAPI(title="Deepfake Detection API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=600,
)

# Initialize detector
detector = DeepfakeDetector(device='cpu')

# Request/Response Models
class TextDetectionRequest(BaseModel):
    text: str

class DetectionResponse(BaseModel):
    type: str
    result: str
    deepfake_score: float
    confidence: float
    is_deepfake: bool

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Deepfake Detection API is running"}

@app.post("/detect/image")
async def detect_image(file: UploadFile = File(...)):
    """
    Detect deepfake in image
    Accepts: JPG, PNG, BMP
    """
    if not file.filename.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
        raise HTTPException(status_code=400, detail="Only image files (jpg, png, bmp) are supported")
    
    try:
        # Save temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        # Detect
        result = detector.detect_image(tmp_path)
        detector.record_detection(result['is_deepfake'])
        
        # Clean up
        os.unlink(tmp_path)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.post("/detect/video")
async def detect_video(file: UploadFile = File(...)):
    """
    Detect deepfake in video
    Accepts: MP4, AVI, MOV, MKV
    """
    if not file.filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.flv')):
        raise HTTPException(status_code=400, detail="Only video files (mp4, avi, mov, mkv) are supported")
    
    try:
        # Save temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        # Detect
        result = detector.detect_video(tmp_path)
        if not result.get('error'):
            detector.record_detection(result['is_deepfake'])
        
        # Clean up
        os.unlink(tmp_path)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing video: {str(e)}")

@app.post("/detect/audio")
async def detect_audio(file: UploadFile = File(...)):
    """
    Detect deepfake in audio
    Accepts: MP3, WAV, FLAC, OGG
    """
    if not file.filename.lower().endswith(('.mp3', '.wav', '.flac', '.ogg', '.m4a')):
        raise HTTPException(status_code=400, detail="Only audio files (mp3, wav, flac, ogg) are supported")
    
    try:
        # Save temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        # Detect
        result = detector.detect_audio(tmp_path)
        detector.record_detection(result['is_deepfake'])
        
        # Clean up
        os.unlink(tmp_path)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing audio: {str(e)}")

@app.post("/detect/text")
async def detect_text(request: TextDetectionRequest):
    """
    Detect synthetic/deepfake in text
    """
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    try:
        result = detector.detect_text(request.text)
        detector.record_detection(result['is_deepfake'])
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing text: {str(e)}")

@app.get("/accuracy")
async def get_accuracy():
    """
    Get model accuracy metrics
    """
    return detector.get_accuracy()

@app.get("/stats")
async def get_stats():
    """
    Get detection statistics
    """
    accuracy = detector.get_accuracy()
    return {
        "accuracy_metrics": accuracy,
        "total_analyses": accuracy['total_detections'],
        "deepfakes_detected": accuracy['fake_count'],
        "real_detected": accuracy['real_count'],
        "model_version": "1.0.0",
        "supported_types": ["image", "video", "audio", "text"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
