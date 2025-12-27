"""
Action Agent: Determines and executes agent actions based on decisions
"""

from typing import Dict, Any, List
from datetime import datetime


class ActionAgent:
    """Agent responsible for taking actions based on decisions"""
    
    def __init__(self):
        self.name = "Action Agent"
        self.version = "1.0.0"
    
    def act(self, decision: Dict[str, Any], insights: Dict[str, Any]) -> Dict[str, Any]:
        """
        Determine and execute actions based on decision and insights
        
        Args:
            decision: Decision from DecisionAgent
            insights: Insights from ExplainerAgent
            
        Returns:
            Dictionary with actions taken
        """
        classification = decision.get('classification', 'UNKNOWN')
        risk_level = decision.get('risk_level', 'Low')
        confidence = decision.get('confidence', 0.0)
        
        actions = []
        alerts = []
        suggestions = []
        
        # Generate alerts based on risk level
        if classification == "DEEPFAKE":
            alerts.append({
                'type': 'DEEPFAKE_DETECTED',
                'severity': risk_level,
                'message': f'Deepfake video detected with {confidence:.1%} confidence',
                'timestamp': datetime.now().isoformat()
            })
        
        if risk_level == "High":
            alerts.append({
                'type': 'HIGH_RISK',
                'severity': 'High',
                'message': 'High-risk deepfake detected. Immediate attention recommended.',
                'timestamp': datetime.now().isoformat()
            })
        
        # Generate suggestions based on classification
        if classification == "DEEPFAKE":
            suggestions.extend([
                "Verify the source of this video through independent channels",
                "Do not share or distribute this content without verification",
                "Report suspicious content to appropriate authorities if necessary",
                "Consider additional verification methods for critical decisions"
            ])
        else:
            suggestions.extend([
                "Video appears authentic based on current analysis",
                "Continue to exercise normal caution with video content",
                "Consider periodic re-analysis if new information emerges"
            ])
        
        # Log incident
        incident_log = {
            'incident_id': f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'classification': classification,
            'risk_level': risk_level,
            'confidence': float(confidence),
            'timestamp': datetime.now().isoformat(),
            'actions_taken': len(actions) + len(alerts)
        }
        
        # Determine next steps
        next_steps = self._determine_next_steps(classification, risk_level, confidence)
        
        return {
            'alerts': alerts,
            'suggestions': suggestions,
            'incident_log': incident_log,
            'next_steps': next_steps,
            'actions_executed': len(alerts),
            'timestamp': datetime.now().isoformat()
        }
    
    def _determine_next_steps(self, classification: str, risk_level: str, confidence: float) -> List[str]:
        """Determine recommended next steps"""
        steps = []
        
        if classification == "DEEPFAKE":
            if risk_level == "High":
                steps.extend([
                    "Immediate verification required",
                    "Flag for manual review",
                    "Archive evidence for investigation"
                ])
            elif risk_level == "Medium":
                steps.extend([
                    "Schedule for detailed review",
                    "Monitor for similar patterns",
                    "Update detection models if needed"
                ])
            else:
                steps.extend([
                    "Log for pattern analysis",
                    "Continue monitoring"
                ])
        else:
            steps.extend([
                "Archive analysis results",
                "Update learning memory",
                "Continue normal operations"
            ])
        
        return steps

