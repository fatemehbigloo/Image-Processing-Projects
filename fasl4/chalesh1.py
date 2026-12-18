
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

X = np.array([
    [20, 30],
    [25, 40],
    [30, 35],
    [35, 50],
    [40, 45],
    [45, 55],
    [120, 150],
    [130, 160],
    [140, 170],
    [150, 180],
    [160, 190],
    [170, 200]
])
y = np.array([
    0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("count training data : ", len(X_train))
print("count test data : ", len(X_test))
print("برچسب واقعی: ", y_test)
print("پیش‌بینی مدل: ", y_pred)
print("accuracy : ", accuracy * 100, "%")

new_sample = np.array([[45, 180]])
prediction = model.predict(new_sample)

if prediction[0] == 0:
    print("simple new img")
else:
    print("hard new img")
