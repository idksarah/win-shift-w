from PIL import Image, ImageGrab
import pytesseract
import pyperclip

raw_image = ImageGrab.grabclipboard()
image = raw_image.copy().convert("RGB")

if image:
    print(image.mode)
    text = pytesseract.image_to_string(image)
    markdown = f"{text.strip()}"
    pyperclip.copy(markdown)
    print('copied markdown to clipboard')
else:
    print("nothin")