"""
Detection Agent: Analyzes video frames for deepfake indicators
"""

import numpy as np
import cv2
from typing import List, Dict, Any


class DetectionAgent:
    """Agent responsible for detecting deepfake indicators in video frames"""
    
    def __init__(self):
        self.name = "Detection Agent"
        self.version = "1.0.0"
    
    def analyze(self, frames: List[np.ndarray], video_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze frames for deepfake indicators
        
        Args:
            frames: List of video frames (numpy arrays)
            video_info: Video metadata
            
        Returns:
            Dictionary with detection results
        """
        if not frames:
            return self._empty_result()
        
        # Analyze various deepfake indicators
        face_consistency = self._check_face_consistency(frames)
        eye_blink_rate = self._analyze_eye_blinks(frames)
        lip_sync_score = self._analyze_lip_sync(frames)
        frame_consistency = self._check_frame_consistency(frames)
        compression_artifacts = self._detect_compression_artifacts(frames, video_info)
        temporal_consistency = self._check_temporal_consistency(frames)
        
        # Aggregate scores (higher anomaly_score = more suspicious/deepfake)
        # Invert consistency scores: low consistency = high anomaly
        anomaly_score = (
            (1 - face_consistency) * 0.30 +      # Increased weight for face consistency
            (1 - eye_blink_rate) * 0.25 +         # Increased weight for eye blinks
            (1 - lip_sync_score) * 0.20 +
            (1 - frame_consistency) * 0.15 +
            compression_artifacts * 0.05 +         # Reduced weight (can be misleading)
            (1 - temporal_consistency) * 0.05     # Reduced weight
        )
        
        # Boost anomaly score if multiple indicators are suspicious
        suspicious_indicators = sum([
            face_consistency < 0.7,
            eye_blink_rate < 0.5,
            lip_sync_score < 0.6,
            frame_consistency < 0.75,
            temporal_consistency < 0.7
        ])
        
        if suspicious_indicators >= 3:
            anomaly_score = min(1.0, anomaly_score + 0.15)  # Boost if multiple indicators
        elif suspicious_indicators >= 2:
            anomaly_score = min(1.0, anomaly_score + 0.08)  # Moderate boost
        
        return {
            'anomaly_score': float(anomaly_score),
            'face_consistency': float(face_consistency),
            'eye_blink_rate': float(eye_blink_rate),
            'lip_sync_score': float(lip_sync_score),
            'frame_consistency': float(frame_consistency),
            'compression_artifacts': float(compression_artifacts),
            'temporal_consistency': float(temporal_consistency),
            'frames_analyzed': len(frames),
            'indicators': {
                'face_anomalies': bool(face_consistency < 0.7),
                'abnormal_blink_rate': bool(eye_blink_rate < 0.5),
                'lip_sync_issues': bool(lip_sync_score < 0.6),
                'frame_inconsistencies': bool(frame_consistency < 0.75),
                'high_compression': bool(compression_artifacts > 0.3),
                'temporal_artifacts': bool(temporal_consistency < 0.7)
            }
        }
    
    def _check_face_consistency(self, frames: List[np.ndarray]) -> float:
        """Check consistency of face features across frames"""
        if len(frames) < 2:
            return 0.5
        
        # Simulate face detection and consistency check
        # In a real system, this would use face detection models
        consistency_scores = []
        face_region_scores = []
        
        for i in range(len(frames) - 1):
            # Calculate frame difference in face region (simulated)
            gray1 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY) if len(frames[i].shape) == 3 else frames[i]
            gray2 = cv2.cvtColor(frames[i+1], cv2.COLOR_BGR2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
            
            # Resize for comparison
            h, w = gray1.shape[:2]
            gray2_resized = cv2.resize(gray2, (w, h))
            
            # Calculate overall similarity
            diff = cv2.absdiff(gray1, gray2_resized)
            similarity = 1.0 - (np.mean(diff) / 255.0)
            consistency_scores.append(similarity)
            
            # Check face region (upper-middle portion) for inconsistencies
            # Deepfakes often have artifacts in face region
            face_region1 = gray1[int(h*0.2):int(h*0.6), int(w*0.25):int(w*0.75)]
            face_region2 = gray2_resized[int(h*0.2):int(h*0.6), int(w*0.25):int(w*0.75)]
            
            if face_region1.size > 0 and face_region2.size > 0:
                face_diff = np.mean(cv2.absdiff(face_region1, face_region2))
                face_similarity = 1.0 - (face_diff / 255.0)
                face_region_scores.append(face_similarity)
        
        # Combine overall and face region consistency
        overall_consistency = np.mean(consistency_scores) if consistency_scores else 0.5
        face_consistency = np.mean(face_region_scores) if face_region_scores else 0.5
        
        # Weight face region more heavily (deepfakes often fail here)
        return float(0.4 * overall_consistency + 0.6 * face_consistency)
    
    def _analyze_eye_blinks(self, frames: List[np.ndarray]) -> float:
        """Analyze eye blink patterns (deepfakes often have abnormal blink rates)"""
        if len(frames) < 5:
            return 0.5
        
        # Simulate blink detection
        # Real system would use eye landmark detection
        # Normal blink rate: ~15-20 blinks per minute
        
        # Analyze eye region specifically (upper-middle portion)
        eye_variations = []
        overall_variations = []
        
        for i in range(len(frames) - 1):
            gray1 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY) if len(frames[i].shape) == 3 else frames[i]
            gray2 = cv2.cvtColor(frames[i+1], cv2.COLOR_BGR2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
            
            h, w = gray1.shape[:2]
            gray2_resized = cv2.resize(gray2, (w, h))
            
            # Check eye region (upper-middle portion)
            eye_region1 = gray1[int(h*0.25):int(h*0.45), int(w*0.3):int(w*0.7)]
            eye_region2 = gray2_resized[int(h*0.25):int(h*0.45), int(w*0.3):int(w*0.7)]
            
            if eye_region1.size > 0 and eye_region2.size > 0:
                eye_diff = np.mean(cv2.absdiff(eye_region1, eye_region2))
                eye_variations.append(eye_diff)
            
            # Overall variation
            overall_diff = np.mean(cv2.absdiff(gray1, gray2_resized))
            overall_variations.append(overall_diff)
        
        # Real videos have more variation in eye region (blinking)
        # Deepfakes often have less variation (missing blinks) or too much (artifacts)
        avg_eye_variation = np.mean(eye_variations) if eye_variations else 0
        avg_overall_variation = np.mean(overall_variations) if overall_variations else 0
        
        # Normal blink pattern: moderate eye variation relative to overall
        if avg_overall_variation > 0:
            eye_ratio = avg_eye_variation / avg_overall_variation
            # Good blink pattern: eye region has 0.8-1.5x variation of overall
            if 0.8 <= eye_ratio <= 1.5:
                blink_score = 0.8 + min(0.2, (1.5 - abs(eye_ratio - 1.15)) * 0.4)
            else:
                # Abnormal pattern (likely deepfake)
                blink_score = max(0.2, 0.8 - abs(eye_ratio - 1.15) * 0.5)
        else:
            blink_score = 0.3  # Very low variation = suspicious
        
        return float(min(1.0, max(0.0, blink_score)))
    
    def _analyze_lip_sync(self, frames: List[np.ndarray]) -> float:
        """Analyze lip-sync accuracy"""
        if len(frames) < 3:
            return 0.5
        
        # Simulate lip-sync analysis
        # Real system would analyze mouth movements vs audio
        
        # Check for smooth mouth region transitions
        mouth_scores = []
        for i in range(len(frames) - 1):
            # Simulate mouth region analysis
            gray1 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY) if len(frames[i].shape) == 3 else frames[i]
            gray2 = cv2.cvtColor(frames[i+1], cv2.COLOR_BGR2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
            
            h, w = gray1.shape[:2]
            gray2_resized = cv2.resize(gray2, (w, h))
            
            # Check lower third of frame (mouth region)
            mouth_region1 = gray1[int(h*0.6):, :]
            mouth_region2 = gray2_resized[int(h*0.6):, :]
            
            if mouth_region1.size > 0 and mouth_region2.size > 0:
                diff = np.mean(cv2.absdiff(mouth_region1, mouth_region2))
                # Smooth transitions = good lip sync
                sync_score = 1.0 - min(1.0, diff / 50.0)
                mouth_scores.append(sync_score)
        
        return np.mean(mouth_scores) if mouth_scores else 0.5
    
    def _check_frame_consistency(self, frames: List[np.ndarray]) -> float:
        """Check overall frame-to-frame consistency"""
        if len(frames) < 2:
            return 0.5
        
        consistency_scores = []
        abrupt_changes = []
        
        for i in range(len(frames) - 1):
            gray1 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY) if len(frames[i].shape) == 3 else frames[i]
            gray2 = cv2.cvtColor(frames[i+1], cv2.COLOR_BGR2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
            
            h, w = gray1.shape[:2]
            gray2_resized = cv2.resize(gray2, (w, h))
            
            # Calculate normalized cross-correlation
            corr = cv2.matchTemplate(gray1, gray2_resized, cv2.TM_CCOEFF_NORMED)
            consistency = np.max(corr) if corr.size > 0 else 0.5
            consistency_scores.append(consistency)
            
            # Detect abrupt changes (common in deepfakes)
            diff = cv2.absdiff(gray1, gray2_resized)
            change_magnitude = np.std(diff)  # High std = abrupt changes
            abrupt_changes.append(change_magnitude)
        
        avg_consistency = np.mean(consistency_scores) if consistency_scores else 0.5
        avg_abrupt_change = np.mean(abrupt_changes) if abrupt_changes else 0
        
        # Penalize for abrupt changes (deepfake artifact)
        # Normal videos have smooth transitions
        if avg_abrupt_change > 20:  # Threshold for abrupt changes
            penalty = min(0.3, (avg_abrupt_change - 20) / 100.0)
            avg_consistency = max(0.0, avg_consistency - penalty)
        
        return float(avg_consistency)
    
    def _detect_compression_artifacts(self, frames: List[np.ndarray], video_info: Dict[str, Any]) -> float:
        """Detect compression artifacts that might mask deepfake indicators"""
        if not frames:
            return 0.0
        
        # Analyze compression based on resolution and frame quality
        resolution = video_info.get('width', 0) * video_info.get('height', 0)
        
        # Lower resolution = higher compression artifacts
        if resolution < 480 * 270:  # Less than 480p
            compression_score = 0.6
        elif resolution < 1280 * 720:  # Less than 720p
            compression_score = 0.3
        else:
            compression_score = 0.1
        
        # Check for block artifacts in frames
        block_artifacts = []
        for frame in frames[:5]:  # Sample first 5 frames
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) if len(frame.shape) == 3 else frame
            # Detect block patterns (simplified)
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
            # Low edge density might indicate heavy compression
            if edge_density < 0.05:
                block_artifacts.append(0.2)
            else:
                block_artifacts.append(0.0)
        
        artifact_score = np.mean(block_artifacts) if block_artifacts else 0.0
        
        return min(1.0, compression_score + artifact_score)
    
    def _check_temporal_consistency(self, frames: List[np.ndarray]) -> float:
        """Check temporal consistency across multiple frames"""
        if len(frames) < 3:
            return 0.5
        
        # Check for smooth temporal transitions
        temporal_scores = []
        for i in range(len(frames) - 2):
            gray1 = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY) if len(frames[i].shape) == 3 else frames[i]
            gray2 = cv2.cvtColor(frames[i+1], cv2.COLOR_BGR2GRAY) if len(frames[i+1].shape) == 3 else frames[i+1]
            gray3 = cv2.cvtColor(frames[i+2], cv2.COLOR_BGR2GRAY) if len(frames[i+2].shape) == 3 else frames[i+2]
            
            h, w = gray1.shape[:2]
            gray2_resized = cv2.resize(gray2, (w, h))
            gray3_resized = cv2.resize(gray3, (w, h))
            
            # Check if transition from frame1->frame2 is similar to frame2->frame3
            diff1 = cv2.absdiff(gray1, gray2_resized)
            diff2 = cv2.absdiff(gray2_resized, gray3_resized)
            
            diff_diff = np.abs(np.mean(diff1) - np.mean(diff2))
            # Lower difference = more consistent temporal pattern
            temporal_score = 1.0 - min(1.0, diff_diff / 20.0)
            temporal_scores.append(temporal_score)
        
        return np.mean(temporal_scores) if temporal_scores else 0.5
    
    def _empty_result(self) -> Dict[str, Any]:
        """Return empty result structure"""
        return {
            'anomaly_score': 0.5,
            'face_consistency': 0.5,
            'eye_blink_rate': 0.5,
            'lip_sync_score': 0.5,
            'frame_consistency': 0.5,
            'compression_artifacts': 0.0,
            'temporal_consistency': 0.5,
            'frames_analyzed': 0,
            'indicators': {}
        }

