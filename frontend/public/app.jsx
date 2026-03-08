const API_BASE_URL = 'http://localhost:8000';

// Helper function for retry logic
const fetchWithRetry = async (url, options = {}, retries = 3) => {
    for (let i = 0; i < retries; i++) {
        try {
            const response = await fetch(url, options);
            if (!response.ok && response.status >= 500) {
                throw new Error(`Server error: ${response.status}`);
            }
            return response;
        } catch (error) {
            if (i === retries - 1) throw error;
            await new Promise(resolve => setTimeout(resolve, 1000 * (i + 1)));
        }
    }
};

const ImageDetector = () => {
    const [loading, setLoading] = React.useState(false);
    const [error, setError] = React.useState(null);
    const fileInputRef = React.useRef(null);

    const handleDragOver = (e) => {
        e.preventDefault();
        e.currentTarget.classList.add('dragover');
    };

    const handleDragLeave = (e) => {
        e.currentTarget.classList.remove('dragover');
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.currentTarget.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleImageUpload(files[0]);
        }
    };

    const handleImageUpload = async (file) => {
        if (!file.type.startsWith('image/')) {
            setError('Please select a valid image file');
            return;
        }

        setLoading(true);
        setError(null);

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetchWithRetry(`${API_BASE_URL}/detect/image`, {
                method: 'POST',
                body: formData,
            }, 3);

            if (!response.ok) {
                throw new Error(`Detection failed: ${response.statusText}`);
            }

            const result = await response.json();
            if (result.error) {
                throw new Error(result.error);
            }
            window.dispatchEvent(new CustomEvent('detectionResult', { detail: result }));
            setError(null);
        } catch (err) {
            console.error('Image upload error:', err);
            setError(`Upload failed: ${err.message || 'Unknown error'}`);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="detector-section">
            <h2>Image Detection</h2>
            <div
                className="upload-area"
                onDragOver={handleDragOver}
                onDragLeave={handleDragLeave}
                onDrop={handleDrop}
                onClick={() => fileInputRef.current?.click()}
            >
                <div className="upload-icon">🖼️</div>
                <div className="upload-text">Drag or click to upload</div>
                <div className="upload-hint">JPG, PNG, BMP (max 50MB)</div>
                <input
                    ref={fileInputRef}
                    type="file"
                    accept="image/*"
                    onChange={(e) => e.target.files?.length && handleImageUpload(e.target.files[0])}
                />
            </div>
            {loading && <div className="loading"><div className="spinner"></div>Analyzing image...</div>}
            {error && <div className="error-message">{error}</div>}
        </div>
    );
};

const VideoDetector = () => {
    const [loading, setLoading] = React.useState(false);
    const [error, setError] = React.useState(null);
    const [sampleFrames, setSampleFrames] = React.useState(10);
    const fileInputRef = React.useRef(null);

    const handleVideoUpload = async (file) => {
        if (!file.type.startsWith('video/')) {
            setError('Please select a valid video file');
            return;
        }

        setLoading(true);
        setError(null);

        const formData = new FormData();
        formData.append('file', file);
        formData.append('sample_frames', sampleFrames);

        try {
            const response = await fetch(`${API_BASE_URL}/detect/video?sample_frames=${sampleFrames}`, {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                throw new Error('Detection failed');
            }

            const result = await response.json();
            window.dispatchEvent(new CustomEvent('detectionResult', { detail: result }));
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="detector-section">
            <h2>Video Detection</h2>
            <div className="input-group">
                <label>Sample Frames</label>
                <input
                    type="number"
                    min="5"
                    max="30"
                    value={sampleFrames}
                    onChange={(e) => setSampleFrames(parseInt(e.target.value))}
                />
            </div>
            <div
                className="upload-area"
                onClick={() => fileInputRef.current?.click()}
            >
                <div className="upload-icon">🎥</div>
                <div className="upload-text">Drag or click to upload</div>
                <div className="upload-hint">MP4, AVI, MOV (max 100MB)</div>
                <input
                    ref={fileInputRef}
                    type="file"
                    accept="video/*"
                    onChange={(e) => e.target.files?.length && handleVideoUpload(e.target.files[0])}
                />
            </div>
            {loading && <div className="loading"><div className="spinner"></div>Analyzing video...</div>}
            {error && <div className="error-message">{error}</div>}
        </div>
    );
};

const AudioDetector = () => {
    const [loading, setLoading] = React.useState(false);
    const [error, setError] = React.useState(null);
    const fileInputRef = React.useRef(null);

    const handleAudioUpload = async (file) => {
        if (!file.type.startsWith('audio/')) {
            setError('Please select a valid audio file');
            return;
        }

        setLoading(true);
        setError(null);

        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await fetch(`${API_BASE_URL}/detect/audio`, {
                method: 'POST',
                body: formData,
            });

            if (!response.ok) {
                throw new Error('Detection failed');
            }

            const result = await response.json();
            window.dispatchEvent(new CustomEvent('detectionResult', { detail: result }));
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="detector-section">
            <h2>Audio Detection</h2>
            <div
                className="upload-area"
                onClick={() => fileInputRef.current?.click()}
            >
                <div className="upload-icon">🎙️</div>
                <div className="upload-text">Drag or click to upload</div>
                <div className="upload-hint">MP3, WAV, FLAC, OGG (max 50MB)</div>
                <input
                    ref={fileInputRef}
                    type="file"
                    accept="audio/*"
                    onChange={(e) => e.target.files?.length && handleAudioUpload(e.target.files[0])}
                />
            </div>
            {loading && <div className="loading"><div className="spinner"></div>Analyzing audio...</div>}
            {error && <div className="error-message">{error}</div>}
        </div>
    );
};

const TextDetector = () => {
    const [text, setText] = React.useState('');
    const [loading, setLoading] = React.useState(false);
    const [error, setError] = React.useState(null);

    const handleDetect = async () => {
        if (!text.trim()) {
            setError('Please enter some text');
            return;
        }

        setLoading(true);
        setError(null);

        try {
            const response = await fetch(`${API_BASE_URL}/detect/text`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text }),
            });

            if (!response.ok) {
                throw new Error('Detection failed');
            }

            const result = await response.json();
            window.dispatchEvent(new CustomEvent('detectionResult', { detail: result }));
            setText('');
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="detector-section">
            <h2>Text Detection</h2>
            <div className="input-group">
                <label>Enter Text</label>
                <textarea
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    placeholder="Paste or type the text to analyze..."
                />
            </div>
            <button onClick={handleDetect} disabled={loading || !text.trim()}>
                {loading ? 'Analyzing...' : 'Analyze Text'}
            </button>
            {loading && <div className="loading"><div className="spinner"></div>Processing text...</div>}
            {error && <div className="error-message">{error}</div>}
        </div>
    );
};

const ResultsDisplay = ({ results, accuracy }) => {
    return (
        <div className="detector-section">
            <h2>Results & Accuracy</h2>
            <div className="results-section">
                {results.length === 0 ? (
                    <p style={{ color: '#999', textAlign: 'center' }}>No results yet. Upload content to analyze.</p>
                ) : (
                    <>
                        {results.map((result, idx) => (
                            <div
                                key={idx}
                                className={`result-card ${result.is_deepfake ? 'deepfake' : 'real'}`}
                            >
                                <div className="result-header">
                                    <div className="result-title">
                                        {result.is_deepfake ? '🚨 Deepfake Detected' : '✅ Real Content'}
                                    </div>
                                    <span className={`result-type ${result.type}`}>
                                        {result.type.toUpperCase()}
                                    </span>
                                </div>

                                <div className={`result-badge ${result.is_deepfake ? 'deepfake' : 'real'}`}>
                                    {result.result}
                                </div>

                                <div className="score-bar">
                                    <div
                                        className="score-fill"
                                        style={{ width: `${result.deepfake_score * 100}%` }}
                                    ></div>
                                </div>

                                <div className="result-details">
                                    <div className="detail-item">
                                        <span className="detail-label">Deepfake Score</span>
                                        <span className="detail-value">{result.deepfake_score.toFixed(4)}</span>
                                    </div>
                                    <div className="detail-item">
                                        <span className="detail-label">Confidence</span>
                                        <span className="detail-value">{(result.confidence * 100).toFixed(2)}%</span>
                                    </div>

                                    {result.type === 'video' && (
                                        <>
                                            <div className="detail-item">
                                                <span className="detail-label">Frames Analyzed</span>
                                                <span className="detail-value">{result.frames_analyzed}</span>
                                            </div>
                                            <div className="detail-item">
                                                <span className="detail-label">Consistency</span>
                                                <span className="detail-value">{(result.consistency * 100).toFixed(2)}%</span>
                                            </div>
                                        </>
                                    )}

                                    {result.type === 'audio' && (
                                        <>
                                            <div className="detail-item">
                                                <span className="detail-label">MFCC Variance</span>
                                                <span className="detail-value">{result.mfcc_variance.toFixed(4)}</span>
                                            </div>
                                            <div className="detail-item">
                                                <span className="detail-label">Spectral Variance</span>
                                                <span className="detail-value">{result.spectral_variance.toFixed(4)}</span>
                                            </div>
                                        </>
                                    )}

                                    {result.type === 'text' && (
                                        <>
                                            <div className="detail-item">
                                                <span className="detail-label">Words</span>
                                                <span className="detail-value">{result.word_count}</span>
                                            </div>
                                            <div className="detail-item">
                                                <span className="detail-label">Uniqueness</span>
                                                <span className="detail-value">{(result.uniqueness_ratio * 100).toFixed(2)}%</span>
                                            </div>
                                        </>
                                    )}
                                </div>
                            </div>
                        ))}
                    </>
                )}
            </div>

            {accuracy && (
                <div className="accuracy-section">
                    <h3>📊 Model Accuracy Metrics</h3>
                    <div className="accuracy-grid">
                        <div className="accuracy-card">
                            <div className="accuracy-value">{(accuracy.overall_accuracy * 100).toFixed(2)}%</div>
                            <div className="accuracy-label">Overall Accuracy</div>
                        </div>
                        <div className="accuracy-card">
                            <div className="accuracy-value">{(accuracy.real_accuracy * 100).toFixed(2)}%</div>
                            <div className="accuracy-label">Real Detection</div>
                        </div>
                        <div className="accuracy-card">
                            <div className="accuracy-value">{(accuracy.fake_accuracy * 100).toFixed(2)}%</div>
                            <div className="accuracy-label">Fake Detection</div>
                        </div>
                        <div className="accuracy-card">
                            <div className="accuracy-value">{accuracy.total_detections}</div>
                            <div className="accuracy-label">Total Detections</div>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
};

const App = () => {
    const [results, setResults] = React.useState([]);
    const [accuracy, setAccuracy] = React.useState(null);

    React.useEffect(() => {
        // Fetch initial accuracy
        fetchAccuracy();

        // Listen for detection results
        const handleDetectionResult = (e) => {
            setResults([e.detail, ...results]);
            fetchAccuracy();
        };

        window.addEventListener('detectionResult', handleDetectionResult);
        return () => window.removeEventListener('detectionResult', handleDetectionResult);
    }, []);

    const fetchAccuracy = async () => {
        try {
            const response = await fetch(`${API_BASE_URL}/accuracy`);
            if (response.ok) {
                const data = await response.json();
                setAccuracy(data);
            }
        } catch (err) {
            console.error('Failed to fetch accuracy:', err);
        }
    };

    return (
        <div className="container">
            <header>
                <h1>🔍 Zero-Shot Deepfake Detection</h1>
                <p>Powered by Vision LLM - Detect synthetic content with advanced AI</p>
            </header>

            <div className="main-content">
                <div>
                    <ImageDetector />
                    <VideoDetector />
                </div>
                <div>
                    <AudioDetector />
                    <TextDetector />
                </div>
            </div>

            <ResultsDisplay results={results} accuracy={accuracy} />
        </div>
    );
};

ReactDOM.createRoot(document.getElementById('root')).render(<App />);
