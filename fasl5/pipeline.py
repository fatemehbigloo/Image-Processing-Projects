import cv2
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

os.makedirs("dataset/normal", exist_ok=True)
os.makedirs("dataset/defective", exist_ok=True)

def create_normal_image():
    img = np.ones((50, 50), dtype=np.uint8) * 150
    noise = np.random.randint(-5, 6, (50, 50))
    img = np.clip(img.astype(np.int16) + noise, 0, 255)
    return img.astype(np.uint8)

def create_defective_image():
    img = np.ones((50, 50), dtype=np.uint8) * 150
    for i in range(5):
        x1 = np.random.randint(0, 50)
        y1 = np.random.randint(0, 50)
        x2 = np.random.randint(0, 50)
        y2 = np.random.randint(0, 50)
        cv2.line(img, (x1, y1), (x2, y2), 30, 2)
    return img

for i in range(50):
    img = create_normal_image()
    cv2.imwrite("dataset/normal/" + str(i) + ".jpg", img)

for i in range(50):
    img = create_defective_image()
    cv2.imwrite("dataset/defective/" + str(i) + ".jpg", img)

print("Dataset created successfully!")

def extract_features(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if len(img.shape) == 3 else img
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    mean_intensity = np.mean(gray)
    edge_density = np.count_nonzero(edges) / edges.size
    return [mean_intensity, edge_density]

features = []
labels = []

for i in range(50):
    img = cv2.imread("dataset/normal/" + str(i) + ".jpg")
    feature = extract_features(img)
    features.append(feature)
    labels.append(0)

for i in range(50):
    img = cv2.imread("dataset/defective/" + str(i) + ".jpg")
    feature = extract_features(img)
    features.append(feature)
    labels.append(1)

print("Features extracted successfully!")
X = np.array(features)
y = np.array(labels)


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print("Model Accuracy:", accuracy * 100, "%")

new_img = create_defective_image()
new_features = extract_features(new_img)
new_features = scaler.transform([new_features])
result = model.predict(new_features)
if result[0] == 0:
    status = "Normal"
    color = (0, 255, 0)

else:
    status = "Defective"
    color = (0, 0, 255)

print("Inspection Result:", status)
display_img = cv2.cvtColor(new_img, cv2.COLOR_GRAY2BGR)
display_img = cv2.resize(display_img, (400, 400))
cv2.rectangle(
    display_img,
    (10, 10),
    (390, 390),
    color,
    3
)
cv2.putText(
    display_img,
    status,
    (20, 45),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    color,
    2
)
cv2.imwrite("inspection_result.jpg", display_img)
cv2.imshow("Industrial Inspection", display_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

with open("final_inspection_report.txt", "w") as file:
    file.write("Industrial Inspection Report\n")
    file.write("-------=======()=======------\n")
    file.write("Total Images: 100\n")
    file.write("Normal Images: 50\n")
    file.write("Defective Images: 50\n")
    file.write("Model Accuracy: " + str(accuracy * 100) + "%\n")
    file.write("New Piece Result: " + status + "\n")

print("Report saved successfully!")
print("Project completed!")
