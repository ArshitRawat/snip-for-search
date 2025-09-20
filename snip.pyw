import sys
import cv2
import pytesseract
import webbrowser
from PyQt5.QtWidgets import QApplication, QWidget, QRubberBand
from PyQt5.QtCore import Qt, QRect, QPoint, QSize


class SnipOverlay(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Snip Overlay")
        self.setWindowOpacity(0.3)
        self.setWindowState(Qt.WindowFullScreen)
        self.setStyleSheet("background-color: black;")
        
        self.start_point = QPoint()
        self.end_point = QPoint()
        self.rubber_band = QRubberBand(QRubberBand.Rectangle, self)

    def mousePressEvent(self, event):
        self.start_point = event.pos()
        self.rubber_band.setGeometry(QRect(self.start_point, QSize()))
        self.rubber_band.show()

    def mouseMoveEvent(self, event):
        self.rubber_band.setGeometry(QRect(self.start_point, event.pos()).normalized())

    def mouseReleaseEvent(self, event):
        self.end_point = event.pos()
        self.capture_snip()
        self.close()

    def capture_snip(self):
        rect = QRect(self.start_point, self.end_point).normalized()
        screen = QApplication.primaryScreen()
        screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
        screenshot.save("snip.png", "png")
        img = cv2.imread("snip.png", cv2.IMREAD_GRAYSCALE) # 1) Upscale (UI fonts are small) 
        h, w = img.shape[:2] 
        img = cv2.resize(img, (w*3, h*3), interpolation=cv2.INTER_CUBIC) # 2) Light denoise (preserve edges) 
        img = cv2.medianBlur(img, 3) # 3) If it’s light text on dark background, invert 
        if img.mean() < 127: 
            img = cv2.bitwise_not(img) # 4) Adaptive threshold (robust for screenshots) 
            img = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 15)  
        cv2.imwrite("processed.png", img) 
        text = pytesseract.image_to_string("processed.png")

        if text.strip():
            query = text.strip().replace("\n", " ")
            webbrowser.open(f"https://www.google.com/search?q={query}")

if __name__ == "__main__": 
    app = QApplication(sys.argv)
    window = SnipOverlay()
    window.show()
    app.exec_()

