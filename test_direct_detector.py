#!/usr/bin/env python3
"""
DIRECT TEST - Test the detector directly without HTTP
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from models.detector import DeepfakeDetector
from PIL import Image
import numpy as np

print('\n' + '='*80)
print('EXTREME AGGRESSION TEST - DIRECT DETECTOR TEST')
print('='*80)

detector = DeepfakeDetector()

# Test 1: AI Logo Deepfake
print('\n[TEST 1] AI Logo Deepfake Detection')
print('-' * 80)

# Create AI-like image (smooth, uniform colors)
ai_arr = np.ones((256, 256, 3), dtype=np.uint8) * 120
ai_arr[60:100, 60:100] = [100, 150, 255]  # Blue logo square
ai_arr[80:90, 60:100] = [255, 100, 100]   # Red logo line

# Make extremely smooth (AI characteristic)
for _ in range(5):
    center = ai_arr[40:130, 40:130].copy()
    ai_arr[40:130, 40:130] = np.mean(center, axis=(0, 1), keepdims=True).astype(np.uint8)

result = detector.detect_image(ai_arr)

print(f'Detection Result: {result["result"]}')
print(f'Deepfake Score:   {result["deepfake_score"]:.4f}')
print(f'Is Deepfake:      {result["is_deepfake"]}')
print(f'Confidence:       {result["confidence"]:.4f}')

if result['deepfake_score'] > 0.5:
    print('[PASS] SUCCESS! AI logo detected as DEEPFAKE')
elif result['deepfake_score'] > 0.25:
    print('[WARN] BORDERLINE - Above threshold but not confident')
else:
    print(f'[FAIL] FAILED! Score {result["deepfake_score"]:.4f} is below 0.25')

# Test 2: Real Image
print('\n[TEST 2] Real Image Detection (Sanity Check)')
print('-' * 80)

real_arr = np.random.randint(50, 200, (256, 256, 3), dtype=np.uint8)
real_arr[50:120, 50:120] = np.random.randint(100, 150, (70, 70, 3))
real_arr[150:220, 150:220] = np.random.randint(160, 190, (70, 70, 3))

result = detector.detect_image(real_arr)

print(f'Detection Result: {result["result"]}')
print(f'Deepfake Score:   {result["deepfake_score"]:.4f}')
print(f'Is Deepfake:      {result["is_deepfake"]}')

if result['deepfake_score'] < 0.25:
    print('[PASS] PASS - Real image correctly detected')
else:
    print('[WARN] WARNING - Real image score may be too high')

print('\n' + '='*80)
print('SUMMARY:')
print('  New Threshold: 0.25 (EXTREME AGGRESSION)')
print('  Frequency Weight: 35% (max importance for AI detection)')
print('  Edge Weight: 30% (catches smooth AI edges)')
print('  Expected AI Score: 0.60-0.99')
print('  Expected Real Score: 0.10-0.25')
print('='*80 + '\n')
