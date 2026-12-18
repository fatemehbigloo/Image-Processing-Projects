
from sklearn.tree import DecisionTreeClassifier
X = [[1], [5], [10]]
y = ["small", "small", "big"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
number = [[20]]
prediction = model.predict(number)

if prediction[0] == "small":
    print(f"{number} is small")
else:
    print(f"{number} is big")
