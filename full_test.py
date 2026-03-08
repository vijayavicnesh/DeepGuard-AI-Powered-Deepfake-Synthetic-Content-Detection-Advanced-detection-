#!/usr/bin/env python3
"""
Complete test of the deepfake detection application
Tests everything: detector, API, and provides sample data
"""
import subprocess
import time
import requests
import json
import sys
import os
import signal

def test_detector():
    """Test the detector directly"""
    print("\n" + "=" * 70)
    print("PHASE 1: TESTING DETECTOR DIRECTLY")
    print("=" * 70)
    
    try:
        from backend.models.detector import DeepfakeDetector
        
        detector = DeepfakeDetector(device='cpu')
        print("[✓] DeepfakeDetector initialized successfully\n")
        
        # Test 1: Text detection
        print("[TEST 1] Text Detection")
        print("-" * 70)
        texts = [
            "This is a legitimate human-written message about the weather today.",
            "The rapid advancement of technology has revolutionized society.",
            "I think the best approach is to consider multiple perspectives.",
        ]
        
        for i, text in enumerate(texts, 1):
            result = detector.detect_text(text)
            print(f"\nSample {i}:")
            print(f"  Text: '{text[:50]}...'")
            print(f"  Result: {result['result']}")
            print(f"  Score: {result['deepfake_score']}")
            print(f"  Confidence: {result['confidence'] * 100:.2f}%")
            print(f"  Is Deepfake: {result['is_deepfake']}")
        
        # Record detections
        print(f"\n[Simulating 3 detections...]")
        for i in range(3):
            result = detector.detect_text(texts[i % len(texts)])
            detector.record_detection(result['is_deepfake'])
        
        # Test 2: Accuracy
        print("\n[TEST 2] Accuracy Tracking")
        print("-" * 70)
        accuracy = detector.get_accuracy()
        print(f"\nAccuracy Metrics:")
        print(f"  Overall Accuracy: {accuracy['overall_accuracy'] * 100:.2f}%")
        print(f"  Real Detection: {accuracy['real_accuracy'] * 100:.2f}%")
        print(f"  Fake Detection: {accuracy['fake_accuracy'] * 100:.2f}%")
        print(f"  Total Detections: {accuracy['total_detections']}")
        print(f"  Real Count: {accuracy['real_count']}")
        print(f"  Fake Count: {accuracy['fake_count']}")
        
        print("\n[✓] Detector tests passed!")
        return True
        
    except Exception as e:
        print(f"[✗] Detector test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_api():
    """Test the API endpoints"""
    print("\n" + "=" * 70)
    print("PHASE 2: TESTING API ENDPOINTS")
    print("=" * 70)
    
    BASE_URL = "http://localhost:8000"
    all_passed = True
    
    # Test 1: Health
    print("\n[TEST 1] Health Check")
    print("-" * 70)
    try:
        resp = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"Status Code: {resp.status_code}")
        print(f"Response: {json.dumps(resp.json(), indent=2)}")
        if resp.status_code == 200:
            print("[✓] Health endpoint working!")
        else:
            print(f"[✗] Expected 200, got {resp.status_code}")
            all_passed = False
    except Exception as e:
        print(f"[✗] Health check failed: {e}")
        all_passed = False
    
    # Test 2: Accuracy
    print("\n[TEST 2] Accuracy Endpoint")
    print("-" * 70)
    try:
        resp = requests.get(f"{BASE_URL}/accuracy", timeout=5)
        print(f"Status Code: {resp.status_code}")
        data = resp.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        if resp.status_code == 200:
            print("[✓] Accuracy endpoint working!")
        else:
            print(f"[✗] Expected 200, got {resp.status_code}")
            all_passed = False
    except Exception as e:
        print(f"[✗] Accuracy endpoint failed: {e}")
        all_passed = False
    
    # Test 3: Text Detection
    print("\n[TEST 3] Text Detection Endpoint")
    print("-" * 70)
    sample_texts = [
        "This is a genuine human message about artificial intelligence.",
        "The development of new technologies continues to reshape our world.",
    ]
    
    for i, text in enumerate(sample_texts, 1):
        try:
            data = {"text": text}
            resp = requests.post(
                f"{BASE_URL}/detect/text",
                json=data,
                timeout=10,
                headers={"Content-Type": "application/json"}
            )
            print(f"\nSample {i}:")
            print(f"Status Code: {resp.status_code}")
            result = resp.json()
            print(f"Text: '{text[:50]}...'")
            print(f"Result: {result.get('result')}")
            print(f"Score: {result.get('deepfake_score')}")
            print(f"Confidence: {result.get('confidence') * 100:.2f}%")
            
            if resp.status_code == 200:
                print("[✓] Request successful!")
            else:
                print(f"[✗] Expected 200, got {resp.status_code}")
                all_passed = False
        except Exception as e:
            print(f"[✗] Request failed: {e}")
            all_passed = False
    
    # Test 4: Stats
    print("\n[TEST 4] Stats Endpoint")
    print("-" * 70)
    try:
        resp = requests.get(f"{BASE_URL}/stats", timeout=5)
        print(f"Status Code: {resp.status_code}")
        data = resp.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        if resp.status_code == 200:
            print("[✓] Stats endpoint working!")
        else:
            print(f"[✗] Expected 200, got {resp.status_code}")
            all_passed = False
    except Exception as e:
        print(f"[✗] Stats endpoint failed: {e}")
        all_passed = False
    
    if all_passed:
        print("\n[✓] All API tests passed!")
    else:
        print("\n[✗] Some API tests failed!")
    
    return all_passed

def main():
    """Main test runner"""
    print("\n" + "=" * 70)
    print("COMPREHENSIVE DEEPFAKE DETECTION APPLICATION TEST")
    print("=" * 70)
    print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Phase 1: Test detector
    detector_ok = test_detector()
    
    # Phase 2: Wait for API and test
    print("\n[*] Waiting 3 seconds for API to be ready...")
    time.sleep(3)
    
    api_ok = False
    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"\n[Attempt {attempt + 1}/{max_retries}] Connecting to API...")
            requests.get("http://localhost:8000/health", timeout=2)
            api_ok = test_api()
            break
        except requests.ConnectionError:
            if attempt < max_retries - 1:
                print(f"[*] API not ready yet, retrying in 2 seconds...")
                time.sleep(2)
            else:
                print(f"[✗] Could not connect to API after {max_retries} attempts")
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Detector Tests: {'✓ PASSED' if detector_ok else '✗ FAILED'}")
    print(f"API Tests:      {'✓ PASSED' if api_ok else '✗ FAILED'}")
    
    if detector_ok and api_ok:
        print("\n[✓✓✓] ALL TESTS PASSED! APPLICATION IS WORKING! ✓✓✓")
        return 0
    else:
        print("\n[✗✗✗] SOME TESTS FAILED!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
