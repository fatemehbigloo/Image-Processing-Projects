
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

# ساخت داده‌ها با دو ویژگی در مقیاس‌های متفاوت
# ویژگی اول: مقادیر بین 100 تا 2000
# ویژگی دوم: مقادیر بین 0 تا 1

X = np.array([
    [100, 0.1],
    [200, 0.2],
    [300, 0.3],
    [400, 0.4],
    [500, 0.5],
    [600, 0.6],
    [1200, 0.6],
    [1300, 0.7],
    [1400, 0.8],
    [1500, 0.9],
    [1800, 0.8],
    [2000, 1.0]
])

# برچسب‌ها
# 0 = class1
# 1 =  class2

y = np.array([
    0, 0, 0, 0, 0, 0,
    1, 1, 1, 1, 1, 1
])
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# regresion
model = LogisticRegression()
model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)

cm = confusion_matrix(y_test, y_pred)
print(" test data")
print(y_test)

print("\ prediction: ")
print(y_pred)

print("\ confusion_matrix: ")
print(cm)
