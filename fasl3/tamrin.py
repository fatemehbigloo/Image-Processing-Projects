#========================tamrin1=============================================
import cv2, os

output_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(output_dir, "img.jpg")
img = cv2.imread(image_path)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("gray.jpg", gray)
cv2.imshow("Gray Image", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite(os.path.join(output_dir, "gray.jpg"), gray)

#========================tamrin2=============================================
resized = cv2.resize(img, (400, 400))
crop = resized[100:300, 100:300]
cv2.imshow("Crop Result", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()
resized = cv2.resize(img, (400, 400))
crop = resized[100:300, 100:300]

cv2.imwrite(os.path.join(output_dir, "crop.jpg"), crop)

#========================tamrin3=============================================
blur = cv2.GaussianBlur(img, (5, 5), 0)
cv2.imshow("Blur", blur)
edges = cv2.Canny(img, 100, 200)
cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
blur = cv2.GaussianBlur(img, (5, 5), 0)
edges = cv2.Canny(img, 100, 200)

cv2.imwrite(os.path.join(output_dir, "blur.jpg"), blur)
cv2.imwrite(os.path.join(output_dir, "edges.jpg"), edges)

#==============================================================================
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
cv2.imshow("Threshold Result", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

cv2.imwrite(os.path.join(output_dir, "threshold.jpg"), thresh)

