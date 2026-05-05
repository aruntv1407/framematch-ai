import base64
import io
import cv2
import numpy as np
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from PIL import Image

app = FastAPI()

# Allow CORS for real-time frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static images out of backend/static/glasses
app.mount("/static", StaticFiles(directory="static"), name="static")

# Helper to decode base64
def decode_base64_image(base64_string: str) -> np.ndarray:
    if "," in base64_string:
        base64_string = base64_string.split(",")[1]
    decoded_data = base64.b64decode(base64_string)
    np_data = np.frombuffer(decoded_data, np.uint8)
    img = cv2.imdecode(np_data, cv2.IMREAD_COLOR)
    return img

import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=True, 
    max_num_faces=1, 
    refine_landmarks=True, 
    min_detection_confidence=0.5
)

# Rule-based recommendation configuration
GLASSES_CATALOG = {
    "Round": [
        {"name": "Rectangular", "tag": "Formal", "image": "/static/glasses/rectangular.jpg"},
        {"name": "Square", "tag": "Trendy", "image": "/static/glasses/square.jpg"},
        {"name": "Wayfarer", "tag": "Casual", "image": "/static/glasses/wayfarer.jpg"},
        {"name": "Geometric", "tag": "Trendy", "image": "/static/glasses/geometric.jpg"},
        {"name": "Oversized", "tag": "Casual", "image": "/static/glasses/oversized.jpg"}
    ],
    "Square": [
        {"name": "Round", "tag": "Vintage", "image": "/static/glasses/round.jpg"},
        {"name": "Oval", "tag": "Formal", "image": "/static/glasses/oval.jpg"},
        {"name": "Aviator", "tag": "Classic", "image": "/static/glasses/aviator.jpg"},
        {"name": "Rimless", "tag": "Minimalist", "image": "/static/glasses/rimless.jpg"},
        {"name": "Curved", "tag": "Sporty", "image": "/static/glasses/curved.jpg"}
    ],
    "Oval": [
        {"name": "Aviator", "tag": "Classic", "image": "/static/glasses/aviator.jpg"},
        {"name": "Square", "tag": "Trendy", "image": "/static/glasses/square.jpg"},
        {"name": "Round", "tag": "Vintage", "image": "/static/glasses/round.jpg"},
        {"name": "Rectangle", "tag": "Formal", "image": "/static/glasses/rectangular.jpg"},
        {"name": "Wrap", "tag": "Sporty", "image": "/static/glasses/wrap.jpg"}
    ],
    "Heart": [
        {"name": "Aviator", "tag": "Classic", "image": "/static/glasses/aviator.jpg"},
        {"name": "Rimless", "tag": "Minimalist", "image": "/static/glasses/rimless.jpg"},
        {"name": "Oval", "tag": "Formal", "image": "/static/glasses/oval.jpg"},
        {"name": "Light frames", "tag": "Casual", "image": "/static/glasses/lightframes.jpg"},
        {"name": "Bottom-heavy", "tag": "Trendy", "image": "/static/glasses/bottomheavy.jpg"}
    ],
    "Diamond": [
        {"name": "Oval", "tag": "Formal", "image": "/static/glasses/oval.jpg"},
        {"name": "Cat-eye", "tag": "Trendy", "image": "/static/glasses/cateye.jpg"},
        {"name": "Rimless", "tag": "Minimalist", "image": "/static/glasses/rimless.jpg"},
        {"name": "Top-heavy", "tag": "Classic", "image": "/static/glasses/topheavy.jpg"},
        {"name": "Semi-rimless", "tag": "Casual", "image": "/static/glasses/semirimless.jpg"}
    ]
}

def analyze_landmarks(landmarks, image_width, image_height):
    # MediaPipe Face landmarks IDs (approx)
    # jaw: 152 (chin), 234, 454 (sides)
    # cheekbones: 234, 454
    # forehead: 10
    
    left_cheek = [landmarks[234].x * image_width, landmarks[234].y * image_height]
    right_cheek = [landmarks[454].x * image_width, landmarks[454].y * image_height]
    chin = [landmarks[152].x * image_width, landmarks[152].y * image_height]
    forehead = [landmarks[10].x * image_width, landmarks[10].y * image_height]
    
    # distances
    face_width = abs(right_cheek[0] - left_cheek[0])
    face_height = abs(chin[1] - forehead[1])
    
    ratio = face_width / face_height if face_height > 0 else 1.0
    
    if ratio > 0.85:
        return "Round"
    elif ratio > 0.75:
        return "Square"
    elif ratio > 0.65:
        return "Oval"
    else:
        return "Heart"

class AnalyzeRequest(BaseModel):
    image: str

@app.post("/analyze-face")
async def analyze_face(req: AnalyzeRequest):
    try:
        img = decode_base64_image(req.image)
        results = face_mesh.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        
        if not results.multi_face_landmarks:
            raise HTTPException(status_code=400, detail="No face detected. Please ensure your face is well-lit and fully visible.")
        
        landmarks = results.multi_face_landmarks[0].landmark
        h, w, c = img.shape
        face_shape = analyze_landmarks(landmarks, w, h)
        
        recs = GLASSES_CATALOG.get(face_shape, GLASSES_CATALOG["Oval"])
        
        return {
            "face_shape": face_shape,
            "recommendations": recs
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
