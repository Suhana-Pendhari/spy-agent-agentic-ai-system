"""
SPY-AGENT: Agentic AI Deepfake Detection System
Main Flask backend application
"""

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import cv2
import numpy as np
from pathlib import Path


def convert_numpy_types(obj):
    """Convert NumPy types to native Python types for JSON serialization"""
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.bool_):
        return bool(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    elif isinstance(obj, tuple):
        return tuple(convert_numpy_types(item) for item in obj)
    return obj

# Import agent modules
from agents.detection_agent import DetectionAgent
from agents.decision_agent import DecisionAgent
from agents.explainer_agent import ExplainerAgent
from agents.action_agent import ActionAgent
from agents.memory_agent import MemoryAgent

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
MAX_FILE_SIZE = 500 * 1024 * 1024  # 500MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULTS_FOLDER'] = RESULTS_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Create necessary directories
for folder in [UPLOAD_FOLDER, RESULTS_FOLDER]:
    os.makedirs(folder, exist_ok=True)

# Initialize agents
detection_agent = DetectionAgent()
decision_agent = DecisionAgent()
explainer_agent = ExplainerAgent()
action_agent = ActionAgent()
memory_agent = MemoryAgent()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('spy_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_video_info(video_path):
    """Extract video metadata using OpenCV"""
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None
    
    fps = float(cap.get(cv2.CAP_PROP_FPS))
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    duration = float(frame_count / fps) if fps > 0 else 0.0
    
    info = {
        'fps': fps,
        'frame_count': frame_count,
        'width': width,
        'height': height,
        'duration': duration
    }
    cap.release()
    return info


def extract_frames(video_path, max_frames=30):
    """Extract frames from video for analysis"""
    cap = cv2.VideoCapture(video_path)
    frames = []
    frame_count = 0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    # Sample frames evenly across the video
    if total_frames > 0:
        step = max(1, total_frames // max_frames)
        frame_idx = 0
        
        while len(frames) < max_frames and frame_idx < total_frames:
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
            ret, frame = cap.read()
            if ret:
                frames.append(frame)
            frame_idx += step
    
    cap.release()
    return frames


@app.route('/')
def index():
    """Serve the main dashboard"""
    return send_from_directory('static', 'index.html')


@app.route('/api/upload', methods=['POST'])
def upload_video():
    """Handle video upload and initiate analysis"""
    try:
        if 'video' not in request.files:
            return jsonify({'error': 'No video file provided'}), 400
        
        file = request.files['video']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: mp4, avi, mov, mkv, webm'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        safe_filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_filename)
        file.save(filepath)
        
        logger.info(f"Video uploaded: {safe_filename}")
        
        # Extract video information
        video_info = extract_video_info(filepath)
        if not video_info:
            return jsonify({'error': 'Failed to read video file'}), 400
        
        # Extract frames for analysis
        frames = extract_frames(filepath)
        if not frames:
            return jsonify({'error': 'Failed to extract frames from video'}), 400
        
        logger.info(f"Extracted {len(frames)} frames for analysis")
        
        # Run agentic AI pipeline
        # Step 1: Detection Agent - Analyze frames
        detection_results = detection_agent.analyze(frames, video_info)
        
        # Step 2: Decision Agent - Make classification decision
        decision = decision_agent.decide(detection_results)
        
        # Step 3: Explainer Agent - Generate insights
        insights = explainer_agent.explain(detection_results, decision)
        
        # Step 4: Action Agent - Determine actions
        actions = action_agent.act(decision, insights)
        
        # Step 5: Memory Agent - Update learning memory
        memory_update = memory_agent.learn(decision, detection_results)
        
        # Compile complete analysis result
        result = {
            'timestamp': datetime.now().isoformat(),
            'filename': filename,
            'video_info': video_info,
            'detection': detection_results,
            'decision': decision,
            'insights': insights,
            'actions': actions,
            'memory_update': memory_update,
            'analysis_id': f"SPY-{timestamp}"
        }
        
        # Convert NumPy types to native Python types for JSON serialization
        result = convert_numpy_types(result)
        
        # Save result
        result_file = os.path.join(app.config['RESULTS_FOLDER'], f"result_{timestamp}.json")
        with open(result_file, 'w') as f:
            json.dump(result, f, indent=2, default=str)
        
        logger.info(f"Analysis complete: {decision['classification']} ({decision['confidence']:.2%})")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error processing video: {str(e)}", exc_info=True)
        return jsonify({'error': f'Processing error: {str(e)}'}), 500


@app.route('/api/memory', methods=['GET'])
def get_memory():
    """Get learning memory statistics"""
    memory_stats = memory_agent.get_stats()
    return jsonify(memory_stats), 200


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'online',
        'system': 'SPY-AGENT',
        'mode': 'Edge Inference',
        'cloud_upload': False,
        'timestamp': datetime.now().isoformat()
    }), 200


if __name__ == '__main__':
    logger.info("Starting SPY-AGENT Deepfake Detection System")
    logger.info("Mode: Edge Inference | Cloud Upload: Disabled")
    app.run(debug=True, host='127.0.0.1', port=5000)


