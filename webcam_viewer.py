
import sys
import time
import cv2
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, Qt

class WebcamViewer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyQt5 Webcam with OpenCV Effects")
        self.image_label = QLabel(self)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setText("Press 'Start' to show webcam feed.")
        self.image_label.setFixedSize(640, 480)

        # --- FPS Label ---
        self.fps_label = QLabel("FPS: 0", self)
        self.fps_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        # --- Control Buttons ---
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)

        # --- Effect Buttons ---
        self.original_button = QPushButton("Original", self)
        self.grayscale_button = QPushButton("Grayscale", self)
        self.blur_button = QPushButton("Blur", self)
        self.canny_button = QPushButton("Canny Edge", self)
        self.invert_button = QPushButton("Invert", self)

        # --- Layouts ---
        main_layout = QVBoxLayout()
        control_layout = QHBoxLayout()
        effect_layout = QHBoxLayout()

        control_layout.addWidget(self.start_button)
        control_layout.addWidget(self.stop_button)

        effect_layout.addWidget(self.original_button)
        effect_layout.addWidget(self.grayscale_button)
        effect_layout.addWidget(self.blur_button)
        effect_layout.addWidget(self.canny_button)
        effect_layout.addWidget(self.invert_button)

        main_layout.addWidget(self.image_label)
        main_layout.addLayout(effect_layout)
        main_layout.addLayout(control_layout)
        main_layout.addWidget(self.fps_label)

        self.setLayout(main_layout)

        # --- Signals ---
        self.start_button.clicked.connect(self.start_webcam)
        self.stop_button.clicked.connect(self.stop_webcam)

        self.original_button.clicked.connect(lambda: self.set_effect('original'))
        self.grayscale_button.clicked.connect(lambda: self.set_effect('grayscale'))
        self.blur_button.clicked.connect(lambda: self.set_effect('blur'))
        self.canny_button.clicked.connect(lambda: self.set_effect('canny'))
        self.invert_button.clicked.connect(lambda: self.set_effect('invert'))

        # --- OpenCV & FPS --- 
        self.capture = None
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)
        self.current_effect = 'original'
        self.frame_count = 0
        self.start_time = 0

        # --- Initial State ---
        self.stop_button.setEnabled(False)
        self.set_effects_enabled(False)

    def set_effects_enabled(self, enabled):
        self.original_button.setEnabled(enabled)
        self.grayscale_button.setEnabled(enabled)
        self.blur_button.setEnabled(enabled)
        self.canny_button.setEnabled(enabled)
        self.invert_button.setEnabled(enabled)

    def start_webcam(self):
        self.capture = cv2.VideoCapture(0)
        if not self.capture.isOpened():
            self.image_label.setText("Error: Could not open webcam.")
            return
        self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.frame_count = 0
        self.start_time = time.time()
        
        self.timer.start(5) # Update as fast as possible
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.set_effects_enabled(True)

    def stop_webcam(self):
        self.timer.stop()
        if self.capture:
            self.capture.release()
            self.capture = None
        self.image_label.setText("Webcam stopped.")
        self.fps_label.setText("FPS: 0")
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.set_effects_enabled(False)

    def set_effect(self, effect):
        self.current_effect = effect

    def update_frame(self):
        if self.capture is None: return

        ret, frame = self.capture.read()
        if not ret: return

        # Apply selected effect
        processed_frame = self.apply_effect(frame)

        # Convert frame to QImage
        if len(processed_frame.shape) == 2: # Grayscale image
            h, w = processed_frame.shape
            qt_image = QImage(processed_frame.data, w, h, w, QImage.Format_Grayscale8)
        else: # Color image
            h, w, ch = processed_frame.shape
            bytes_per_line = ch * w
            qt_image = QImage(processed_frame.data, w, h, bytes_per_line, QImage.Format_RGB888)

        pixmap = QPixmap.fromImage(qt_image)
        self.image_label.setPixmap(pixmap)

        # Calculate and display FPS
        self.frame_count += 1
        elapsed_time = time.time() - self.start_time
        if elapsed_time > 1:
            fps = self.frame_count / elapsed_time
            self.fps_label.setText(f"FPS: {fps:.2f}")
            self.frame_count = 0
            self.start_time = time.time()

    def apply_effect(self, frame):
        # BGR to RGB for display, as OpenCV reads in BGR
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        if self.current_effect == 'grayscale':
            return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        elif self.current_effect == 'blur':
            return cv2.GaussianBlur(rgb_frame, (21, 21), 0)
        elif self.current_effect == 'canny':
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            return cv2.Canny(gray_frame, 100, 200)
        elif self.current_effect == 'invert':
            return cv2.bitwise_not(rgb_frame)
        else: # Original
            return rgb_frame

    def closeEvent(self, event):
        self.stop_webcam()
        event.accept()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = WebcamViewer()
    window.show()
    sys.exit(app.exec_())
