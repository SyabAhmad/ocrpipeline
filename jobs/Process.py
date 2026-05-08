import cv2
import pytesseract

pytesseract.pytesseract.tesseract_cmd = "C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
# converting from image to text

def processImage(readData):
    imagedata = cv2.imread(readData)

    if imagedata is None:
        print("No Image data found...")
    
    gray = cv2.cvtColor(imagedata, cv2.COLOR_BGR2GRAY)

    filterd = cv2.bilateralFilter(gray, 6, 95,75)
    thresh = cv2.adaptiveThreshold(
        filterd, 180, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 31, 2
    )

    data = pytesseract.image_to_string(gray, lang='eng')
    return data, thresh


