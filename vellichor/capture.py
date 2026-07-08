import cv2
import time

def run_loop(camera_index: int = 0, on_frame= None, window_name: str = "Vellichor") -> None:

    cap = cv2.VideoCapture(camera_index)        # camera_index: camera to be used (By default 0 is index of inbuilt camera)

    if not cap.isOpened():
        print("Error: could not open webcam!")
        exit()

    prev_time = time.time()
    fps = 0.0
    print("Press q to quit.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: can't recieve frame!")
                break

            frame = cv2.flip(frame, 1) #Mirror the feed

            if on_frame is not None:
                frame = on_frame(frame)
            now = time.time()
            dt = now - prev_time
            prev_time = now

            if dt > 0:
                instant_fps = 1/dt
                fps = fps*0.9 + instant_fps*0.1

            cv2.putText(
                frame,
                f"FPS: {fps:.1f}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )


            cv2.imshow(window_name, frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    run_loop(window_name="Capture Test")


