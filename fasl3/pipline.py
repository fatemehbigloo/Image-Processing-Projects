
import cv2
import os
output_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(output_dir, "img.jpg")
img = cv2.imread(image_path)

if img is not None:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    cv2.destroyAllWindows()
    cv2.imwrite(os.path.join(output_dir, "original.jpg"), img)
    cv2.imwrite(os.path.join(output_dir, "grayscale.jpg"), gray)
    cv2.imwrite(os.path.join(output_dir, "blur.jpg"), blur)
    cv2.imwrite(os.path.join(output_dir, "edges.jpg"), edges)

    cv2.imshow("1. Original", img)
    cv2.imshow("2. Grayscale", gray)
    cv2.imshow("3. Gaussian Blur", blur)
    cv2.imshow("4. Canny Edges", edges)
    cv2.waitKey(0)
    
    print("All images saved successfully!")

else:
    print("I can't find image!")
    print("Image path:", image_path)
