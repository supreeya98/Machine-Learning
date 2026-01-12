# import numpy as np
# from collections import Counter
# def euclidean_distance(point1, point2):
#  return np.sqrt(np.sum((np.array(point1) - np.array(point2))**2))

# def knn_predict(training_data, training_labels, test_point, k):
#  distances = []
#  for i in range(len(training_data)):
#   dist = euclidean_distance(test_point, training_data[i])
#   distances.append((dist, training_labels[i]))
#   distances.sort(key=lambda x: x[0])
#   k_nearest_labels = [label for _, label in distances[:k]]
#  return Counter(k_nearest_labels).most_common(1)[0][0]

# training_data = [[1, 2], [2, 3], [3, 4], [6, 7], [7, 8]]
# training_labels = ['A', 'A', 'A', 'B', 'B']
# test_point = [4, 7]
# k = 4

# prediction = knn_predict(training_data, training_labels, test_point, k)
# print(prediction)
""" PART 1: Importing Libraries """
import pandas as pd
import numpy as np
from sklearn import preprocessing
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
matplotlib.style.use('ggplot')
""" PART 2: Making the data distributions """
x = pd.DataFrame({
# Distribution with lower outliers
'x1': np.concatenate([np.random.normal(20, 1, 2000), np.random.normal(1, 1, 20)]),
# Distribution with higher outliers
'x2': np.concatenate([np.random.normal(30, 1, 2000), np.random.normal(50, 1, 20)]),
})
""" PART 3: Scaling the Data """
scaler = preprocessing.RobustScaler()
robust_scaled_df = scaler.fit_transform(x)
robust_scaled_df = pd.DataFrame(robust_scaled_df, columns=['x1', 'x2'])
""" PART 4: Visualizing the impact of scaling """
fig, (ax1, ax2) = plt.subplots(ncols=2, figsize=(9, 5))
ax1.set_title('Before Scaling')
sns.kdeplot(x['x1'], ax=ax1)
sns.kdeplot(x['x2'], ax=ax1)
ax2.set_title('After Robust Scaling')
sns.kdeplot(robust_scaled_df['x1'], ax=ax2)
sns.kdeplot(robust_scaled_df['x2'], ax=ax2)
plt.tight_layout()
plt.show()