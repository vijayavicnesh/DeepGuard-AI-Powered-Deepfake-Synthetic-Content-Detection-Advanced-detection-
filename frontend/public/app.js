const API_BASE_URL = 'http://localhost:8000';

document.addEventListener('DOMContentLoaded', function() {
    const root = document.getElementById('root');
    root.innerHTML = getAppHTML();
    attachEventListeners();
    setTimeout(loadAccuracy, 500);
});

function getAppHTML() {
    return `
<div class="container">
<header>
<div class="header-content">
<h1>🔐 DeepGuard</h1>
<p class="tagline">AI-Powered Deepfake & Synthetic Content Detection</p>
<p class="subtitle">Advanced detection across Images, Videos, Audio & Text</p>
</div>
</header>

<div class="info-banner">
<div class="info-item">
<div class="info-icon">🎯</div>
<div class="info-text">
<h4>Smart Detection</h4>
<p>Using advanced Vision LLM technology for accurate analysis</p>
</div>
</div>
<div class="info-item">
<div class="info-icon">⚡</div>
<div class="info-text">
<h4>Multi-Type Support</h4>
<p>Detect deepfakes in images, videos, audio, and text content</p>
</div>
</div>
<div class="info-item">
<div class="info-icon">🛡️</div>
<div class="info-text">
<h4>Enterprise Ready</h4>
<p>Perfect for content verification and authenticity checking</p>
</div>
</div>
</div>

<div class="main-content">

<div class="left-column">
<div class="detector-section">
<div class="section-header">
<h2>📸 Image Detection</h2>
<p class="section-desc">Upload an image to detect if it's AI-generated or authentic</p>
</div>
<div class="upload-area" id="imageUploadArea" style="cursor:pointer;">
<div class="upload-icon">🖼️</div>
<div class="upload-text">Drag or click to upload</div>
<div class="upload-hint">JPG, PNG, BMP (max 50MB)</div>
<input type="file" id="imageInput" accept="image/*" style="display:none;">
</div>
<div id="imageLoading" style="display:none;" class="loading"><div class="spinner"></div> Analyzing Image...</div>
<div id="imageError" style="display:none;" class="error-message"></div>
</div>

<div class="detector-section">
<div class="section-header">
<h2>🎬 Video Detection</h2>
<p class="section-desc">Scan video frames for deepfake indicators and face manipulation</p>
</div>
<div class="upload-area" id="videoUploadArea" style="cursor:pointer;">
<div class="upload-icon">🎥</div>
<div class="upload-text">Drag or click to upload</div>
<div class="upload-hint">MP4, AVI, MOV, MKV (max 100MB)</div>
<input type="file" id="videoInput" accept="video/*" style="display:none;">
</div>
<div id="videoLoading" style="display:none;" class="loading"><div class="spinner"></div> Processing Video...</div>
<div id="videoError" style="display:none;" class="error-message"></div>
</div>
</div>

<div class="right-column">
<div class="detector-section">
<div class="section-header">
<h2>🔊 Audio Detection</h2>
<p class="section-desc">Identify voice synthesis and audio manipulation techniques</p>
</div>
<div class="upload-area" id="audioUploadArea" style="cursor:pointer;">
<div class="upload-icon">🎵</div>
<div class="upload-text">Drag or click to upload</div>
<div class="upload-hint">MP3, WAV, FLAC, OGG (max 50MB)</div>
<input type="file" id="audioInput" accept="audio/*" style="display:none;">
</div>
<div id="audioLoading" style="display:none;" class="loading"><div class="spinner"></div> Analyzing Audio...</div>
<div id="audioError" style="display:none;" class="error-message"></div>
</div>

<div class="detector-section">
<div class="section-header">
<h2>📝 Text Detection</h2>
<p class="section-desc">Analyze text for AI-generated or synthetic patterns</p>
</div>
<div class="input-group">
<label>Enter Text to Analyze:</label>
<textarea id="textInput" placeholder="Paste text here to check for AI generation or synthetic patterns..."></textarea>
</div>
<button id="detectTextBtn">🔍 Analyze Text</button>
<div id="textLoading" style="display:none;" class="loading"><div class="spinner"></div> Analyzing Text...</div>
<div id="textError" style="display:none;" class="error-message"></div>
</div>
</div>
</div>

<div class="how-it-works">
<h2>⚙️ How DeepGuard Works</h2>
<div class="how-it-works-grid">
<div class="how-card">
<div class="how-number">1</div>
<h3>Upload Content</h3>
<p>Choose an image, video, audio file, or paste text for analysis</p>
</div>
<div class="how-card">
<div class="how-number">2</div>
<h3>AI Analysis</h3>
<p>Our advanced algorithms analyze artifacts, patterns & inconsistencies</p>
</div>
<div class="how-card">
<div class="how-number">3</div>
<h3>Get Results</h3>
<p>Receive detailed detection scores with confidence levels</p>
</div>
<div class="how-card">
<div class="how-number">4</div>
<h3>Track History</h3>
<p>Monitor accuracy metrics and detection statistics in real-time</p>
</div>
</div>
</div>

<div class="features-section">
<h2>✨ Key Features</h2>
<div class="features-grid">
<div class="feature-card">
<div class="feature-icon">🧠</div>
<h3>Advanced AI Model</h3>
<p>Built on Vision LLM technology with multi-factor detection algorithms. Analyzes frequency patterns, compression artifacts, face consistency, and edge anomalies.</p>
</div>
<div class="feature-card">
<div class="feature-icon">📊</div>
<h3>Real-Time Analytics</h3>
<p>Instant detection results with confidence scores. Visual score bars show deepfake probability from 0-100% for easy interpretation.</p>
</div>
<div class="feature-card">
<div class="feature-icon">🎯</div>
<h3>Multi-Type Detection</h3>
<p>Supports 4 different media types: Images, Videos, Audio files, and Text content. One platform for all your verification needs.</p>
</div>
<div class="feature-card">
<div class="feature-icon">🔬</div>
<h3>Detailed Analysis</h3>
<p>Get comprehensive reports including deepfake score, confidence level, mfcc variance, spectral variance, and consistency metrics.</p>
</div>
<div class="feature-card">
<div class="feature-icon">📈</div>
<h3>Accuracy Tracking</h3>
<p>Monitor model performance with real-time accuracy statistics. Track detection history and false positive/negative rates.</p>
</div>
<div class="feature-card">
<div class="feature-icon">🚀</div>
<h3>Enterprise Grade</h3>
<p>Designed for organizations needing robust content verification. Perfect for media companies, news agencies, and security teams.</p>
</div>
</div>
</div>

<div class="results-and-stats">
<h2>📊 Detection Results & Accuracy Metrics</h2>
<div class="results-section" id="resultsContainer">
<div class="empty-state">
<div class="empty-icon">📭</div>
<p>No analysis results yet. Start by uploading content to detect deepfakes.</p>
</div>
</div>
<div class="accuracy-section" id="accuracySection" style="display:none;">
<h3>📈 Model Performance Metrics</h3>
<div class="accuracy-grid">
<div class="accuracy-card">
<div class="accuracy-value" id="overallAccuracy">0%</div>
<div class="accuracy-label">Overall Accuracy</div>
</div>
<div class="accuracy-card">
<div class="accuracy-value" id="realAccuracy">0%</div>
<div class="accuracy-label">Real Detection Precision</div>
</div>
<div class="accuracy-card">
<div class="accuracy-value" id="fakeAccuracy">0%</div>
<div class="accuracy-label">Deepfake Detection Precision</div>
</div>
<div class="accuracy-card">
<div class="accuracy-value" id="totalDetections">0</div>
<div class="accuracy-label">Total Analyses Completed</div>
</div>
</div>
</div>
</div>

<div class="technology-section">
<h2>🔬 Technology & Detection Methods</h2>
<div class="tech-grid">
<div class="tech-card">
<h3>Frequency Domain Analysis</h3>
<p>FFT-based analysis detects artificial compression patterns and frequency anomalies typical of AI-generated content</p>
</div>
<div class="tech-card">
<h3>Face Consistency Checks</h3>
<p>Evaluates edge patterns, lighting consistency, and facial feature alignment to identify manipulated faces</p>
</div>
<div class="tech-card">
<h3>Artifact Detection</h3>
<p>Identifies compression artifacts, blending edges, and unnatural color distributions common in deepfakes</p>
</div>
<div class="tech-card">
<h3>Audio Feature Analysis</h3>
<p>MFCC and spectral analysis reveal voice synthesis patterns and unnatural audio characteristics</p>
</div>
<div class="tech-card">
<h3>Text Pattern Recognition</h3>
<p>Analyzes word uniqueness, punctuation patterns, and sentence structure to identify AI-generated text</p>
</div>
<div class="tech-card">
<h3>Confidence Scoring</h3>
<p>Multi-factor scoring system provides reliable confidence levels for each detection</p>
</div>
</div>
</div>

</div>
    `;
}

function attachEventListeners() {
    // Image
    const imageArea = document.getElementById('imageUploadArea');
    const imageInput = document.getElementById('imageInput');
    if (imageArea && imageInput) {
        imageArea.onclick = () => imageInput.click();
        imageInput.onchange = (e) => { if (e.target.files[0]) detectImage(e.target.files[0]); };
        imageArea.ondragover = (e) => { e.preventDefault(); imageArea.classList.add('dragover'); };
        imageArea.ondragleave = () => imageArea.classList.remove('dragover');
        imageArea.ondrop = (e) => { e.preventDefault(); imageArea.classList.remove('dragover'); if (e.dataTransfer.files[0]) detectImage(e.dataTransfer.files[0]); };
    }
    
    // Video
    const videoArea = document.getElementById('videoUploadArea');
    const videoInput = document.getElementById('videoInput');
    if (videoArea && videoInput) {
        videoArea.onclick = () => videoInput.click();
        videoInput.onchange = (e) => { if (e.target.files[0]) detectVideo(e.target.files[0]); };
        videoArea.ondragover = (e) => { e.preventDefault(); videoArea.classList.add('dragover'); };
        videoArea.ondragleave = () => videoArea.classList.remove('dragover');
        videoArea.ondrop = (e) => { e.preventDefault(); videoArea.classList.remove('dragover'); if (e.dataTransfer.files[0]) detectVideo(e.dataTransfer.files[0]); };
    }
    
    // Audio
    const audioArea = document.getElementById('audioUploadArea');
    const audioInput = document.getElementById('audioInput');
    if (audioArea && audioInput) {
        audioArea.onclick = () => audioInput.click();
        audioInput.onchange = (e) => { if (e.target.files[0]) detectAudio(e.target.files[0]); };
        audioArea.ondragover = (e) => { e.preventDefault(); audioArea.classList.add('dragover'); };
        audioArea.ondragleave = () => audioArea.classList.remove('dragover');
        audioArea.ondrop = (e) => { e.preventDefault(); audioArea.classList.remove('dragover'); if (e.dataTransfer.files[0]) detectAudio(e.dataTransfer.files[0]); };
    }
    
    // Text
    const textBtn = document.getElementById('detectTextBtn');
    if (textBtn) {
        textBtn.onclick = detectText;
    }
}

function detectImage(file) {
    const formData = new FormData();
    formData.append('file', file);
    document.getElementById('imageLoading').style.display = 'flex';
    document.getElementById('imageError').style.display = 'none';
    
    console.log('Sending image detection request to:', API_BASE_URL + '/detect/image');
    
    fetch(API_BASE_URL + '/detect/image', { method: 'POST', body: formData })
        .then(r => {
            console.log('Response status:', r.status);
            if (!r.ok) throw new Error('HTTP ' + r.status + ': ' + r.statusText);
            return r.json();
        })
        .then(result => { 
            if (result.error) throw new Error(result.error);
            displayResult(result); 
            loadAccuracy(); 
        })
        .catch(e => { 
            console.error('Image error:', e);
            let errorMsg = e.message;
            if (errorMsg.includes('Failed to fetch')) {
                errorMsg = 'Cannot connect to backend server. Is it running on ' + API_BASE_URL + '?';
            }
            document.getElementById('imageError').textContent = '❌ Error: ' + errorMsg; 
            document.getElementById('imageError').style.display = 'block'; 
        })
        .finally(() => { document.getElementById('imageLoading').style.display = 'none'; });
}

function detectVideo(file) {
    const formData = new FormData();
    formData.append('file', file);
    document.getElementById('videoLoading').style.display = 'flex';
    document.getElementById('videoError').style.display = 'none';
    
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 300000);
    
    fetch(API_BASE_URL + '/detect/video', { method: 'POST', body: formData, signal: controller.signal })
        .then(r => {
            clearTimeout(timeoutId);
            if (!r.ok) throw new Error('HTTP ' + r.status + ': ' + r.statusText);
            return r.json();
        })
        .then(result => { 
            if (result.error) throw new Error(result.error);
            displayResult(result); 
            loadAccuracy(); 
        })
        .catch(e => { 
            clearTimeout(timeoutId);
            console.error('Video error:', e);
            const errorMsg = e.name === 'AbortError' ? 'Request timeout (video too long)' : e.message;
            document.getElementById('videoError').textContent = '❌ Error: ' + errorMsg; 
            document.getElementById('videoError').style.display = 'block'; 
        })
        .finally(() => { document.getElementById('videoLoading').style.display = 'none'; });
}

function detectAudio(file) {
    const formData = new FormData();
    formData.append('file', file);
    document.getElementById('audioLoading').style.display = 'flex';
    document.getElementById('audioError').style.display = 'none';
    
    fetch(API_BASE_URL + '/detect/audio', { method: 'POST', body: formData })
        .then(r => {
            if (!r.ok) throw new Error('HTTP ' + r.status + ': ' + r.statusText);
            return r.json();
        })
        .then(result => { 
            if (result.error) throw new Error(result.error);
            displayResult(result); 
            loadAccuracy(); 
        })
        .catch(e => { 
            console.error('Audio error:', e);
            document.getElementById('audioError').textContent = '❌ Error: ' + e.message; 
            document.getElementById('audioError').style.display = 'block'; 
        })
        .finally(() => { document.getElementById('audioLoading').style.display = 'none'; });
}

function detectText() {
    const text = document.getElementById('textInput').value.trim();
    if (!text) {
        document.getElementById('textError').textContent = '⚠️ Please enter text to analyze';
        document.getElementById('textError').style.display = 'block';
        return;
    }
    document.getElementById('textLoading').style.display = 'flex';
    document.getElementById('textError').style.display = 'none';
    
    fetch(API_BASE_URL + '/detect/text', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: text })
    })
        .then(r => {
            if (!r.ok) throw new Error('HTTP ' + r.status + ': ' + r.statusText);
            return r.json();
        })
        .then(result => { 
            if (result.error) throw new Error(result.error);
            displayResult(result); 
            document.getElementById('textInput').value = ''; 
            loadAccuracy(); 
        })
        .catch(e => { 
            console.error('Text error:', e);
            document.getElementById('textError').textContent = '❌ Error: ' + e.message; 
            document.getElementById('textError').style.display = 'block'; 
        })
        .finally(() => { document.getElementById('textLoading').style.display = 'none'; });
}

function displayResult(result) {
    const container = document.getElementById('resultsContainer');
    
    // Remove empty state if it exists
    const emptyState = container.querySelector('.empty-state');
    if (emptyState) emptyState.remove();
    
    const isFake = result.is_deepfake;
    const type = result.type || 'unknown';
    const emoji = isFake ? '⚠️' : '✅';
    const statusText = isFake ? 'DEEPFAKE DETECTED' : 'AUTHENTIC CONTENT';
    
    let html = '<div class="result-card ' + (isFake ? 'deepfake' : 'real') + '">';
    html += '<div class="result-header"><div class="result-title">' + emoji + ' ' + statusText + '</div>';
    html += '<span class="result-type ' + type + '">' + type.toUpperCase() + '</span></div>';
    html += '<div class="result-badge ' + (isFake ? 'deepfake' : 'real') + '">' + result.result + '</div>';
    html += '<div class="score-bar"><div class="score-fill" style="width:' + (result.deepfake_score * 100) + '%"></div></div>';
    html += '<div class="result-details">';
    html += '<div class="detail-item"><span class="detail-label">Deepfake Score</span><span class="detail-value">' + result.deepfake_score.toFixed(4) + '</span></div>';
    html += '<div class="detail-item"><span class="detail-label">Confidence Level</span><span class="detail-value">' + (result.confidence * 100).toFixed(2) + '%</span></div>';
    if (result.word_count) html += '<div class="detail-item"><span class="detail-label">Word Count</span><span class="detail-value">' + result.word_count + '</span></div>';
    if (result.consistency) html += '<div class="detail-item"><span class="detail-label">Consistency</span><span class="detail-value">' + (result.consistency * 100).toFixed(2) + '%</span></div>';
    html += '</div></div>';
    
    container.innerHTML = html + container.innerHTML;
}

function loadAccuracy() {
    console.log('Loading accuracy from:', API_BASE_URL + '/accuracy');
    fetch(API_BASE_URL + '/accuracy')
        .then(r => {
            if (!r.ok) throw new Error('HTTP ' + r.status + ': ' + r.statusText);
            return r.json();
        })
        .then(d => {
            document.getElementById('overallAccuracy').textContent = (d.overall_accuracy * 100).toFixed(2) + '%';
            document.getElementById('realAccuracy').textContent = (d.real_accuracy * 100).toFixed(2) + '%';
            document.getElementById('fakeAccuracy').textContent = (d.fake_accuracy * 100).toFixed(2) + '%';
            document.getElementById('totalDetections').textContent = d.total_detections;
            if (d.total_detections > 0) document.getElementById('accuracySection').style.display = 'block';
        })
        .catch(e => console.log('Accuracy load error:', e));
}
