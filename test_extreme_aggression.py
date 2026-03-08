#!/usr/bin/env python3
"""
EXTREME AGGRESSION TEST - Verify ultra-aggressive deepfake detection
"""

import requests
import json
from PIL import Image
import numpy as np
import time
import tempfile
import os

# Give app time to initialize
time.sleep(3)

API_URL = 'http://localhost:8000'

print('\n' + '='*80)
print('EXTREME AGGRESSION DEEPFAKE DETECTION TEST')
print('='*80)
print('Testing if AI logo deepfakes are NOW properly detected as DEEPFAKE')
print('='*80)

# Test 1: Health Check
print('\n[1] HEALTH CHECK')
try:
    r = requests.get(f'{API_URL}/health', timeout=5)
    print(f'✓ Backend responding: {r.status_code}')
except Exception as e:
    print(f'✗ Backend error: {e}')
    exit(1)

# Test 2: Create AI Logo Deepfake Simulation
print('\n[2] Creating AI Logo Deepfake Test Image')
print('   Characteristics: Very smooth, uniform colors, low frequency')

uniform_arr = np.ones((256, 256, 3), dtype=np.uint8) * 120
# Add AI logo-like pattern
uniform_arr[60:100, 60:100] = [100, 150, 255]  # Blue square
uniform_arr[80:90, 60:100] = [255, 100, 100]   # Red line
# Make extremely smooth (AI characteristic)
for _ in range(5):
    uniform_arr[40:130, 40:130] = np.median(uniform_arr[40:130, 40:130])

ai_img = Image.fromarray(uniform_arr, 'RGB')
temp_dir = tempfile.gettempdir()
ai_path = os.path.join(temp_dir, 'ai_logo_test.jpg')
ai_img.save(ai_path)
print(f'✓ Test image created')

# Test 3: Detect AI Deepfake
print('\n[3] DETECTING AI LOGO DEEPFAKE')
print('-' * 80)

try:
    with open(ai_path, 'rb') as f:
        r = requests.post(f'{API_URL}/detect/image', files={'file': f}, timeout=10)
    
    result = r.json()
    
    # Display results
    print(f'Detection Result: {result.get("result", "ERROR")}')
    score = result.get('deepfake_score', 0)
    print(f'Deepfake Score:   {score:.4f}')
    print(f'Is Deepfake:      {result.get("is_deepfake", False)}')
    print(f'Confidence:       {result.get("confidence", 0):.4f}')
    
    print('-' * 80)
    
    # Analysis
    if score > 0.5:
        print('✓ SUCCESS! AI logo detected as DEEPFAKE (score > 0.50)')
        print(f'  Expected: 0.60-0.99, Got: {score:.4f}')
    elif score > 0.25:
        print('⚠ BORDERLINE - Score between 0.25-0.50')
        print(f'  Threshold is 0.25, but score is only {score:.4f}')
        print('  Recommendation: Even individual factors need to be more aggressive')
    else:
        print('✗ FAILED! AI logo STILL marked as REAL')
        print(f'  Score {score:.4f} is below threshold 0.25')
        print('  The extreme aggression tuning did not work!')
        
except Exception as e:
    print(f'✗ Detection error: {e}')
    import traceback
    traceback.print_exc()

# Test 4: Real Image (Sanity Check)
print('\n[4] SANITY CHECK - Real Image Detection')
print('-' * 80)

real_arr = np.random.randint(50, 200, (256, 256, 3), dtype=np.uint8)
real_arr[50:120, 50:120] = np.random.randint(100, 150, (70, 70, 3))
real_arr[150:220, 150:220] = np.random.randint(160, 190, (70, 70, 3))

real_img = Image.fromarray(real_arr, 'RGB')
real_path = os.path.join(temp_dir, 'real_test.jpg')
real_img.save(real_path)

try:
    with open(real_path, 'rb') as f:
        r = requests.post(f'{API_URL}/detect/image', files={'file': f}, timeout=10)
    
    result = r.json()
    score = result.get('deepfake_score', 0)
    
    print(f'Detection Result: {result.get("result", "ERROR")}')
    print(f'Deepfake Score:   {score:.4f}')
    
    if score < 0.25:
        print('✓ PASS - Real image still detected correctly as REAL')
    else:
        print(f'⚠ WARNING - Real image score {score:.4f} >= threshold 0.25')
        print('           May be too aggressive, causing false positives')
        
except Exception as e:
    print(f'✗ Error: {e}')

print('\n' + '='*80)
print('TEST COMPLETE')
print('='*80)
print('\nSUMMARY:')
print('  New Threshold: 0.25 (EXTREMELY LOW - maximum aggression)')
print('  New Weights: Frequency(35%), Edge(30%), Others reduced')
print('  New Detection Thresholds: All detection methods more sensitive')
print('  Expected AI Score: 0.60-0.99 → DEEPFAKE')
print('  Expected Real Score: 0.10-0.25 → REAL')
print('='*80 + '\n')
