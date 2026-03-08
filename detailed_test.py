#!/usr/bin/env python3
"""
Detailed testing of API endpoints
"""
import sys
import time
import json

# Test detector directly (no HTTP)
print("=" * 70)
print("TESTING DETECTOR DIRECTLY")
print("=" * 70)

try:
    from backend.models.detector import DeepfakeDetector
    
    detector = DeepfakeDetector(device='cpu')
    print("[✓] DeepfakeDetector initialized successfully")
    
    # Test text detection
    print("\n[*] Testing text detection...")
    text_result = detector.detect_text("This is a test message to see if the detector works properly")
    print(f"    Result: {json.dumps(text_result, indent=2)}")
    
    # Test accuracy
    print("\n[*] Testing get_accuracy...")
    accuracy = detector.get_accuracy()
    print(f"    Result: {json.dumps(accuracy, indent=2)}")
    
    # Record a detection
    print("\n[*] Recording a detection...")
    detector.record_detection(False)
    accuracy_after = detector.get_accuracy()
    print(f"    Result: {json.dumps(accuracy_after, indent=2)}")
    
    print("\n[✓] Detector works correctly!")
    
except Exception as e:
    print(f"[✗] Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test API endpoints
print("\n" + "=" * 70)
print("TESTING API ENDPOINTS")
print("=" * 70)

time.sleep(2)

try:
    import requests
    
    BASE_URL = "http://localhost:8000"
    
    # Test health
    print("\n[*] Testing /health endpoint...")
    resp = requests.get(f"{BASE_URL}/health", timeout=5)
    print(f"    Status: {resp.status_code}")
    print(f"    Response: {resp.json()}")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    print("[✓] /health endpoint works!")
    
    # Test accuracy
    print("\n[*] Testing /accuracy endpoint...")
    resp = requests.get(f"{BASE_URL}/accuracy", timeout=5)
    print(f"    Status: {resp.status_code}")
    print(f"    Response: {resp.json()}")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    print("[✓] /accuracy endpoint works!")
    
    # Test text detection
    print("\n[*] Testing /detect/text endpoint...")
    data = {
        "text": "The quick brown fox jumps over the lazy dog. This is a test message."
    }
    resp = requests.post(
        f"{BASE_URL}/detect/text",
        json=data,
        timeout=5,
        headers={"Content-Type": "application/json"}
    )
    print(f"    Status: {resp.status_code}")
    print(f"    Response: {resp.json()}")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    print("[✓] /detect/text endpoint works!")
    
    # Test stats
    print("\n[*] Testing /stats endpoint...")
    resp = requests.get(f"{BASE_URL}/stats", timeout=5)
    print(f"    Status: {resp.status_code}")
    print(f"    Response: {resp.json()}")
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    print("[✓] /stats endpoint works!")
    
    print("\n" + "=" * 70)
    print("[✓✓✓] ALL TESTS PASSED! ✓✓✓")
    print("=" * 70)
    
except requests.ConnectionError as e:
    print(f"[✗] Connection error: {e}")
    print("    Make sure the API is running on http://localhost:8000")
    sys.exit(1)
except Exception as e:
    print(f"[✗] Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
