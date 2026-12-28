import cv2
import numpy as np
import winsound
import time
import ctypes

# Dark color brightness threshold (0 = pitch black, 255 = pure white)
DARK_THRESHOLD = 60

# Cooldown so the alarm beeps once every 1.2 seconds instead of constantly
last_beep_time = 0
BEEP_COOLDOWN = 3.0


def classify_color(r, g, b):
    """Return a human-readable color name and whether it is dark."""
    brightness = 0.299 * r + 0.587 * g + 0.114 * b

    if brightness < DARK_THRESHOLD:
        return "DARK / BLACK", brightness, True

    # Convert single RGB pixel to HSV for hue-based classification
    pixel = np.uint8([[[b, g, r]]])  # OpenCV uses BGR
    hsv = cv2.cvtColor(pixel, cv2.COLOR_BGR2HSV)[0][0]
    h, s, v = int(hsv[0]), int(hsv[1]), int(hsv[2])

    if s < 40:
        if v > 180:
            return "WHITE", brightness, False
        return "GRAY", brightness, False

    # OpenCV Hue range is 0-179
    if h < 10 or h >= 170:
        name = "RED"
    elif h < 25:
        name = "ORANGE"
    elif h < 35:
        name = "YELLOW"
    elif h < 85:
        name = "GREEN"
    elif h < 100:
        name = "CYAN"
    elif h < 130:
        name = "BLUE"
    elif h < 160:
        name = "PURPLE"
    else:
        name = "PINK"

    return name, brightness, False


def trigger_alarm():
    """Play alarm.mp3 using built-in Windows MCI (no extra libraries)."""
    mci = ctypes.windll.winmm.mciSendStringW
    mci('close alarm', None, 0, None)
    mci('open "alarm.mp3" type mpegvideo alias alarm', None, 0, None)
    mci('play alarm', None, 0, None)


def main():
    global last_beep_time

    cap = cv2.VideoCapture(0)  # 0 = default webcam
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        print("Check camera permissions or try cap = cv2.VideoCapture(1).")
        return

    print("Dark Color Detector running.")
    print("Point the center box at an object. Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to read frame from webcam.")
            break

        h, w, _ = frame.shape

        # Define a 100x100 box in the center of the frame
        box_size = 100
        x1 = w // 2 - box_size // 2
        y1 = h // 2 - box_size // 2
        x2 = x1 + box_size
        y2 = y1 + box_size

        roi = frame[y1:y2, x1:x2]

        # Average BGR of the region inside the box
        avg_bgr = roi.mean(axis=(0, 1))
        b, g, r = int(avg_bgr[0]), int(avg_bgr[1]), int(avg_bgr[2])

        color_name, brightness, is_dark = classify_color(r, g, b)

        # Draw target box (red if dark detected, green otherwise)
        box_color = (0, 0, 255) if is_dark else (0, 255, 0)
        cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)

        # Display info
        cv2.putText(
            frame,
            f"Color: {color_name}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            box_color,
            2
        )
        cv2.putText(
            frame,
            f"RGB: ({r}, {g}, {b})  Brightness: {brightness:.1f}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            1
        )

        # Trigger alarm if dark
        now = time.time()
        if is_dark:
            cv2.putText(
                frame,
                "DARK COLOR DETECTED - ALARM!",
                (20, h - 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )
            if now - last_beep_time >= BEEP_COOLDOWN:
                trigger_alarm()
                last_beep_time = now

        cv2.imshow("Dark Color Detector", frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()