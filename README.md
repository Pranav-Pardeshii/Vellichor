# Vellichor

Control games with your body instead of your fingers.

Vellichor turns your webcam into a full-body game controller. It tracks your
pose in real time, learns your natural resting position, and translates
leaning, ducking, and jumping into keypresses, so games like Subway Surfers
can be played by actually moving, not just tapping arrow keys.

The goal is simple: make screen time a little more physical, and a little
more fun.

## How it works

1. **Capture**: grabs a live webcam feed and mirrors it, with an FPS overlay
   for sanity-checking performance (`capture.py`).
2. **Pose extraction**: runs each frame through MediaPipe Pose to get
   shoulder and hip landmarks (`pose.py`).
3. **Calibration**: samples your position for a few seconds to establish a
   personal baseline, so detection adapts to your body and camera setup
   instead of relying on hardcoded thresholds (`calibration.py`).
4. **Gesture classification**: compares your current shoulder/hip position
   against your calibrated baseline to detect leaning, jumping, or ducking
   (`gestures.py`).
5. **Debouncing**: filters out rapid-fire false triggers so a single lean
   doesn't register as ten (`debounce.py`).
6. **Control**: maps each recognized gesture to a keypress via `pynput`
   (`controller.py`):

   | Movement          | Key   |
   |--------------------|-------|
   | Lean left          | ←     |
   | Lean right         | →     |
   | Jump (move up)     | ↑     |
   | Duck (move down)   | ↓     |

## Status

Phase 1 is working: pose tracking, calibration, gesture classification, and
keypress output are all functional and verified in non-game apps (e.g. moving
focus in Excel with body movement). Getting reliable input recognition inside
actual browser games (Subway Surfers) is in progress, likely a focus or
timing issue between the synthetic keypress and the game's input handling,
rather than the gesture detection itself.

## Setup

```bash
uv sync
uv run python -m vellichor.pose
```

Requires a webcam. Stand back far enough that your shoulders and hips are
both in frame, hold still during the 3-second calibration window, then start
moving.

## Stack

Python, OpenCV, MediaPipe Pose, pynput, uv
