"""
Decision Agent: Makes final classification decision based on detection results
"""

from typing import Dict, Any


class DecisionAgent:
    """Agent responsible for making classification decisions"""
    
    def __init__(self):
        self.name = "Decision Agent"
        self.version = "1.0.0"
        self.decision_threshold = 0.45  # Lowered threshold to be more sensitive to deepfakes
    
    def decide(self, detection_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Make classification decision based on detection results
        
        Args:
            detection_results: Results from DetectionAgent
            
        Returns:
            Dictionary with classification decision
        """
        anomaly_score = detection_results.get('anomaly_score', 0.5)
        indicators = detection_results.get('indicators', {})
        
        # Determine classification
        # Higher anomaly_score = more likely to be DEEPFAKE
        if anomaly_score >= self.decision_threshold:
            classification = "DEEPFAKE"
            # Higher confidence for higher anomaly scores
            confidence = min(0.99, 0.60 + (anomaly_score - self.decision_threshold) * 0.78)
        else:
            classification = "REAL"
            # Higher confidence for lower anomaly scores
            confidence = min(0.99, 0.60 + (self.decision_threshold - anomaly_score) * 0.78)
        
        # Determine risk level
        risk_level = self._assess_risk(anomaly_score, indicators)
        
        # Count suspicious indicators
        suspicious_count = sum(1 for v in indicators.values() if v)
        total_indicators = len(indicators)
        
        return {
            'classification': classification,
            'confidence': float(confidence),
            'risk_level': risk_level,
            'anomaly_score': float(anomaly_score),
            'suspicious_indicators': suspicious_count,
            'total_indicators': total_indicators,
            'reasoning': self._generate_reasoning(classification, confidence, anomaly_score, indicators)
        }
    
    def _assess_risk(self, anomaly_score: float, indicators: Dict[str, bool]) -> str:
        """Assess risk level based on anomaly score and indicators"""
        suspicious_count = sum(1 for v in indicators.values() if v)
        
        if anomaly_score >= 0.75 or suspicious_count >= 4:
            return "High"
        elif anomaly_score >= 0.55 or suspicious_count >= 2:
            return "Medium"
        else:
            return "Low"
    
    def _generate_reasoning(self, classification: str, confidence: float, 
                           anomaly_score: float, indicators: Dict[str, bool]) -> str:
        """Generate human-readable reasoning for the decision"""
        if classification == "DEEPFAKE":
            reasons = []
            if indicators.get('face_anomalies', False):
                reasons.append("Face consistency anomalies detected")
            if indicators.get('abnormal_blink_rate', False):
                reasons.append("Abnormal eye blink patterns")
            if indicators.get('lip_sync_issues', False):
                reasons.append("Lip-sync mismatches identified")
            if indicators.get('frame_inconsistencies', False):
                reasons.append("Frame-to-frame inconsistencies")
            if indicators.get('temporal_artifacts', False):
                reasons.append("Temporal artifacts present")
            
            if reasons:
                return f"Classified as DEEPFAKE due to: {', '.join(reasons)}"
            else:
                return f"Classified as DEEPFAKE based on overall anomaly score ({anomaly_score:.2%})"
        else:
            return f"Classified as REAL with high confidence. Anomaly score: {anomaly_score:.2%}"

