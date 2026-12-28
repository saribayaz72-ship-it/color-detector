\# Dark Color Detector with Sound Alarm (Python + OpenCV)



A real-time computer vision program that uses a webcam to detect the color

inside a target box and plays a custom MP3 alarm whenever a dark color is detected.



\## Features

\- Real-time webcam feed using OpenCV

\- Samples center region and calculates average RGB + brightness

\- Classifies 10 colors (Dark/Black, White, Gray, Red, Orange, Yellow, Green, Cyan, Blue, Purple, Pink)

\- Triggers custom `alarm.mp3` sound when brightness falls below threshold

\- Red alert box + on-screen warning on dark detection



\## Requirements

\- Python 3

\- opencv-python

\- numpy



Install:

`pip install opencv-python numpy`



\## How to Run

1\. Open terminal in this folder

2\. Run: `python color\_detector.py`

3\. Point the center box at an object

4\. Press `q` to quit



\## Files

\- `color\_detector.py` — main program

\- `alarm.mp3` — custom audio alarm



\## What I Learned

\- Live video capture and ROI averaging with OpenCV \& NumPy

\- BGR to HSV color conversion for classification

\- Luminance-based dark detection threshold

\- Playing custom MP3 audio in Python via Windows MCI (`ctypes`)

