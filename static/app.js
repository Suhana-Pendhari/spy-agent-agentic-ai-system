// SPY-AGENT Frontend JavaScript

const API_BASE = 'http://127.0.0.1:5000/api';

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeUpload();
    checkSystemStatus();
    loadMemoryStats();
    
    // Refresh memory stats every 30 seconds
    setInterval(loadMemoryStats, 30000);
});

// System Status Check
async function checkSystemStatus() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        const data = await response.json();
        const statusBadge = document.getElementById('systemStatus');
        if (data.status === 'online') {
            statusBadge.textContent = '● Online';
            statusBadge.classList.add('online');
        }
    } catch (error) {
        console.error('Status check failed:', error);
        document.getElementById('systemStatus').textContent = '● Offline';
    }
}

// Initialize Upload
function initializeUpload() {
    const videoInput = document.getElementById('videoInput');
    const uploadArea = document.getElementById('uploadArea');
    
    videoInput.addEventListener('change', handleFileSelect);
    
    // Drag and drop
    uploadArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#6366f1';
        uploadArea.style.background = 'rgba(99, 102, 241, 0.1)';
    });
    
    uploadArea.addEventListener('dragleave', () => {
        uploadArea.style.borderColor = '';
        uploadArea.style.background = '';
    });
    
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '';
        uploadArea.style.background = '';
        
        const files = e.dataTransfer.files;
        if (files.length > 0 && files[0].type.startsWith('video/')) {
            handleFile(files[0]);
        }
    });
    
    uploadArea.addEventListener('click', (e) => {
        // Only trigger if clicking directly on upload area, not on button
        if (e.target === uploadArea || e.target.closest('.upload-content')) {
            videoInput.click();
        }
    });
}

function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file) {
        handleFile(file);
    }
}

async function handleFile(file) {
    // Validate file
    const maxSize = 500 * 1024 * 1024; // 500MB
    if (file.size > maxSize) {
        alert('File size exceeds 500MB limit');
        return;
    }
    
    // Show progress
    const uploadProgress = document.getElementById('uploadProgress');
    const progressFill = document.getElementById('progressFill');
    const progressText = document.getElementById('progressText');
    
    uploadProgress.style.display = 'block';
    progressFill.style.width = '0%';
    progressText.textContent = 'Uploading video...';
    
    // Create form data
    const formData = new FormData();
    formData.append('video', file);
    
    try {
        // Simulate upload progress
        const progressInterval = setInterval(() => {
            const current = parseInt(progressFill.style.width) || 0;
            if (current < 90) {
                progressFill.style.width = (current + 10) + '%';
            }
        }, 200);
        
        // Upload and analyze
        const response = await fetch(`${API_BASE}/upload`, {
            method: 'POST',
            body: formData
        });
        
        clearInterval(progressInterval);
        progressFill.style.width = '100%';
        progressText.textContent = 'Analyzing video...';
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Upload failed');
        }
        
        const result = await response.json();
        
        // Hide progress
        setTimeout(() => {
            uploadProgress.style.display = 'none';
        }, 500);
        
        // Display results
        displayResults(result);
        
        // Update memory
        loadMemoryStats();
        
    } catch (error) {
        console.error('Upload error:', error);
        alert('Error: ' + error.message);
        uploadProgress.style.display = 'none';
    }
}

// Display Results
function displayResults(result) {
    const resultsContainer = document.getElementById('resultsContainer');
    resultsContainer.style.display = 'block';
    
    // Scroll to results
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    // Display detection result
    displayDetectionResult(result.decision, result.detection);
    
    // Display agent analysis
    displayAgentAnalysis(result.detection);
    
    // Display insights
    displayInsights(result.insights);
    
    // Display compression info
    displayCompressionInfo(result.video_info, result.detection);
    
    // Display actions
    displayActions(result.decision, result.actions);
}

function displayDetectionResult(decision, detection) {
    const resultValue = document.getElementById('resultValue');
    const confidenceFill = document.getElementById('confidenceFill');
    const confidenceText = document.getElementById('confidenceText');
    const riskBadge = document.getElementById('riskBadge');
    
    // Classification
    resultValue.textContent = decision.classification;
    resultValue.className = 'result-value ' + decision.classification.toLowerCase();
    
    // Confidence
    const confidence = decision.confidence * 100;
    confidenceFill.style.width = confidence + '%';
    confidenceText.textContent = confidence.toFixed(1) + '%';
    
    // Risk level
    riskBadge.textContent = decision.risk_level;
    riskBadge.className = 'risk-badge ' + decision.risk_level.toLowerCase();
}

function displayAgentAnalysis(detection) {
    const analysisGrid = document.getElementById('analysisGrid');
    
    const analyses = [
        { name: 'Face Consistency', score: detection.face_consistency },
        { name: 'Eye Blink Rate', score: detection.eye_blink_rate },
        { name: 'Lip Sync Score', score: detection.lip_sync_score },
        { name: 'Frame Consistency', score: detection.frame_consistency },
        { name: 'Temporal Consistency', score: detection.temporal_consistency },
        { name: 'Anomaly Score', score: 1 - detection.anomaly_score }
    ];
    
    analysisGrid.innerHTML = analyses.map(analysis => `
        <div class="analysis-item">
            <h3>${analysis.name}</h3>
            <div class="score">${(analysis.score * 100).toFixed(1)}%</div>
        </div>
    `).join('');
}

function displayInsights(insights) {
    const insightsContainer = document.getElementById('insightsContainer');
    
    const insightItems = [
        { key: 'eye_blink_analysis', title: 'Eye Blink Analysis' },
        { key: 'lip_sync_analysis', title: 'Lip Sync Analysis' },
        { key: 'frame_consistency_analysis', title: 'Frame Consistency' },
        { key: 'face_analysis', title: 'Face Consistency' },
        { key: 'compression_analysis', title: 'Compression Analysis' },
        { key: 'temporal_analysis', title: 'Temporal Analysis' }
    ];
    
    insightsContainer.innerHTML = insightItems.map(item => {
        const insight = insights[item.key];
        const statusClass = insight.status.toLowerCase().includes('normal') || 
                           insight.status.toLowerCase().includes('synchronized') ||
                           insight.status.toLowerCase().includes('consistent') ||
                           insight.status.toLowerCase().includes('low') ? 'normal' : 'anomaly';
        
        return `
            <div class="insight-item">
                <h3>
                    ${item.title}
                    <span class="insight-status ${statusClass}">${insight.status}</span>
                </h3>
                <p>${insight.explanation}</p>
            </div>
        `;
    }).join('');
}

function displayCompressionInfo(videoInfo, detection) {
    const compressionInfo = document.getElementById('compressionInfo');
    
    const resolution = `${videoInfo.width} × ${videoInfo.height}`;
    const fps = videoInfo.fps.toFixed(2);
    const duration = videoInfo.duration.toFixed(2);
    const compressionScore = (detection.compression_artifacts * 100).toFixed(1);
    
    compressionInfo.innerHTML = `
        <div class="compression-item">
            <label>Resolution</label>
            <value>${resolution}</value>
        </div>
        <div class="compression-item">
            <label>Frame Rate</label>
            <value>${fps} FPS</value>
        </div>
        <div class="compression-item">
            <label>Duration</label>
            <value>${duration}s</value>
        </div>
        <div class="compression-item">
            <label>Compression Artifacts</label>
            <value>${compressionScore}%</value>
        </div>
    `;
}

function displayActions(decision, actions) {
    // Reasoning
    document.getElementById('reasoningText').textContent = decision.reasoning;
    
    // Alerts
    const alertsList = document.getElementById('alertsList');
    if (actions.alerts && actions.alerts.length > 0) {
        alertsList.innerHTML = actions.alerts.map(alert => `
            <div class="alert-item">
                <div class="alert-type">${alert.type}</div>
                <div class="alert-message">${alert.message}</div>
            </div>
        `).join('');
    } else {
        alertsList.innerHTML = '<p style="color: var(--text-muted);">No alerts generated.</p>';
    }
    
    // Suggestions
    const suggestionsList = document.getElementById('suggestionsList');
    suggestionsList.innerHTML = actions.suggestions.map(suggestion => `
        <li>${suggestion}</li>
    `).join('');
}

// Memory Stats
async function loadMemoryStats() {
    try {
        const response = await fetch(`${API_BASE}/memory`);
        const stats = await response.json();
        
        document.getElementById('totalAnalyses').textContent = stats.total_analyses || 0;
        document.getElementById('learningRate').textContent = stats.learning_rate || '0%';
        document.getElementById('avgConfidence').textContent = stats.average_confidence || '0%';
        document.getElementById('deepfakeCount').textContent = stats.deepfake_count || 0;
        document.getElementById('realCount').textContent = stats.real_count || 0;
        
        // Display improvements
        const improvementsList = document.getElementById('improvementsList');
        if (stats.recent_improvements && stats.recent_improvements.length > 0) {
            improvementsList.innerHTML = `
                <h3>Recent Improvements</h3>
                ${stats.recent_improvements.map(imp => `
                    <div class="improvement-item">
                        <div class="improvement-type">${imp.improvement_type}</div>
                        <div class="improvement-desc">${imp.description}</div>
                    </div>
                `).join('')}
            `;
        } else {
            improvementsList.innerHTML = `
                <h3>Recent Improvements</h3>
                <p class="no-improvements">No improvements yet. System will learn as more videos are analyzed.</p>
            `;
        }
    } catch (error) {
        console.error('Failed to load memory stats:', error);
    }
}

