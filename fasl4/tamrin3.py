
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

X = [[1], [2], [3], [4]]
y = [0, 0, 1, 1]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.5, random_state=42
)
model = KNeighborsClassifier(n_neighbors=1)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

#mohasebeh
accuracy = accuracy_score(y_test, y_pred)


print("test : ", X_test)
print("prediction : ", y_pred)
print("accuracy : ", accuracy * 100, "%")
