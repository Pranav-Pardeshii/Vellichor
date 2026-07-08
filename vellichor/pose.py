import time 
import cv2
import mediapipe as mp
from vellichor.capture import run_loop

mp_pose = mp.solutions.pose
mp_drawing = mp.solutinos.drawing_utils

class PoseExtractor:
    """Thin wrapper around mediapipe pose for a single person live webcam use case."""

    def __init__(self, min_detection_confidence: float= 0.5, min_tracking_confidence: float = 0.5):
        self._pose = mp_pose.Pose(
            static_image_mode = False, #
            model_complexity = 1,
            min_detection_confidence = min_detection_confidence,
            min_tracking_confidence = min_tracking_confidence
        )
    
    def process(self, frame_bgr):
        """Takes a raw BGR frame and returns Mediapipe's pose landmark for that frame
        Or None if no person is detected"""

        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)

        frame_rgb.flags.writeable = False

        result = self._pose.process(frame_rgb)

        return result.pose_landmarks
    
    def draw_landmarks(self, frame_bgr, landmarks):
        """Draws the skeleton overlay directly onto the given frame, in place."""
        if landmarks is not None:
            mp_drawing.draw_landmarks(frame_bgr, landmarks, mp_pose.POSE_CONNECTIONS)
    
    def close(self):
        self._pose.close()


def run_pose_preview(camera_index: int = 0) -> None:
    extractor = PoseExtractor()

    def on_frame(frame):
        landmarks = extractor.process(frame)
        extractor.draw_landmarks(frame, landmarks)

        if landmarks is not None:
            left_hip = landmarks.landmark[mp.pose.PoseLandmark.LEFT_HIP]
            left_shoulder = landmarks.landmark[mp.pose.PoseLandmark.LEFT_SHOULDER]
            print(f"hip_y={left_hip.y:.3f}  shoulder_y={left_shoulder.y:.3f}", end="\r")

        return frame
    
    try:
        run_loop(camera_index=camera_index, on_frame=on_frame, window_name="Vellichor Phase 1: Pose review")
    finally:
        extractor.close()

if __name__ == "__main__":
    run_pose_preview()