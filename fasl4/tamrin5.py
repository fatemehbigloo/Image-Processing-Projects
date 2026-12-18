import numpy as np
from sklearn.neighbors import KNeighborsClassifier

bright_image = np.full((5, 5), 220)
dark_image = np.full((5, 5), 30)
#botdar
X = np.array([
    bright_image.flatten(),
    dark_image.flatten()
])
# 1 = روشن
# 0 = تاریک
y = [1, 0]
model = KNeighborsClassifier(n_neighbors=1)
model.fit(X, y)
print("bright_image :")
print(bright_image)
print("\dark_image :")
print(dark_image)
print("\n enter data", X.shape)

new_image = np.full((5, 5), 200)
new_image_flatten = new_image.flatten().reshape(1, -1)

prediction = model.predict(new_image_flatten)

if prediction[0] == 1:
    print("\nbright_image")
else:
    print("\ndark_image")