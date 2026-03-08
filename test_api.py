#!/usr/bin/env python3
"""
Test script to verify API endpoints are working
"""
import requests
import json
import sys

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("[*] Testing health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"   Error: {e}")
        return False

def test_accuracy():
    """Test accuracy endpoint"""
    print("[*] Testing accuracy endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/accuracy", timeout=5)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"   Error: {e}")
        return False

def test_text_detection():
    """Test text detection endpoint"""
    print("[*] Testing text detection endpoint...")
    try:
        data = {"text": "This is a test message to detect if it is AI generated"}
        response = requests.post(
            f"{BASE_URL}/detect/text",
            json=data,
            timeout=10,
            headers={"Content-Type": "application/json"}
        )
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"   Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("API Endpoint Testing")
    print("=" * 60)
    
    results = []
    results.append(("Health", test_health()))
    results.append(("Accuracy", test_accuracy()))
    results.append(("Text Detection", test_text_detection()))
    
    print("\n" + "=" * 60)
    print("Summary:")
    for name, passed in results:
        status = "✓" if passed else "✗"
        print(f"  {status} {name}")
    
    if all(r[1] for r in results):
        print("\nAll tests passed!")
        sys.exit(0)
    else:
        print("\nSome tests failed!")
        sys.exit(1)
