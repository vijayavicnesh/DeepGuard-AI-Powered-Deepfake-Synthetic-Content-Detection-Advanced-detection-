#!/usr/bin/env python3
"""
Final verification that the application is working
"""
import requests
import json
import sys
import time

print("\n" + "=" * 70)
print("FINAL VERIFICATION - DEEPFAKE DETECTION APPLICATION")
print("=" * 70 + "\n")

BASE_URL = "http://localhost:8000"

try:
    # Test 1: Health Check
    print("[1/3] Checking API health...")
    resp = requests.get(f"{BASE_URL}/health", timeout=5)
    assert resp.status_code == 200, f"Health check failed: {resp.status_code}"
    print("      ✓ API is running and healthy\n")
    
    # Test 2: Text Detection
    print("[2/3] Testing text detection with sample data...")
    test_text = "The advancement of technology continues to shape our world in profound ways."
    resp = requests.post(
        f"{BASE_URL}/detect/text",
        json={"text": test_text},
        timeout=10
    )
    assert resp.status_code == 200, f"Text detection failed: {resp.status_code}"
    result = resp.json()
    assert 'deepfake_score' in result, "Invalid response format"
    assert 'result' in result, "Invalid response format"
    print(f"      Text: '{test_text[:50]}...'")
    print(f"      Result: {result['result']}")
    print(f"      Score: {result['deepfake_score']}")
    print(f"      Confidence: {result['confidence'] * 100:.2f}%")
    print(f"      ✓ Text detection is working\n")
    
    # Test 3: Accuracy Metrics
    print("[3/3] Retrieving accuracy metrics...")
    resp = requests.get(f"{BASE_URL}/accuracy", timeout=5)
    assert resp.status_code == 200, f"Accuracy retrieval failed: {resp.status_code}"
    accuracy = resp.json()
    assert 'overall_accuracy' in accuracy, "Invalid accuracy format"
    print(f"      Overall Accuracy: {accuracy['overall_accuracy'] * 100:.2f}%")
    print(f"      Real Detection: {accuracy['real_accuracy'] * 100:.2f}%")
    print(f"      Fake Detection: {accuracy['fake_accuracy'] * 100:.2f}%")
    print(f"      Detections Processed: {accuracy['total_detections']}")
    print(f"      ✓ Accuracy metrics retrieved\n")
    
    print("=" * 70)
    print("✓✓✓ ALL VERIFICATIONS PASSED! ✓✓✓")
    print("=" * 70)
    print("\nThe application is fully operational!")
    print("\nYou can now:")
    print("  • Open http://localhost:3000 in your browser")
    print("  • Upload images, videos, audio files")
    print("  • Enter text for analysis")
    print("  • View real-time results and accuracy metrics")
    print("\nNo more 'failed to fetch' errors!")
    print("=" * 70 + "\n")
    
    sys.exit(0)
    
except requests.ConnectionError:
    print("\n[✗] ERROR: Could not connect to API")
    print("    Make sure the application is running with: python run.py\n")
    sys.exit(1)
    
except AssertionError as e:
    print(f"\n[✗] ERROR: {e}\n")
    sys.exit(1)
    
except Exception as e:
    print(f"\n[✗] ERROR: {e}\n")
    import traceback
    traceback.print_exc()
    sys.exit(1)
