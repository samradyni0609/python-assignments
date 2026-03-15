import numpy as np
from sklearn.metrics import confusion_matrix

actual = [1,1,1,1,0,0,0,0]
predicted = [1,1,0,1,0,1,0,0]

cm = confusion_matrix(actual, predicted)

TN, FP, FN, TP = cm.ravel()

print("TP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)