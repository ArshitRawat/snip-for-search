# Snip.py - Screen Capture OCR Tool

A simple Python application that allows you to capture a portion of your screen, extract text from it using OCR (Optical Character Recognition), and automatically search Google with the extracted text.

## Features

- **Screen Capture**: Click and drag to select any area of your screen
- **OCR Text Extraction**: Automatically extracts text from the captured screenshot using Tesseract
- **Auto Google Search**: Opens a web browser and searches Google with the extracted text
- **Fullscreen Overlay**: Semi-transparent overlay covers the entire screen for easy selection

## Requirements

### Python Dependencies
- `PyQt5` - GUI framework for the overlay interface
- `pytesseract` - Python wrapper for Tesseract OCR engine
- `webbrowser` - Built-in Python module for opening web browsers

### System Dependencies
- **Tesseract OCR**: Must be installed on your system
  - Windows: Download from [GitHub Tesseract releases](https://github.com/tesseract-ocr/tesseract/releases)
  - macOS: `brew install tesseract`
  - Linux: `sudo apt-get install tesseract-ocr`

## Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd chrome-overlay
   ```

2. **Install Python dependencies**
   ```bash
   pip install PyQt5 pytesseract
   ```

3. **Install Tesseract OCR**
   - Follow the system-specific installation instructions above
   - Make sure Tesseract is added to your system PATH

## Usage

### Running the Application
```bash
python snip.py
```

### How to Use
1. Run the script - a semi-transparent black overlay will cover your entire screen
2. Click and drag to select the area you want to capture
3. Release the mouse button to capture the selected area
4. The application will:
   - Save a screenshot as `snip.png`
   - Extract text from the image using OCR
   - Print the extracted text to the console
   - Automatically open your default web browser and search Google with the extracted text

### Example Workflow
1. Run `python snip.py`
2. Select text on your screen (e.g., an error message, article title, etc.)
3. The app captures the area and extracts: "Python ValueError exception"
4. Your browser opens with Google search: `https://www.google.com/search?q=Python ValueError exception`

## File Structure

```
chrome-overlay/
├── snip.py          # Main application file
├── app.py           # Additional application file
├── snip.pyw         # Windows executable version
├── snip.png         # Last captured screenshot (generated)
├── processed.png    # Processed image (generated)
└── virtual/         # Virtual environment directory
```

## Technical Details

### Key Components
- **SnipOverlay Class**: Main QWidget that handles the fullscreen overlay
- **Mouse Events**: Capture mouse press, move, and release for area selection
- **QRubberBand**: Visual selection rectangle
- **Screen Capture**: Uses QScreen to grab the selected area
- **OCR Processing**: Tesseract extracts text from the captured image

### Configuration
- **Window Opacity**: Set to 0.3 (30% transparent)
- **Screenshot Format**: PNG
- **OCR Engine**: Tesseract with default settings

## Troubleshooting

### Common Issues

1. **"TesseractNotFoundError"**
   - Ensure Tesseract is installed and in your system PATH
   - On Windows, you may need to specify the Tesseract path:
     ```python
     pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
     ```

2. **Poor OCR Results**
   - Ensure the captured area has clear, readable text
   - Higher contrast images work better
   - Avoid capturing text that's too small

3. **No Browser Opens**
   - Check if the extracted text is empty
   - Verify your default browser is set correctly

## Future Enhancements

- [ ] Add keyboard shortcuts for quick access
- [ ] Support for multiple languages in OCR
- [ ] Image preprocessing for better OCR accuracy
- [ ] Custom search engine options
- [ ] Save extracted text to clipboard
- [ ] History of captures and searches

## License

This project is open source. Feel free to modify and distribute as needed.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

If you encounter any issues or have suggestions, please create an issue in the repository.
