#!/usr/bin/env python3
"""
Test the AGGRESSIVE deepfake detection algorithm
This script will test if AI-generated content with logos is now properly detected
"""

import sys
import os
from PIL import Image
import numpy as np

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from models.detector import DeepfakeDetector

def create_test_ai_logo_image():
    """Create a synthetic AI-generated logo-like image for testing"""
    # Create an image with characteristics of AI-generated content:
    # - Very smooth, uniform colors
    # - Artificial edges
    # - Low frequency content
    
    img = Image.new('RGB', (256, 256), color=(200, 200, 200))
    pixels = img.load()
    
    # Add geometric shapes (like a logo)
    for i in range(100, 150):
        for j in range(100, 150):
            pixels[i, j] = (100, 150, 255)  # Blue square
    
    for i in range(80, 90):
        for j in range(100, 150):
            pixels[i, j] = (255, 100, 100)  # Red line
    
    # Make it very smooth (AI characteristic)
    img_array = np.array(img, dtype=np.float32)
    img_smoothed = img_array.copy()
    
    # Apply strong smoothing to simulate AI generation
    for _ in range(3):
        img_smoothed = (np.roll(img_smoothed, 1, axis=0) + 
                       np.roll(img_smoothed, -1, axis=0) + 
                       np.roll(img_smoothed, 1, axis=1) + 
                       np.roll(img_smoothed, -1, axis=1)) / 4
    
    img_smoothed = np.clip(img_smoothed, 0, 255).astype(np.uint8)
    return Image.fromarray(img_smoothed)

def create_test_real_image():
    """Create a realistic natural image for testing"""
    # Random noise with natural characteristics
    img_array = np.random.randint(50, 200, (256, 256, 3), dtype=np.uint8)
    
    # Add some natural texture
    for i in range(0, 256, 20):
        for j in range(0, 256, 20):
            img_array[i:i+10, j:j+10] = np.random.randint(100, 180, (10, 10, 3))
    
    return Image.fromarray(img_array)

def test_detection():
    """Run detection tests"""
    print("=" * 60)
    print("AGGRESSIVE DEEPFAKE DETECTION TEST")
    print("=" * 60)
    
    detector = DeepfakeDetector()
    
    # Test 1: AI-generated logo image (should be DEEPFAKE)
    print("\n[TEST 1] AI-Generated Logo Image")
    print("-" * 60)
    ai_logo_img = create_test_ai_logo_image()
    ai_logo_array = np.array(ai_logo_img)
    
    result = detector.detect_image(ai_logo_array)
    print(f"Result: {result['result']}")
    print(f"Score: {result['deepfake_score']:.4f}")
    print(f"Confidence: {result['confidence']:.4f}")
    print(f"Is Deepfake: {result['is_deepfake']}")
    
    if result['is_deepfake']:
        print("✓ PASS - Correctly detected as DEEPFAKE")
    else:
        print("✗ FAIL - Should be detected as DEEPFAKE!")
    
    # Test 2: Real image (should be REAL)
    print("\n[TEST 2] Real/Natural Image")
    print("-" * 60)
    real_img = create_test_real_image()
    real_array = np.array(real_img)
    
    result = detector.detect_image(real_array)
    print(f"Result: {result['result']}")
    print(f"Score: {result['deepfake_score']:.4f}")
    print(f"Confidence: {result['confidence']:.4f}")
    print(f"Is Deepfake: {result['is_deepfake']}")
    
    if not result['is_deepfake']:
        print("✓ PASS - Correctly detected as REAL")
    else:
        print("✗ FAIL - Should be detected as REAL!")
    
    print("\n" + "=" * 60)
    print("DETECTION THRESHOLD: 0.35 (AGGRESSIVE)")
    print("Weights: Frequency(30%), Face(25%), Edge(25%), Color(10%)")
    print("         Blur(5%), Compression(3%), Statistical(2%)")
    print("=" * 60)

if __name__ == '__main__':
    try:
        test_detection()
    except Exception as e:
        print(f"Error during testing: {e}")
        import traceback
        traceback.print_exc()
