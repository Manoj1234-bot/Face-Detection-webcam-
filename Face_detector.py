"""
Day 16 - Face Detection (Webcam)
Core Skills: Computer vision basics (OpenCV)
Author: Manoj S

Uses OpenCV's Haar Cascade classifier to detect faces (and optionally
eyes) in real time from your webcam feed, drawing bounding boxes around
detections and showing an FPS counter.

IMPORTANT: This needs an actual webcam connected to your computer to
run - it opens a live video window, which only works when run locally
(not in a cloud/sandboxed environment).

Controls while running:
    q - quit
    s - save a snapshot of the current frame
    e - toggle eye detection on/off
"""

import cv2
import time
import os


def load_cascades():
    """Load the pre-trained Haar Cascade classifiers bundled with OpenCV."""
    face_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    eye_path = cv2.data.haarcascades + "haarcascade_eye.xml"

    face_cascade = cv2.CascadeClassifier(face_path)
    eye_cascade = cv2.CascadeClassifier(eye_path)

    if face_cascade.empty():
        raise IOError("Failed to load face cascade file.")
    if eye_cascade.empty():
        raise IOError("Failed to load eye cascade file.")

    return face_cascade, eye_cascade


def detect_and_draw(frame, gray, face_cascade, eye_cascade, detect_eyes):
    """
    Detect faces in the grayscale frame, draw a rectangle around each,
    and optionally detect+draw eyes within each detected face region.
    """
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )

    for (x, y, w, h) in faces:
        # Draw a box around the detected face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(
            frame, "Face", (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2
        )

        if detect_eyes:
            # Search for eyes only WITHIN the face region (faster + more accurate
            # than searching the whole frame)
            face_gray = gray[y:y + h, x:x + w]
            face_color = frame[y:y + h, x:x + w]
            eyes = eye_cascade.detectMultiScale(face_gray, scaleFactor=1.1, minNeighbors=8)

            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(face_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)

    return frame, len(faces)


def main():
    face_cascade, eye_cascade = load_cascades()

    # 0 = default webcam. If you have multiple cameras, try 1, 2, etc.
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not access the webcam.")
        print("Make sure a webcam is connected and not in use by another app.")
        return

    print("=" * 55)
    print("     📷  FACE DETECTION (Webcam) - OpenCV")
    print("=" * 55)
    print("\nControls:")
    print("  q - quit")
    print("  s - save a snapshot")
    print("  e - toggle eye detection")
    print("\nStarting webcam feed...\n")

    detect_eyes = False
    prev_time = time.time()
    snapshot_count = 0

    os.makedirs("snapshots", exist_ok=True)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame from webcam.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame, face_count = detect_and_draw(frame, gray, face_cascade, eye_cascade, detect_eyes)

        # ----- FPS Counter -----
        current_time = time.time()
        fps = 1 / (current_time - prev_time) if current_time != prev_time else 0
        prev_time = current_time

        cv2.putText(
            frame, f"FPS: {fps:.1f}", (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2
        )
        cv2.putText(
            frame, f"Faces: {face_count}", (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2
        )
        cv2.putText(
            frame, f"Eye detection: {'ON' if detect_eyes else 'OFF'} (press 'e')",
            (10, frame.shape[0] - 15),
            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1
        )

        cv2.imshow("Face Detection - Press 'q' to quit", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            snapshot_count += 1
            filename = f"snapshots/snapshot_{snapshot_count}.png"
            cv2.imwrite(filename, frame)
            print(f"Saved {filename}")
        elif key == ord('e'):
            detect_eyes = not detect_eyes
            print(f"Eye detection: {'ON' if detect_eyes else 'OFF'}")

    cap.release()
    cv2.destroyAllWindows()
    print("\nWebcam closed. Goodbye!")


if __name__ == "__main__":
    main()