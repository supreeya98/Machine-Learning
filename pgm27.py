# Predict on mesh grid with best k
# Z = best_knn.predict(np.c_[xx.ravel(), yy.ravel()])
# Z = Z.reshape(xx.shape)
# # Plot decision boundary
# plt.figure(figsize=(8, 6))
# plt.contourf(xx, yy, Z, cmap=plt.cm.coolwarm, alpha=0.3)
# sns.scatterplot(x=X_scaled[:, 0], y=X_scaled[:, 1], hue=y, palette="Set1", edgecolor='k')
# plt.title(f"Decision Boundary with Best k = {best_k}")
# plt.xlabel("Feature 1 (scaled)")
# plt.ylabel("Feature 2 (scaled)")
# plt.grid(True)
# plt.show()

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.neighbors import KNeighborsClassifier

# Generate data
X, y = make_moons(n_samples=200, noise=0.2, random_state=42)

# Train KNN
best_knn = KNeighborsClassifier(n_neighbors=5)
best_knn.fit(X, y)

# Create meshgrid
h = 0.02
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(
    np.arange(x_min, x_max, h),
    np.arange(y_min, y_max, h)
)

# Predict
Z = best_knn.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

# Plot
plt.contourf(xx, yy, Z, alpha=0.3)
plt.scatter(X[:, 0], X[:, 1], c=y, edgecolor='k')
plt.show()
