
import cv2

img = cv2.imread("image.jpg")
if img is not None:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    cv2.imshow("1. Original", img)
    cv2.imshow("2. Grayscale", gray)
    cv2.imshow("3. Gaussian Blur", blur)
    cv2.imshow("4. Canny Edges", edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("i can`t find img")
