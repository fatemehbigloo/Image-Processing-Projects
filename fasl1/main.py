
import sys
import cv2
import numpy as np
from tkinter import Tk, filedialog
import os


root = Tk()
root.withdraw()

path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[
        ("Image Files", "*.jpg *.jpeg *.png *.bmp")
    ]
)

root.destroy()

if not path:
    sys.exit("No image selected!")




img = cv2.imread(path)

if img is None:
    sys.exit("Error: Cannot read image!")

print("Image Size:", img.shape)

print("Image Type:", img.dtype)

resized = cv2.resize(img, (400, 400))

annotated = img.copy()

height, width = img.shape[:2]

cv2.rectangle(
    annotated,
    (50, 50),
    (min(200, width - 1), min(200, height - 1)),
    (0, 255, 0),
    2
)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 50, 100)

blur = cv2.GaussianBlur(img, (5, 5), 0)

crop = img[
    height // 4 : 3 * height // 4,
    width // 4 : 3 * width // 4
]

output_folder = "output_images"
os.makedirs(output_folder, exist_ok=True)
cv2.imwrite(os.path.join(output_folder, "original.jpg"), img)
cv2.imwrite(os.path.join(output_folder, "resized.jpg"), resized)
cv2.imwrite(os.path.join(output_folder, "rectangle.jpg"), annotated)
cv2.imwrite(os.path.join(output_folder, "grayscale.jpg"), gray)
cv2.imwrite(os.path.join(output_folder, "edges.jpg"), edges)
cv2.imwrite(os.path.join(output_folder, "blur.jpg"), blur)
cv2.imwrite(os.path.join(output_folder, "crop.jpg"), crop)
print("All images saved successfully!")


cv2.imshow("Original Image", img)
cv2.imshow("Resize", resized)
cv2.imshow("Rectangle & Box", annotated)
cv2.imshow("Grayscale", gray)
cv2.imshow("Edge Detection", edges)
cv2.imshow("Blurring", blur)
cv2.imshow("Crop", crop)

cv2.waitKey(0)
cv2.destroyAllWindows()

