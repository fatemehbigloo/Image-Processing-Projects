
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

X = np.array([
    [15, 10], [20, 15], [25, 20], [30, 25], [35, 20],
    [40, 30], [45, 25], [50, 35], [55, 30], [60, 40],

    [100, 70], [105, 75], [110, 80], [115, 85], [120, 90],
    [125, 95], [130, 100], [135, 90], [140, 105], [145, 110],

    [190, 140], [195, 145], [200, 150], [205, 155], [210, 160],
    [215, 165], [220, 170], [225, 175], [230, 180], [235, 185]
])

y = np.array(
    ["تاریک"] * 10 +
    ["متوسط"] * 10 +
    ["روشن"] * 10
)

print("تعداد کل نمونه‌ها:", len(X))

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42,
    stratify=y
)

print("تعداد داده‌های آموزش:", len(X_train))
print("تعداد داده‌های آزمون:", len(X_test))

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nنتایج پیش‌بینی داده‌های آزمون:")
for actual, predicted in zip(y_test, y_pred):
    print("واقعی:", actual, "| پیش‌بینی:", predicted)

print("\nAccuracy مدل:", accuracy * 100, "%")

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test, y_pred,
    labels=["تاریک", "متوسط", "روشن"]
))

new_sample = np.array([[135, 90]])
new_prediction = model.predict(new_sample)

print("\nویژگی‌های نمونه جدید:", new_sample[0])
print("کلاس پیش‌بینی‌شده:", new_prediction[0])
