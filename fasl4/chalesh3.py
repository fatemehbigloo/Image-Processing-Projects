
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

np.random.seed(42)
images = []
labels = []

for i in range(5):
    image = np.random.randint(210, 256, (20, 20))
    images.append(image)
    labels.append("Bright")

for i in range(5):
    image = np.random.randint(0, 50, (20, 20))
    images.append(image)
    labels.append("Dark")

images = np.array(images)
labels = np.array(labels)

X = np.array([image.flatten() for image in images])
y = labels
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = KNeighborsClassifier(n_neighbors=1)
model.fit(X_train, y_train)

test_image = np.full((20, 20), 210)
test_image_flat = test_image.flatten().reshape(1, -1)
prediction = model.predict(test_image_flat)

print("count all of img : ", len(images))
print("dget img", images[0].shape)
print("count of img fiture", X.shape[1])
print("count training data", len(X_train))
print("count test data", len(X_test))

print("\n average light of img",
    np.mean(test_image))

print("دسته پیش‌بینی‌شده:", prediction[0])
