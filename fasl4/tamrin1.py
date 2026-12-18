
from sklearn.tree import DecisionTreeClassifier

X = [[1], [2], [3], [4]]
y = [0, 1, 0, 1]
model = DecisionTreeClassifier()
model.fit(X, y)

number = [[5]]
prediction = model.predict(number)

if prediction[0] == 0:
    print("is odd")
else:
    print("is even")
