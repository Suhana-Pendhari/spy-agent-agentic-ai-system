"""
Explainer Agent: Generates explainable AI insights
"""

from typing import Dict, Any, List


class ExplainerAgent:
    """Agent responsible for generating explainable insights"""
    
    def __init__(self):
        self.name = "Explainer Agent"
        self.version = "1.0.0"
    
    def explain(self, detection_results: Dict[str, Any], decision: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate explainable insights from detection results
        
        Args:
            detection_results: Results from DetectionAgent
            decision: Decision from DecisionAgent
            
        Returns:
            Dictionary with explainable insights
        """
        indicators = detection_results.get('indicators', {})
        
        insights = {
            'eye_blink_analysis': self._explain_eye_blinks(detection_results, indicators),
            'lip_sync_analysis': self._explain_lip_sync(detection_results, indicators),
            'frame_consistency_analysis': self._explain_frame_consistency(detection_results, indicators),
            'face_analysis': self._explain_face_consistency(detection_results, indicators),
            'compression_analysis': self._explain_compression(detection_results, indicators),
            'temporal_analysis': self._explain_temporal(detection_results, indicators),
            'summary': self._generate_summary(detection_results, decision, indicators)
        }
        
        return insights
    
    def _explain_eye_blinks(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain eye blink analysis"""
        blink_rate = results.get('eye_blink_rate', 0.5)
        abnormal = indicators.get('abnormal_blink_rate', False)
        
        if abnormal:
            status = "Anomaly Detected"
            explanation = f"Eye blink rate analysis shows abnormal patterns (score: {blink_rate:.2%}). " \
                         "Deepfake videos often exhibit irregular or missing eye blinks due to " \
                         "synthesis limitations in temporal consistency."
            severity = "High" if blink_rate < 0.3 else "Medium"
        else:
            status = "Normal"
            explanation = f"Eye blink patterns appear normal (score: {blink_rate:.2%}). " \
                         "Natural blinking frequency detected across frames."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(blink_rate),
            'explanation': explanation,
            'severity': severity
        }
    
    def _explain_lip_sync(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain lip-sync analysis"""
        lip_sync = results.get('lip_sync_score', 0.5)
        issues = indicators.get('lip_sync_issues', False)
        
        if issues:
            status = "Mismatch Detected"
            explanation = f"Lip-sync analysis reveals synchronization issues (score: {lip_sync:.2%}). " \
                         "Mouth movements may not align properly with speech patterns, " \
                         "indicating potential deepfake manipulation."
            severity = "High" if lip_sync < 0.4 else "Medium"
        else:
            status = "Synchronized"
            explanation = f"Lip movements appear well-synchronized (score: {lip_sync:.2%}). " \
                         "Natural mouth movements detected."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(lip_sync),
            'explanation': explanation,
            'severity': severity
        }
    
    def _explain_frame_consistency(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain frame consistency analysis"""
        consistency = results.get('frame_consistency', 0.5)
        inconsistencies = indicators.get('frame_inconsistencies', False)
        
        if inconsistencies:
            status = "Inconsistencies Found"
            explanation = f"Frame-to-frame consistency analysis shows irregularities (score: {consistency:.2%}). " \
                         "Abrupt changes or artifacts between frames may indicate deepfake generation artifacts."
            severity = "High" if consistency < 0.6 else "Medium"
        else:
            status = "Consistent"
            explanation = f"Frames show smooth transitions (score: {consistency:.2%}). " \
                         "Natural frame-to-frame progression detected."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(consistency),
            'explanation': explanation,
            'severity': severity
        }
    
    def _explain_face_consistency(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain face consistency analysis"""
        face_consistency = results.get('face_consistency', 0.5)
        anomalies = indicators.get('face_anomalies', False)
        
        if anomalies:
            status = "Anomalies Detected"
            explanation = f"Face consistency analysis reveals anomalies (score: {face_consistency:.2%}). " \
                         "Facial features may show inconsistencies across frames, " \
                         "suggesting potential face-swapping or synthesis artifacts."
            severity = "High" if face_consistency < 0.6 else "Medium"
        else:
            status = "Normal"
            explanation = f"Facial features remain consistent (score: {face_consistency:.2%}). " \
                         "Natural face appearance maintained across frames."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(face_consistency),
            'explanation': explanation,
            'severity': severity
        }
    
    def _explain_compression(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain compression analysis"""
        compression = results.get('compression_artifacts', 0.0)
        high_compression = indicators.get('high_compression', False)
        
        if high_compression:
            status = "High Compression"
            explanation = f"Compression analysis indicates significant artifacts (score: {compression:.2%}). " \
                         "Heavy compression may mask deepfake indicators but can also introduce " \
                         "artifacts that complicate analysis."
            severity = "Medium"
        else:
            status = "Low Compression"
            explanation = f"Video shows minimal compression artifacts (score: {compression:.2%}). " \
                         "Quality sufficient for reliable analysis."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(compression),
            'explanation': explanation,
            'severity': severity
        }
    
    def _explain_temporal(self, results: Dict[str, Any], indicators: Dict[str, bool]) -> Dict[str, Any]:
        """Explain temporal consistency analysis"""
        temporal = results.get('temporal_consistency', 0.5)
        artifacts = indicators.get('temporal_artifacts', False)
        
        if artifacts:
            status = "Artifacts Detected"
            explanation = f"Temporal consistency analysis reveals artifacts (score: {temporal:.2%}). " \
                         "Unnatural temporal patterns may indicate frame-by-frame manipulation."
            severity = "High" if temporal < 0.6 else "Medium"
        else:
            status = "Smooth"
            explanation = f"Temporal patterns appear natural (score: {temporal:.2%}). " \
                         "Smooth temporal progression detected."
            severity = "Low"
        
        return {
            'status': status,
            'score': float(temporal),
            'explanation': explanation,
            'severity': severity
        }
    
    def _generate_summary(self, results: Dict[str, Any], decision: Dict[str, Any], 
                         indicators: Dict[str, bool]) -> str:
        """Generate overall summary"""
        classification = decision.get('classification', 'UNKNOWN')
        confidence = decision.get('confidence', 0.0)
        suspicious_count = sum(1 for v in indicators.values() if v)
        
        summary = f"Analysis Summary: The video has been classified as {classification} " \
                 f"with {confidence:.1%} confidence. "
        
        if suspicious_count > 0:
            summary += f"{suspicious_count} suspicious indicator(s) were detected during analysis. "
        else:
            summary += "No significant suspicious indicators were detected. "
        
        summary += "Review individual analysis components for detailed insights."
        
        return summary

