from flask import Flask, jsonify, request
import sys
import os
import tempfile
from werkzeug.utils import secure_filename

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from models.detector import DeepfakeDetector

app = Flask(__name__)
UPLOAD_FOLDER = tempfile.gettempdir()
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'bmp', 'mp4', 'avi', 'mov', 'mkv', 'mp3', 'wav', 'flac', 'ogg'}

# Initialize detector
detector = DeepfakeDetector(device='cpu')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.before_request
def handle_preflight():
    if request.method == 'OPTIONS':
        response = app.make_default_options_response()
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Content-Disposition, Authorization'
        return response

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type, Content-Disposition, Authorization'
    response.headers['Access-Control-Expose-Headers'] = 'Content-Length'
    response.headers['Access-Control-Max-Age'] = '3600'
    return response

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "message": "Deepfake Detection API is running"})

@app.route('/accuracy', methods=['GET'])
def accuracy():
    acc = detector.get_accuracy()
    return jsonify(acc)

@app.route('/detect/image', methods=['POST', 'OPTIONS'])
def detect_image():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Save temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(temp_path)
        
        try:
            # Detect
            result = detector.detect_image(temp_path)
            if 'error' not in result:
                detector.record_detection(result['is_deepfake'])
            
            return jsonify(result), 200
        finally:
            # Clean up
            try:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            except:
                pass
    except Exception as e:
        print(f"Image detection error: {e}")
        return jsonify({'error': str(e), 'type': 'image'}), 500

@app.route('/detect/video', methods=['POST'])
def detect_video():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Save temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(temp_path)
        
        # Detect
        result = detector.detect_video(temp_path)
        detector.record_detection(result['is_deepfake'])
        
        # Clean up
        try:
            os.remove(temp_path)
        except:
            pass
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/detect/audio', methods=['POST'])
def detect_audio():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type'}), 400
        
        # Save temporarily
        filename = secure_filename(file.filename)
        temp_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(temp_path)
        
        # Detect
        result = detector.detect_audio(temp_path)
        detector.record_detection(result['is_deepfake'])
        
        # Clean up
        try:
            os.remove(temp_path)
        except:
            pass
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/detect/text', methods=['POST'])
def detect_text():
    data = request.get_json()
    text = data.get('text', '')
    result = detector.detect_text(text)
    detector.record_detection(result['is_deepfake'])
    return jsonify(result)

@app.route('/stats', methods=['GET'])
def stats():
    return jsonify({
        "model_version": "1.0.0",
        "supported_types": ["image", "video", "audio", "text"],
        "total_analyses": 0,
        "deepfakes_detected": detector.detections['fake'],
        "real_content_detected": detector.detections['real']
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=False)
