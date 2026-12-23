
import cv2
import numpy as np
import time
import os

from sklearn.neural_network import MLPClassifier


# ==========================================
def create_image(size, brightness, gradient):
    image = np.zeros((size, size), dtype=np.uint8)
    for i in range(size):
        for j in range(size):
            value = brightness + gradient * (j / size)
            image[i, j] = np.clip(value, 0, 255)
    return image
images = []
labels = []
for i in range(5):
    images.append(create_image(30, 150 + i * 10, 20 + i * 5))
    labels.append(1)
for i in range(5):
    images.append(create_image(30, 20 + i * 10, 15 + i * 5))
    labels.append(0)
X = np.array(images)
y = np.array(labels)
print("تعداد تصاویر:", len(X))
print("تعداد تصاویر روشن:", sum(y == 1))
print("تعداد تصاویر تاریک:", sum(y == 0))
X_train = X.reshape(len(X), -1) / 255.0
model = MLPClassifier(
    hidden_layer_sizes=(32, 16),
    max_iter=1000,
    random_state=42
)
model.fit(X_train, y)
print("مدل با موفقیت آموزش داده شد!")


# ==========================================
for size in [30, 100]:
    resized_images = []
    for image in images:
        resized = cv2.resize(image, (size, size))
        if size != 30:
            resized = cv2.resize(resized, (30, 30))
        resized_images.append(resized.flatten() / 255.0)
    resized_images = np.array(resized_images)
    start = time.time()
    predictions = model.predict(resized_images)
    end = time.time()
    print("\nResolution:", size, "x", size)
    print("Predictions:", predictions)
    print("Execution time:", end - start, "seconds")


# ==========================================
output_dir = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(output_dir, "my_image.jpg")
image = cv2.imread(image_path)
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (30, 30))
    test_image = resized.flatten().reshape(1, -1) / 255.0
    result = model.predict(test_image)
    if result[0] == 1:
        print("تصویر روشن است.")
    else:
        print("تصویر تاریک است.")
else:
    print("تصویر پیدا نشد!")
    print("مسیر:", image_path)
