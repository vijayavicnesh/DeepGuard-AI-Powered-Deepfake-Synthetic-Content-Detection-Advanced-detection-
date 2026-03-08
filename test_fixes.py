#!/usr/bin/env python3
"""
Test the fixed detection system with sample data
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"

print("\n" + "=" * 80)
print("TESTING FIXED DETECTION SYSTEM")
print("=" * 80)

# Wait for API to be ready
time.sleep(2)

# Test text detection with realistic samples
print("\n[TEST 1] TEXT DETECTION - REAL AUTHENTIC TEXT")
print("-" * 80)

authentic_texts = [
    "The weather today is beautiful with clear skies and mild temperatures.",
    "I had a great time at the park yesterday. The kids enjoyed playing on the swings.",
    "The meeting was productive and we made good progress on the project.",
    "She loves reading books in the morning while drinking her coffee.",
]

for i, text in enumerate(authentic_texts, 1):
    try:
        resp = requests.post(
            f"{BASE_URL}/detect/text",
            json={"text": text},
            timeout=5
        )
        data = resp.json()
        print(f"\nSample {i}:")
        print(f"  Text: '{text}'")
        print(f"  Result: {data.get('result')}")
        print(f"  Score: {data.get('deepfake_score')}")
        print(f"  Is Deepfake: {data.get('is_deepfake')}")
        
        if data.get('result') == 'Authentic' and not data.get('is_deepfake'):
            print(f"  ✓ CORRECT - Identified as Authentic")
        else:
            print(f"  ✗ WRONG - Should be Authentic")
    except Exception as e:
        print(f"  Error: {e}")

# Test health
print("\n\n[TEST 2] API HEALTH")
print("-" * 80)
try:
    resp = requests.get(f"{BASE_URL}/health")
    print(f"Status: {resp.status_code}")
    print(f"Response: {json.dumps(resp.json(), indent=2)}")
    if resp.status_code == 200:
        print("✓ API is healthy")
except Exception as e:
    print(f"✗ Error: {e}")

# Test accuracy
print("\n\n[TEST 3] ACCURACY METRICS")
print("-" * 80)
try:
    resp = requests.get(f"{BASE_URL}/accuracy")
    data = resp.json()
    print(f"Overall Accuracy: {data.get('overall_accuracy') * 100:.2f}%")
    print(f"Real Detection: {data.get('real_accuracy') * 100:.2f}%")
    print(f"Fake Detection: {data.get('fake_accuracy') * 100:.2f}%")
    print(f"Total Detections: {data.get('total_detections')}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)
print("TESTING COMPLETE")
print("=" * 80)
