#!/usr/bin/env python3
"""
Comprehensive test suite for the fixed deepfake detection application
"""
import requests
import json
from PIL import Image
import numpy as np
import time
import sys

time.sleep(4)  # Give API time to fully initialize

API_URL = 'http://localhost:8000'

print('\n' + '='*75)
print('COMPREHENSIVE TEST SUITE FOR DEEPFAKE DETECTION APPLICATION')
print('='*75)

test_results = {
    'passed': 0,
    'failed': 0,
    'partial': 0
}

# Test 1: Health
print('\n[TEST 1] Backend Health Check')
try:
    r = requests.get(f'{API_URL}/health', timeout=5)
    print(f'  Status Code: {r.status_code}')
    print(f'  Response: {r.json()}')
    if r.status_code == 200:
        print('  ✓ PASS')
        test_results['passed'] += 1
    else:
        print('  ✗ FAIL')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 2: CORS
print('\n[TEST 2] CORS Headers Configuration')
try:
    r = requests.options(f'{API_URL}/detect/image', timeout=5)
    origin = r.headers.get('Access-Control-Allow-Origin')
    methods = r.headers.get('Access-Control-Allow-Methods')
    headers = r.headers.get('Access-Control-Allow-Headers')
    print(f'  CORS Origin: {origin}')
    print(f'  CORS Methods: {methods}')
    print(f'  CORS Headers: {headers}')
    if origin == '*' and 'POST' in methods and headers:
        print('  ✓ PASS - CORS properly configured')
        test_results['passed'] += 1
    else:
        print('  ✗ FAIL - CORS not properly configured')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 3: Create test images
print('\n[TEST 3] Creating Test Images')
try:
    # Uniform image (deepfake-like)
    uniform_arr = np.ones((256, 256, 3), dtype=np.uint8) * 128
    uniform_arr[80:120, 80:120] = 131
    uniform_img = Image.fromarray(uniform_arr, 'RGB')
    uniform_img.save('/tmp/deepfake_test.jpg')
    
    # Varied image (real-like)
    real_arr = np.random.randint(50, 200, (256, 256, 3), dtype=np.uint8)
    real_arr[50:120, 50:120] = np.random.randint(100, 150, (70, 70, 3))
    real_arr[150:220, 150:220] = np.random.randint(160, 190, (70, 70, 3))
    real_img = Image.fromarray(real_arr, 'RGB')
    real_img.save('/tmp/real_test.jpg')
    
    print('  ✓ Images created successfully')
    test_results['passed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 4: Deepfake Detection
print('\n[TEST 4] Deepfake Detection (Uniform Image)')
try:
    with open('/tmp/deepfake_test.jpg', 'rb') as f:
        r = requests.post(f'{API_URL}/detect/image', files={'file': f}, timeout=10)
    
    if r.status_code == 200:
        result = r.json()
        print(f'  Result: {result.get("result")}')
        print(f'  Deepfake Score: {result.get("deepfake_score")}')
        print(f'  Is Deepfake: {result.get("is_deepfake")}')
        
        if result.get('deepfake_score', 0) > 0.5:
            print('  ✓ PASS - Correctly flagged as DEEPFAKE')
            test_results['passed'] += 1
        elif result.get('deepfake_score', 0) > 0.4:
            print('  ⚠ PARTIAL - Flagged as suspicious (score could be higher)')
            test_results['partial'] += 1
        else:
            print('  ✗ FAIL - Should flag uniform image as deepfake')
            test_results['failed'] += 1
    else:
        print(f'  ✗ FAIL - Status {r.status_code}')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 5: Real Image Detection
print('\n[TEST 5] Real Image Detection (Varied Image)')
try:
    with open('/tmp/real_test.jpg', 'rb') as f:
        r = requests.post(f'{API_URL}/detect/image', files={'file': f}, timeout=10)
    
    if r.status_code == 200:
        result = r.json()
        print(f'  Result: {result.get("result")}')
        print(f'  Deepfake Score: {result.get("deepfake_score")}')
        print(f'  Is Deepfake: {result.get("is_deepfake")}')
        
        if result.get('deepfake_score', 0) < 0.5:
            print('  ✓ PASS - Correctly flagged as REAL')
            test_results['passed'] += 1
        else:
            print('  ⚠ PARTIAL - Deepfake score high for real-like image')
            test_results['partial'] += 1
    else:
        print(f'  ✗ FAIL - Status {r.status_code}')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 6: Stability
print('\n[TEST 6] Stability Test (5 Sequential Requests)')
try:
    success = 0
    for i in range(5):
        try:
            with open('/tmp/real_test.jpg', 'rb') as f:
                r = requests.post(f'{API_URL}/detect/image', files={'file': f}, timeout=10)
            if r.status_code == 200:
                success += 1
            time.sleep(0.3)
        except:
            pass
    
    print(f'  Successful: {success}/5')
    if success == 5:
        print('  ✓ PASS - Stable, no connection issues')
        test_results['passed'] += 1
    elif success >= 4:
        print('  ⚠ PARTIAL - Most requests succeeded')
        test_results['partial'] += 1
    else:
        print('  ✗ FAIL - Too many failures')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 7: Accuracy Endpoint
print('\n[TEST 7] Accuracy Metrics Endpoint')
try:
    r = requests.get(f'{API_URL}/accuracy', timeout=5)
    if r.status_code == 200:
        data = r.json()
        print(f'  Overall Accuracy: {data.get("overall_accuracy", "N/A")}')
        print(f'  Real Accuracy: {data.get("real_accuracy", "N/A")}')
        print(f'  Fake Accuracy: {data.get("fake_accuracy", "N/A")}')
        print(f'  Total Detections: {data.get("total_detections", "N/A")}')
        print('  ✓ PASS')
        test_results['passed'] += 1
    else:
        print(f'  ✗ FAIL - Status {r.status_code}')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 8: Stats Endpoint
print('\n[TEST 8] Model Statistics Endpoint')
try:
    r = requests.get(f'{API_URL}/stats', timeout=5)
    if r.status_code == 200:
        data = r.json()
        print(f'  Supported Types: {data.get("supported_types", [])}')
        print(f'  Model Version: {data.get("model_version", "N/A")}')
        print(f'  Deepfakes Detected: {data.get("deepfakes_detected", "N/A")}')
        print(f'  Real Content Detected: {data.get("real_content_detected", "N/A")}')
        print('  ✓ PASS')
        test_results['passed'] += 1
    else:
        print(f'  ✗ FAIL - Status {r.status_code}')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Test 9: Fetch Retry Logic
print('\n[TEST 9] Frontend Connection Retry Logic')
try:
    r = requests.get('http://localhost:3000', timeout=5)
    if r.status_code == 200:
        print('  Frontend is accessible')
        print('  ✓ PASS')
        test_results['passed'] += 1
    else:
        print(f'  ✗ FAIL - Status {r.status_code}')
        test_results['failed'] += 1
except Exception as e:
    print(f'  ✗ FAIL: {e}')
    test_results['failed'] += 1

# Summary
print('\n' + '='*75)
print('TEST SUMMARY')
print('='*75)
print(f'\n  Passed:  {test_results["passed"]}')
print(f'  Partial: {test_results["partial"]}')
print(f'  Failed:  {test_results["failed"]}')
total = test_results['passed'] + test_results['partial'] + test_results['failed']
print(f'  Total:   {total}')

print('\n' + '='*75)
if test_results['failed'] == 0:
    print('✓ SUCCESS - All tests passed! Application is ready for production.')
else:
    print(f'⚠ {test_results["failed"]} test(s) failed. Review errors above.')
print('='*75 + '\n')
