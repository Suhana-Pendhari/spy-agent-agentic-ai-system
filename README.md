# 🕵️ SPY-AGENT: Agentic AI Deepfake Detection System

A complete working prototype of an agentic AI-based deepfake video detection system that runs fully offline on your local machine. SPY-AGENT features a modern web dashboard and a modular Python Flask backend with autonomous decision-making capabilities.

## ✨ Features

- **Edge Inference Mode**: Fully offline operation, no cloud uploads
- **Agentic AI Architecture**: Multiple specialized agents working together
  - Detection Agent: Analyzes video frames for deepfake indicators
  - Decision Agent: Makes classification decisions with confidence scoring
  - Explainer Agent: Provides explainable AI insights
  - Action Agent: Generates alerts and suggests next steps
  - Memory Agent: Learns and improves over time
- **Modern Dashboard**: Clean, responsive web interface
- **Real-time Analysis**: Frame extraction and analysis using OpenCV
- **Explainable AI**: Detailed insights into detection reasoning
- **Risk Assessment**: Automatic risk level assignment (Low/Medium/High)
- **Learning Memory**: System learns and improves with each analysis

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Suhana-Pendhari/spy-agent-agentic-ai-system.git
   cd spy-agent-agentic-ai-system
   ```
   
   Or if you already have the project:
   ```bash
   cd "Agentic AI Agent - Deepfake Detection"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your web browser and navigate to:**
   ```
   http://127.0.0.1:5000
   ```

3. **Upload a video file:**
   - Click "Select Video" or drag and drop a video file
   - Supported formats: MP4, AVI, MOV, MKV, WEBM (max 500MB)
   - Wait for analysis to complete

## 📁 Project Structure

```
SPY-AGENT/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── agents/               # Agent modules
│   ├── __init__.py
│   ├── detection_agent.py    # Video frame analysis
│   ├── decision_agent.py     # Classification decisions
│   ├── explainer_agent.py    # Explainable insights
│   ├── action_agent.py       # Actions and alerts
│   └── memory_agent.py       # Learning memory
├── static/               # Frontend files
│   ├── index.html       # Main dashboard
│   ├── styles.css       # Styling
│   └── app.js           # Frontend logic
├── uploads/             # Uploaded videos (created automatically)
├── results/             # Analysis results (created automatically)
└── memory.json          # Learning memory (created automatically)
```

## 🎯 How It Works

1. **Video Upload**: User uploads a video file through the web interface
2. **Frame Extraction**: Backend extracts frames using OpenCV
3. **Detection Analysis**: Detection Agent analyzes frames for:
   - Face consistency
   - Eye blink patterns
   - Lip-sync accuracy
   - Frame-to-frame consistency
   - Compression artifacts
   - Temporal consistency
4. **Decision Making**: Decision Agent classifies as REAL or DEEPFAKE with confidence score
5. **Risk Assessment**: System assigns risk level (Low/Medium/High)
6. **Insights Generation**: Explainer Agent provides detailed explanations
7. **Action Execution**: Action Agent generates alerts and suggestions
8. **Memory Update**: Memory Agent learns from the analysis

## 🔍 Detection Indicators

The system analyzes multiple indicators:

- **Face Consistency**: Detects inconsistencies in facial features across frames
- **Eye Blink Rate**: Identifies abnormal blink patterns (deepfakes often have irregular blinks)
- **Lip Sync**: Analyzes mouth movement synchronization
- **Frame Consistency**: Checks for abrupt changes between frames
- **Compression Artifacts**: Detects video compression that might mask indicators
- **Temporal Consistency**: Analyzes smoothness of temporal transitions

## 📊 Dashboard Sections

- **Detection Result**: Shows classification (REAL/DEEPFAKE), confidence score, and risk level
- **Agent Analysis**: Displays scores for each detection metric
- **Explainable AI Insights**: Detailed explanations for each indicator
- **Compression Awareness**: Video resolution, frame rate, and compression analysis
- **Agent Decision & Action**: Reasoning, alerts, and suggested next steps
- **Learning Memory Panel**: Shows system learning progress and statistics

## 🛠️ Technical Details

- **Backend**: Python Flask with OpenCV for video processing
- **Frontend**: Vanilla HTML, CSS, and JavaScript
- **Detection**: Heuristic-based analysis with structured pipeline for real model integration
- **Architecture**: Modular agent-based system for easy extension

## 🔒 Privacy & Security

- **Fully Offline**: All processing happens locally on your machine
- **No Cloud Upload**: Videos never leave your device
- **Edge Inference**: All AI processing runs on your hardware
- **Local Storage**: Results stored locally in `results/` directory

## 🎓 Learning & Improvement

The Memory Agent tracks:
- Total analyses performed
- Detection statistics (REAL vs DEEPFAKE)
- Risk level distribution
- Average confidence scores
- System improvements over time

## 📝 Notes

- This is a **prototype system** demonstrating agentic AI architecture
- Detection accuracy is simulated/heuristic-based for demonstration
- The system is structured to easily integrate real deepfake detection models
- Focus is on demonstrating agentic decision-making, explainability, and system architecture

## 🐛 Troubleshooting

**Port already in use:**
- Change the port in `app.py` (line 214): `app.run(debug=True, host='127.0.0.1', port=5001)`

**Video upload fails:**
- Check file size (max 500MB)
- Verify file format (MP4, AVI, MOV, MKV, WEBM)
- Ensure video file is not corrupted

**Module not found errors:**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 🙏 Acknowledgments

Built as a demonstration of agentic AI systems for deepfake detection.

---

**SPY-AGENT v1.0.0** | Edge Inference | Offline Operation

