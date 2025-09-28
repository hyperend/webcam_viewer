# PyQt5 Webcam Viewer with OpenCV Effects

This is a simple application to view a webcam feed using PyQt5 and OpenCV, with added buttons for basic image processing effects.

## Features

- Start and stop the webcam feed.
- Apply image processing effects in real-time:
  - **Original**: The standard color feed.
  - **Grayscale**: Converts the image to black and white.
  - **Blur**: Applies a Gaussian blur to soften the image.
  - **Canny Edge**: Detects and highlights edges in the image.
  - **Invert**: Inverts the colors of the image.

## Requirements

- Python 3
- PyQt5
- OpenCV

## Installation

On Debian-based systems (like Ubuntu), you can install the dependencies with:

```bash
sudo apt-get install -y python3-pyqt5 python3-opencv
```

## Usage

Navigate to the project directory and run the application with:

```bash
cd /home/hyperend/Desktop/project/webcam_viewer
python3 webcam_viewer.py
```