# AI Traffic Violation Detection System

An advanced AI system for detecting traffic violations using computer vision.

## Features
- **Vehicle Detection**: Cars, Motorcycles, Trucks, Buses (YOLOv8).
- **Violation Detection**:
    - No Helmet (Motorcyclists).
    - No Seatbelt (Drivers - Experimental).
    - Phone Usage (Drivers - Experimental).
    - Red Light Violation (Mock Logic/Area based).
    - Overspeeding (Tracking based).
- **License Plate Recognition**: Automatic Number Plate Recognition (ANPR) using PaddleOCR.
- **Real-time Dashboard**: Web interface for monitoring and alerts.
- **Evidence Recording**: Auto-save images/clips of violations.

## Installation

### Prerequisites
- Python 3.9+
- Node.js 18+
- Visual C++ Build Tools (for Windows)

### 1. Setup Python Environment
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Setup Dashboard
```bash
cd frontend
npm install
```

## Usage

### 1. Start Backend API
```bash
uvicorn backend.main:app --reload
```
API running at: http://localhost:8000

### 2. Start Frontend Dashboard
```bash
cd frontend
npm run dev
```
Dashboard running at: http://localhost:3000

### 3. Start AI Engine
```bash
python -m ai_engine.main
```

## Configuration
Edit `ai_engine/config.py` to set camera sources and thresholds.

## License
MIT
