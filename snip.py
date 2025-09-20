import sys
import pytesseract
import webbrowser
from PyQt5.QtWidgets import QApplication, QWidget, QRubberBand
from PyQt5.QtCore import Qt, QRect, QPoint, QSize
from PyQt5.QtGui import QScreen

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

        text = pytesseract.image_to_string("snip.png")
        print("Extracted Text:", text)

        if text.strip():
            query = text.strip().replace("\n", " ")
            webbrowser.open(f"https://www.google.com/search?q={query}")

if __name__ == "__main__": 
    app = QApplication(sys.argv)
    window = SnipOverlay()
    window.show()
    app.exec_()

"""print("Press Ctrl+Shift+Q to snip...")
keyboard.add_hotkey("ctrl+shift+q", run_snip)"""
