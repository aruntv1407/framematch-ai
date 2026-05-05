# FrameMatch AI Live 🕶️

> **Tagline:** Discover your perfect frames in real-time using AI-powered face shape analysis.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/username/framematch-ai.svg?style=social&label=Star)](https://github.com/username/framematch-ai)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-20232A?style=flat&logo=react&logoColor=61DAFB)](https://reactjs.org/)

## 🚧 Work in Progress
**This project is currently under active development.** Features, UI, and algorithms are subject to frequent changes. The core functionality is working, but expect minor bugs or unpolished edge cases as we move towards version 1.0.

---

## 📖 Description
FrameMatch AI Live is a full-stack web application designed to help users find the perfect sunglasses or eyeglasses based on their unique facial structure. Using your webcam, the application captures an image, processes 468 facial landmarks via MediaPipe, calculates your face shape in real-time, and instantly curates a personalized selection of frames.

---

## ✨ Features
- **Real-Time Webcam Capture:** Seamlessly capture images directly from your browser.
- **Advanced Face Landmark Detection:** Utilizes MediaPipe Face Mesh for high-precision facial mapping.
- **Face Shape Classification:** Automatically categorizes faces into shapes (Round, Square, Oval, Heart, etc.).
- **Smart Recommendation Engine:** Suggests glasses styles tailored to complement your specific face shape.
- **Fast & Responsive UI:** Built with React and Tailwind CSS for a smooth, modern experience across devices.

---

## 🛠️ Tech Stack
### Frontend
- React 18
- Vite
- Tailwind CSS
- `react-webcam`
- Axios

### Backend
- Python 3.9+
- FastAPI
- MediaPipe
- OpenCV
- Uvicorn

---

## 📸 Screenshots

*(Replace these placeholders with actual screenshots of your application)*

| Camera Capture | Analysis & Results |
|:---:|:---:|
| ![Capture UI](https://placehold.co/600x400/E2E8F0/1E293B?text=Capture+UI+Screenshot) | ![Results UI](https://placehold.co/600x400/E2E8F0/1E293B?text=Results+UI+Screenshot) |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 16+

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/framematch-ai.git
cd framematch-ai
```

### 2. Backend Setup
```bash
cd backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the backend server
uvicorn main:app --reload --port 8000
```
The backend will be available at `http://localhost:8000`.

### 3. Frontend Setup
Open a new terminal window:
```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```
The frontend will be available at `http://localhost:5173`.

---

## 💡 Usage Instructions
1. Open the frontend URL in your browser.
2. Grant camera permissions when prompted.
3. Position your face clearly within the circular guide.
4. Click **"Capture & Analyze"**.
5. Wait a few seconds for the AI to process your landmarks.
6. Browse your personalized glasses recommendations!

---

## 🗺️ Roadmap
- [ ] Add support for uploading images instead of just webcam.
- [ ] Implement a 3D Virtual Try-On feature.
- [ ] Expand the glasses catalog and integrate purchasing links.
- [ ] Improve face shape algorithm accuracy with a larger dataset.
- [ ] Dockerize the application for easier deployment.

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! 
Feel free to check the [issues page](https://github.com/yourusername/framematch-ai/issues).

---

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
