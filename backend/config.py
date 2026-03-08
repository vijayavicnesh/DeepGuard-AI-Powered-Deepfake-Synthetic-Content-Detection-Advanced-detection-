# Backend Configuration
SUPPORTED_IMAGE_FORMATS = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']
SUPPORTED_VIDEO_FORMATS = ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.webm']
SUPPORTED_AUDIO_FORMATS = ['.mp3', '.wav', '.flac', '.ogg', '.m4a', '.aac']

# Model settings
MODEL_DEVICE = 'cpu'  # Change to 'cuda' if GPU available
VIDEO_SAMPLE_FRAMES = 10

# API settings
API_HOST = '0.0.0.0'
API_PORT = 8000
