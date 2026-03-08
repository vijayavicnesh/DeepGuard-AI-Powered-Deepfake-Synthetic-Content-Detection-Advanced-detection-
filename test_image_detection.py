#!/usr/bin/env python3
"""
Test image detection with fixed logic - should now correctly identify real images
"""
import requests
import json
import time
from PIL import Image, ImageDraw
import io

BASE_URL = "http://localhost:8000"

def create_real_image():
    """Create a realistic looking image"""
    img = Image.new('RGB', (200, 200), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw some random shapes to make it look natural
    draw.rectangle([10, 10, 50, 50], fill='red', outline='blue')
    draw.ellipse([60, 60, 100, 100], fill='green', outline='yellow')
    draw.line([110, 10, 150, 150], fill='black', width=2)
    draw.text((20, 120), "REAL IMAGE", fill='black')
    
    return img

def save_image_as_bytes(image):
    """Convert PIL image to bytes"""
    img_bytes = io.BytesIO()
    image.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    return img_bytes

print("=" * 70)
print("IMAGE DETECTION - TESTING FIXED LOGIC")
print("=" * 70)

# Wait for API
print("\n[*] Waiting for API to be ready...")
time.sleep(2)

try:
    # Create a realistic image
    print("\n[*] Creating test image...")
    real_image = create_real_image()
    img_bytes = save_image_as_bytes(real_image)
    
    # Test image detection
    print("[*] Uploading image to /detect/image endpoint...")
    files = {'file': ('test_image.png', img_bytes, 'image/png')}
    
    response = requests.post(
        f"{BASE_URL}/detect/image",
        files=files,
        timeout=15
    )
    
    print(f"\nStatus Code: {response.status_code}")
    result = response.json()
    
    print(f"\n{'=' * 70}")
    print("IMAGE DETECTION RESULT")
    print('=' * 70)
    print(f"Result: {result.get('result')}")
    print(f"Deepfake Score: {result.get('deepfake_score')}")
    print(f"Confidence: {result.get('confidence') * 100:.2f}%")
    print(f"Is Deepfake: {result.get('is_deepfake')}")
    
    print(f"\n{'=' * 70}")
    
    if result.get('result') == 'Real':
        print("✓ CORRECT! Image correctly identified as REAL")
    else:
        print("✗ WRONG! Image should be identified as REAL")
    
    print('=' * 70)
    
except Exception as e:
    print(f"\n[✗] Error: {e}")
    import traceback
    traceback.print_exc()
