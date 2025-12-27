"""
Memory Agent: Manages learning memory and system improvement
"""

import json
import os
from typing import Dict, Any
from datetime import datetime
from collections import defaultdict


class MemoryAgent:
    """Agent responsible for learning and memory management"""
    
    def __init__(self):
        self.name = "Memory Agent"
        self.version = "1.0.0"
        self.memory_file = 'memory.json'
        self.memory = self._load_memory()
    
    def _load_memory(self) -> Dict[str, Any]:
        """Load memory from file"""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r') as f:
                    memory = json.load(f)
                    # Convert indicator_frequency back to defaultdict if it exists
                    if 'indicator_frequency' in memory:
                        memory['indicator_frequency'] = defaultdict(int, memory['indicator_frequency'])
                    return memory
            except:
                pass
        
        # Initialize default memory
        return {
            'total_analyses': 0,
            'deepfake_count': 0,
            'real_count': 0,
            'risk_distribution': {'Low': 0, 'Medium': 0, 'High': 0},
            'average_confidence': 0.0,
            'indicator_frequency': defaultdict(int),
            'learning_improvements': [],
            'last_updated': None
        }
    
    def _save_memory(self):
        """Save memory to file"""
        self.memory['last_updated'] = datetime.now().isoformat()
        # Convert defaultdict to regular dict for JSON serialization
        memory_to_save = dict(self.memory)
        memory_to_save['indicator_frequency'] = dict(self.memory['indicator_frequency'])
        
        with open(self.memory_file, 'w') as f:
            json.dump(memory_to_save, f, indent=2)
    
    def learn(self, decision: Dict[str, Any], detection_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update learning memory based on new analysis
        
        Args:
            decision: Decision from DecisionAgent
            detection_results: Results from DetectionAgent
            
        Returns:
            Dictionary with memory update information
        """
        # Update statistics
        self.memory['total_analyses'] += 1
        
        classification = decision.get('classification', 'UNKNOWN')
        if classification == "DEEPFAKE":
            self.memory['deepfake_count'] += 1
        else:
            self.memory['real_count'] += 1
        
        risk_level = decision.get('risk_level', 'Low')
        self.memory['risk_distribution'][risk_level] = self.memory['risk_distribution'].get(risk_level, 0) + 1
        
        # Update average confidence
        confidence = decision.get('confidence', 0.0)
        total = self.memory['total_analyses']
        current_avg = self.memory['average_confidence']
        self.memory['average_confidence'] = ((current_avg * (total - 1)) + confidence) / total
        
        # Update indicator frequency
        indicators = detection_results.get('indicators', {})
        for indicator, detected in indicators.items():
            if detected:
                self.memory['indicator_frequency'][indicator] += 1
        
        # Simulate learning improvements (every 10 analyses)
        improvement = None
        if self.memory['total_analyses'] % 10 == 0:
            improvement = {
                'analysis_count': self.memory['total_analyses'],
                'improvement_type': 'Model Calibration',
                'description': f'System recalibrated after {self.memory["total_analyses"]} analyses',
                'timestamp': datetime.now().isoformat()
            }
            self.memory['learning_improvements'].append(improvement)
        
        # Keep only last 20 improvements
        if len(self.memory['learning_improvements']) > 20:
            self.memory['learning_improvements'] = self.memory['learning_improvements'][-20:]
        
        # Save memory
        self._save_memory()
        
        return {
            'memory_updated': True,
            'total_analyses': self.memory['total_analyses'],
            'improvement': improvement,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_stats(self) -> Dict[str, Any]:
        """Get current memory statistics"""
        total = self.memory['total_analyses']
        
        if total == 0:
            return {
                'status': 'No data yet',
                'total_analyses': 0,
                'learning_rate': 'N/A'
            }
        
        deepfake_rate = (self.memory['deepfake_count'] / total) * 100 if total > 0 else 0
        real_rate = (self.memory['real_count'] / total) * 100 if total > 0 else 0
        
        # Calculate learning rate (simulated)
        learning_rate = min(100, 50 + (total * 2))  # Improves with more data
        
        return {
            'total_analyses': total,
            'deepfake_count': self.memory['deepfake_count'],
            'real_count': self.memory['real_count'],
            'deepfake_rate': f"{deepfake_rate:.1f}%",
            'real_rate': f"{real_rate:.1f}%",
            'average_confidence': f"{self.memory['average_confidence']:.1%}",
            'risk_distribution': self.memory['risk_distribution'],
            'learning_rate': f"{learning_rate:.1f}%",
            'recent_improvements': self.memory['learning_improvements'][-5:],
            'last_updated': self.memory.get('last_updated', 'Never')
        }

