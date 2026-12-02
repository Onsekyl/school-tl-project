import numpy as np
import matplotlib.pyplot as plt
import serial as serial
import sys
import seaborn as sns
import tensorflow as tf
from sklearn import metrics

matrix = np.zeros((6,6))
actual = np.random.randint(0,6,size=1000)
predicted = np.random.randint(0,6,size=1000)

def ReadData():
    # MAC-address on Linux/Windows and UUID on Mac (Darwin).
    if sys.platform == "darwin":
        ser = serial.Serial()
        ser.port = '/dev/ttyUSB1'
        ser.open()
        ser.read() 
    else:
        ser = serial.Serial()
        ser.port = 'COM1'
        ser.open()
        ser.read() 



confusion_matrix = metrics.confusion_matrix(actual, predicted)

cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix = confusion_matrix, display_labels = [0, 1, 2, 3, 4 ,5])

cm_display.plot()
plt.show()






# confusion_mtx = tf.math.confusion_matrix(y_true, y_pred)
# plt.figure(figsize=(10, 8))
# sns.heatmap(confusion_mtx,
#             xticklabels=label_names,
#             yticklabels=label_names,
#             annot=True, fmt='g')
# plt.xlabel('Prediction')
# plt.ylabel('Label')
# plt.show()