# Zero-Shot Deepfake Detection Application

A comprehensive deepfake detection system using Vision LLM with support for images, videos, audio, and text analysis.

## Features

✨ **Multi-Modal Detection**
- 🖼️ **Image Detection**: Analyze images for deepfake indicators
- 🎥 **Video Detection**: Sample frames and analyze for synthetic content
- 🎙️ **Audio Detection**: Detect voice synthesis and audio manipulation
- 📝 **Text Detection**: Identify synthetic or AI-generated text

🎯 **Advanced Analytics**
- Deepfake score (0-1 scale)
- Confidence metrics
- Accuracy tracking
- Visual result cards with detailed metrics
- Real-time performance statistics

🎨 **Beautiful UI**
- Modern, responsive design
- Gradient backgrounds
- Smooth animations
- Drag-and-drop file upload
- Real-time result updates

⚡ **Vision LLM Integration**
- Uses CLIP Vision Transformer
- Zero-shot learning approach
- GPU-ready (CPU fallback)

## Project Structure

```
z1/
├── backend/
│   ├── api/
│   │   ├── main.py                 # FastAPI application
│   │   └── frontend_server.py      # Frontend HTTP server
│   ├── models/
│   │   └── detector.py             # DeepfakeDetector class
│   ├── utils/
│   ├── config.py                   # Configuration
│   └── __init__.py
├── frontend/
│   └── public/
│       ├── index.html              # HTML entry point
│       ├── app.jsx                 # React application
│       └── styles.css              # Styling
├── run.py                          # Main launcher script
├── run.bat                         # Windows batch launcher
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Requirements

- Python 3.9+
- Windows/Linux/Mac
- 4GB+ RAM (8GB+ recommended)
- GPU optional (CUDA 11.8+ for GPU acceleration)

## Installation

### 1. Clone/Setup Project

```bash
cd z1
```

### 2. Install Dependencies

The setup will automatically install all required packages:

```bash
# Activate virtual environment
venv\Scripts\activate.bat  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

## Running the Application

### Option 1: Windows Batch Script (Easiest)

```bash
run.bat
```

### Option 2: Direct Python

```bash
python run.py
```

### Option 3: Manual Start

```bash
# Terminal 1 - Start Backend API
cd backend
python -m uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Start Frontend Server
cd backend
python api/frontend_server.py
```

## Usage

### 1. Open Application
Navigate to: **http://localhost:3000**

### 2. Choose Detection Type

#### Image Detection
- Click upload area or drag image
- Supported: JPG, PNG, BMP
- Max size: 50MB

#### Video Detection
- Set sample frames (5-30 recommended)
- Click upload or drag video
- Supported: MP4, AVI, MOV, MKV
- Max size: 100MB

#### Audio Detection
- Click upload or drag audio file
- Supported: MP3, WAV, FLAC, OGG
- Max size: 50MB

#### Text Detection
- Paste or type text
- Click "Analyze Text"
- Any length text

### 3. View Results

Results display:
- 🚨 **Deepfake Detected** / ✅ **Real Content**
- Deepfake Score (0-1, higher = more likely fake)
- Confidence percentage
- Type-specific metrics
- Visual score bar

### 4. Monitor Accuracy

Accuracy section shows:
- Overall Accuracy %
- Real Detection Accuracy %
- Fake Detection Accuracy %
- Total Detections
- Real/Fake counts

## API Endpoints

### Detection Endpoints

```
POST /detect/image       - Detect deepfake in image
POST /detect/video       - Detect deepfake in video
POST /detect/audio       - Detect deepfake in audio
POST /detect/text        - Detect synthetic text
```

### Information Endpoints

```
GET  /health            - Health check
GET  /accuracy          - Get accuracy metrics
GET  /stats             - Get detection statistics
GET  /docs              - API documentation (Swagger UI)
```

## Example API Usage

### Detect Image (cURL)

```bash
curl -X POST "http://localhost:8000/detect/image" \
  -F "file=@image.jpg"
```

### Detect Text (Python)

```python
import requests

response = requests.post(
    "http://localhost:8000/detect/text",
    json={"text": "Your text here"}
)
print(response.json())
```

## Response Format

### Detection Response

```json
{
  "type": "image",
  "result": "Deepfake",
  "deepfake_score": 0.6234,
  "confidence": 0.2468,
  "is_deepfake": true
}
```

### Accuracy Response

```json
{
  "overall_accuracy": 0.87,
  "real_accuracy": 0.89,
  "fake_accuracy": 0.85,
  "total_detections": 42,
  "real_count": 25,
  "fake_count": 17
}
```

## Model Details

### Vision LLM Integration
- **Model**: OpenAI CLIP ViT-Base-32
- **Approach**: Zero-shot learning
- **Training**: Leverages pre-trained vision transformers

### Detection Methods

#### Image Analysis
- Feature variance analysis
- Color distribution metrics
- Edge density calculation
- Synthetic artifact detection

#### Video Analysis
- Multi-frame sampling
- Temporal consistency checking
- Frame-level analysis averaging
- Variance metric computation

#### Audio Analysis
- MFCC (Mel-Frequency Cepstral Coefficients)
- Spectral centroid analysis
- Zero-crossing rate
- Synthetic speech pattern detection

#### Text Analysis
- Uniqueness ratio calculation
- Word distribution analysis
- Punctuation patterns
- Vocabulary diversity metrics

## Configuration

Edit `backend/config.py` to customize:

```python
MODEL_DEVICE = 'cpu'  # Change to 'cuda' for GPU
VIDEO_SAMPLE_FRAMES = 10  # Adjust frame sampling
API_PORT = 8000  # Change API port
```

## Performance Tips

1. **GPU Acceleration**
   - Install CUDA: https://developer.nvidia.com/cuda-downloads
   - Change `MODEL_DEVICE = 'cuda'` in config.py
   - 5-10x faster processing

2. **Video Processing**
   - Reduce `sample_frames` for faster analysis
   - Process shorter videos for better accuracy

3. **Batch Processing**
   - Process multiple files sequentially
   - System will track accuracy across all detections

## Troubleshooting

### Port Already in Use
```bash
# Change port in run.py or config.py
python -m uvicorn api.main:app --port 8001
```

### CORS Errors
- Ensure frontend is on http://localhost:3000
- Ensure API is on http://localhost:8000
- Check browser console for details

### Model Download Issues
- First run downloads CLIP model (~350MB)
- Requires internet connection
- Model cached locally for subsequent runs

### Memory Issues
- Reduce `sample_frames` for videos
- Process smaller files
- Close other applications
- Consider using GPU mode

## Advanced Features

### Batch Processing
Upload multiple files sequentially and track overall accuracy.

### Custom Scoring
Modify `_calculate_deepfake_score()` in `backend/models/detector.py` for custom scoring logic.

### Model Training
Replace CLIP with fine-tuned model by modifying `DeepfakeDetector.__init__()`.

## Security Note

This tool is for research and educational purposes. Always verify results with human review for critical decisions.

## Performance Metrics

- **Image**: ~500ms per image
- **Video**: ~2-5s per video (depends on frame count)
- **Audio**: ~1-2s per audio file
- **Text**: ~100ms per text sample

## License

MIT License - See LICENSE file

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation at http://localhost:8000/docs
3. Check browser console for client-side errors
4. Review terminal output for server errors

## Future Enhancements

- [ ] Batch processing UI
- [ ] Database for detection history
- [ ] Advanced analytics dashboard
- [ ] Custom model training interface
- [ ] Real-time streaming detection
- [ ] Multi-language text support
- [ ] Export reports functionality

---

**Created**: January 2026
**Status**: Active Development
**Version**: 1.0.0
