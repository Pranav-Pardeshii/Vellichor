import cv2
import mediapipe as mp
from vellichor.capture import run_loop
from vellichor.calibration import Calibrator
from vellichor.gestures import classify_vertical_movement, classify_horizontal_movement
from vellichor.debounce import GestureDebouncer
from vellichor.controller import KeyController

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

class PoseExtractor:
    """Thin wrapper around mediapipe pose for a single person live webcam use case."""

    def __init__(self, min_detection_confidence: float= 0.5, min_tracking_confidence: float = 0.5):
        self._pose = mp_pose.Pose(
            static_image_mode = False, 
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
    calibrator = Calibrator()
    extractor = PoseExtractor()
    debouncer = GestureDebouncer()
    controller = KeyController()

    def on_frame(frame):
        landmarks = extractor.process(frame)
        extractor.draw_landmarks(frame, landmarks)


        if landmarks is not None:
            left_hip = landmarks.landmark[mp_pose.PoseLandmark.LEFT_HIP]
            right_hip = landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP]
            left_shoulder = landmarks.landmark[mp_pose.PoseLandmark.LEFT_SHOULDER]
            right_shoulder = landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER]

            hip_y = (left_hip.y + right_hip.y)/2
            shoulder_x = (left_shoulder.x + right_shoulder.x)/2

            baseline_x_str = f"{calibrator.baseline_x:.3f}" if calibrator.baseline_x is not None else "None"
            baseline_y_str = f"{calibrator.baseline_y:.3f}" if calibrator.baseline_y is not None else "None"

            print(f"shoulder_x={shoulder_x:.3f} hip_y={hip_y:.3f} calibrating= {calibrator.is_calibrating()} baseline_x= {baseline_x_str} baseline_y= {baseline_y_str}", end="\r")
        
            
            if calibrator.is_calibrating():
                calibrator.add_sample(shoulder_x, hip_y)
                cv2.putText(
                        frame, "CALIBRATING - hold still",
                        (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2,
                    )
            elif calibrator.baseline_y is None or calibrator.baseline_x is None:
                calibrator.finalize()
                print(f"\nCalibration done. \n baseline_x = {calibrator.baseline_x:.3f} baseline_y = {calibrator.baseline_y:.3f}")
            else:
                h, w, _ = frame.shape
                baseline_pixel_x = int(calibrator.baseline_x * w)
                baseline_pixel_y = int(calibrator.baseline_y * h)
                cv2.line(frame, (baseline_pixel_x, 0), (baseline_pixel_x, h), (0, 255, 0), 2)
                cv2.putText(
                    frame, "baseline", (baseline_pixel_x - 10, 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255, 0), 2,
                )
                cv2.line(frame, (0, baseline_pixel_y), (w, baseline_pixel_y), (255, 0, 0), 2)
                cv2.putText(
                    frame, "baseline", (10, baseline_pixel_y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2,
                )

                movement_vertical = classify_vertical_movement(current_y=hip_y, baseline_y=calibrator.baseline_y)
                cv2.putText(frame, movement_vertical.upper(), (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
                movement_horizontal = classify_horizontal_movement(current_x=shoulder_x, baseline_x=calibrator.baseline_x)
                cv2.putText(frame, movement_horizontal.upper(), (210, 110), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 255), 2)

                gesture = movement_vertical if movement_vertical != "neutral" else movement_horizontal
                if debouncer.should_fire(gesture):
                    print(f"\n>>>> Fired {gesture}")
                    controller.press(gesture=gesture)
                    

        return frame
    
    try:
        run_loop(camera_index=camera_index, on_frame=on_frame, window_name="Vellichor Phase 1: Pose review")
    finally:
        extractor.close()

if __name__ == "__main__":
    run_pose_preview()