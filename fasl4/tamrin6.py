import numpy as np
from sklearn.neighbors import KNeighborsClassifier

bright_image = np.full((5, 5), 220)
dark_image = np.full((5, 5), 30)

X = np.array([
    bright_image.flatten(),
    dark_image.flatten()
])
y = [1, 0]
model = KNeighborsClassifier(n_neighbors=1)
model.fit(X, y)
medium_image = np.full((5, 5), 120)

medium_flat = medium_image.flatten().reshape(1, -1)
prediction = model.predict(medium_flat)

if prediction[0] == 1:
    print("is ligt")
else:
    print("is dark")