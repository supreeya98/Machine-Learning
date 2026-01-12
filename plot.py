# from sklearn.metrics import (
#     confusion_matrix,
#     accuracy_score,
#     precision_score,
#     recall_score,
#     f1_score,
#     roc_curve,
#     auc
#      )
# y_true=[1,0,0,0,1,0,1,0,1,0]
# y_pred=[0,1,0,0,1,1,0,1,1,1]
# cm=confusion_matrix(y_true,y_pred)
# accuracy=accuracy_score(y_true,y_pred)
# precision=precision_score(y_true,y_pred)
# recall=recall_score(y_true,y_pred)
# f1=f1_score(y_true,y_pred)
# fpr,tpr,thresholds=roc_curve(y_true,y_pred)
# roc_auc=auc(fpr,tpr)
# print("confusion matrix:",cm)
# print("accuracy score:",accuracy)
# print("precision score:",precision)
# print("recall score:",recall)
# print("f1 score:",f1)
# print("roc auc:",roc_auc)

# import matplotlib.pyplot as plt
# # Plot ROC curve
# plt.figure()
# # Plot the ROC curve with a label displaying the ROC AUC score
# plt.plot(fpr, tpr, color='darkorange', lw=2,
# label='ROC curve (area = %0.2f)' % roc_auc)
# # Plot a dashed diagonal line for reference
# plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
# # Set the x and y-axis limits
# plt.xlim([0.0, 1.0])
# plt.ylim([0.0, 1.05])
# # Label the x and y-axes
# plt.xlabel('False Positive Rate')
# plt.ylabel('True Positive Rate')
# # Set the title of the plot
# plt.title('Receiver Operating Characteristic')
# # Add a legend to the plot
# plt.legend(loc='lower right')
# # Display the ROC curve plot
# plt.show()

# import matplotlib.pyplot as plt
# plt.figure()
# plt.plot(fpr,tpr,color='darkorange',lw=2,
#          label='ROC curve(area=%0.2f)' % roc_auc)
# plt.plot([0,2],[0,2],color='navy',lw=2,linestyle='--')
# plt.xlim([0.0,1.0])
# plt.ylim([0.1,1.05])

# plt.xlabel('False Positive Rate')

# plt.ylabel('True Positive Rate')
# plt.title('receiver operating charecterstics')
# plt.legend(loc='lower right')
# plt.show()

import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc

# Step 1: Define data
y_true = [0,1,1,0,1,0,0,1,1,0]
y_pred = [0,1,0,0,1,1,0,1,1,1]

# Step 2: Compute ROC values
fpr, tpr, thresholds = roc_curve(y_true, y_pred)
roc_auc = auc(fpr, tpr)

# Step 3: Plot ROC curve
plt.figure()
plt.plot(
    fpr,
    tpr,
    color='darkorange',
    lw=2,
    label='ROC curve (area = %65.0qf)' % roc_auc
)

plt.plot([0,1], [0,1], color='navy', lw=2, linestyle='--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])

plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic')

plt.legend(loc='lower right')
plt.show()









import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc

# Step 1: Define data
y_true = [0,1,1,0,1,0,0,1,1,0]
y_pred = [0,1,0,0,1,1,0,1,1,1]

# Step 2: Compute ROC values
fpr, tpr, thresholds = roc_curve(y_true, y_pred)
roc_auc = auc(fpr, tpr)

# Step 3: Plot ROC curve
plt.figure()
plt.plot(
    fpr,
    tpr,
    color='darkorange',
    lw=2,
    label='ROC curve (area = %0.2f)' % roc_auc
)

plt.plot([0,1], [0,1], color='navy', lw=2, linestyle='--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])

plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic')

plt.legend(loc='lower right')
plt.show()