"""
Backend utils for deepfake detection
"""
import os
from typing import List

def get_supported_formats() -> dict:
    """Get supported file formats"""
    return {
        'images': ['.jpg', '.jpeg', '.png', '.bmp', '.gif'],
        'videos': ['.mp4', '.avi', '.mov', '.mkv', '.flv', '.webm'],
        'audio': ['.mp3', '.wav', '.flac', '.ogg', '.m4a', '.aac'],
    }

def is_supported_file(filename: str, file_type: str) -> bool:
    """Check if file format is supported"""
    formats = get_supported_formats()
    file_ext = os.path.splitext(filename)[1].lower()
    
    if file_type in formats:
        return file_ext in formats[file_type]
    return False

def format_file_size(bytes: int) -> str:
    """Format file size for display"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes < 1024:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024
    return f"{bytes:.1f} TB"

def ensure_upload_dir(upload_dir: str) -> None:
    """Ensure upload directory exists"""
    os.makedirs(upload_dir, exist_ok=True)
