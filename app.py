from PyQt5.QtWidgets import QApplication, QWidget, QShortcut 
from PyQt5.QtGui import QKeySequence, QPainter, QColor, QPen 
from PyQt5.QtCore import Qt, QPoint, QRect, QTimer 
from PIL import ImageGrab, Image 
import pytesseract 
import sys 
import cv2 
import os 
class SnipOverlay(QWidget): 
    def __init__(self): 
        super().__init__() 
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint) 
        self.setAttribute(Qt.WA_TranslucentBackground) 
        self.showFullScreen() 
        self.start_point = None 
        self.end_point = None 

    def mousePressEvent(self, event): 
        self.start_point = event.pos() 
        self.end_point = self.start_point 
        self.update() 

    def mouseMoveEvent(self, event): 
        if self.start_point: 
            self.end_point = event.pos() 
            self.update()
            
    def mouseReleaseEvent(self, event): 
        self.end_point = event.pos() 
        self.update() 
        self.hide() 
        QTimer.singleShot(100, self.capture_and_close) 
    
    def capture_and_close(self): 
        rect = QRect(self.start_point, self.end_point).normalized() 
        top_left = self.mapToGlobal(rect.topLeft())
        bottom_right = self.mapToGlobal(rect.bottomRight()) 
        bbox = (top_left.x(), top_left.y(), bottom_right.x(), bottom_right.y()) 
        img = ImageGrab.grab(bbox=bbox) 
        img.save("snip.png") 
        print("Snip saved as snip.png") 
        result = extract_text_from_snip() 
        self.close() 
    
    def start_snip(self): 
        print("Snip overlay shown") 
        self.show() 
    
    def paintEvent(self, event): 
        painter = QPainter(self) 
        color = QColor(0, 0, 0, 150) # Black with 150 alpha (out of 255) for semi-transparency 
        painter.fillRect(self.rect(), color) 
        if self.start_point and self.end_point: 
            rect = QRect(self.start_point, self.end_point) 
            pen = QPen(QColor(0, 180, 255), 2) # Bright blue border painter.setPen(pen) 
            painter.setBrush(QColor(0, 180, 255, 50)) # Transparent fill 
            painter.drawRect(rect.normalized()) # normalized() fixes inverted coords 
            
class MainApp(QWidget): 
    def __init__(self): 
        super().__init__() 
        self.overlay = SnipOverlay() # Set up the shortcut for Ctrl+Shift+Q 
        self.shortcut = QShortcut(QKeySequence("Ctrl+Shift+Q"), self) 
        self.shortcut.activated.connect(self.show_overlay) 
        def show_overlay(self): print("Hotkey triggered — showing overlay") 
        self.overlay.start_snip() 

def preprocess_image(image_path): 
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE) # 1) Upscale (UI fonts are small) 
    h, w = img.shape[:2] 
    img = cv2.resize(img, (w*3, h*3), interpolation=cv2.INTER_CUBIC) # 2) Light denoise (preserve edges) 
    img = cv2.medianBlur(img, 3) # 3) If it’s light text on dark background, invert 
    if img.mean() < 127: 
        img = cv2.bitwise_not(img) # 4) Adaptive threshold (robust for screenshots) 
        img = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 15) 
        processed_path = "processed.png" 
        cv2.imwrite(processed_path, img) 
        return processed_path 
    
def extract_text_from_snip(image_path="snip.png"): 
        processed_path = preprocess_image(image_path) 
        cfg = r'--oem 3 --psm 6 -c preserve_interword_spaces=1 -c user_defined_dpi=300' 
        text = pytesseract.image_to_string(Image.open(processed_path), config=cfg, lang='eng') 
        print("Extracted Text:\n", text) 
        return text 
    
    
if __name__ == "__main__": 
    app = QApplication(sys.argv) 
    main_win = MainApp() 
    sys.exit(app.exec_())