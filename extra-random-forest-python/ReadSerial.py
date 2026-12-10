import numpy as np
import matplotlib.pyplot as plt
import serial
import sys
from sklearn import metrics

matrix = np.zeros((3,3))
received = [None] * 10


def ReadData():
    # MAC-address on Linux/Windows and UUID on Mac (Darwin).
    if sys.platform == "darwin":
        ser = serial.Serial('/dev/ttyUSB1', 115200, timeout=None)
        print(f"Connected to {ser.name}")

        for i in range(9):
            received[i] = ser.readline()
            # print(received[i].decode('utf-8').strip())
        ser.close()
        
    else:
        ser = serial.Serial('COM14', 115200, timeout=None)
        print(f"Connected to {ser.name}")

        for i in range(9):
            received[i] = ser.readline()
            # print(received[i].decode('utf-8').strip())
        ser.close()


def ParseCM():
    for j in range(3, 6):
        i = j-3
        for k in range(len(matrix[i])):
            matrix[i][k] = np.int_(received[j].split()[k+1])

    # print(matrix)


def displayCM():
    cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix = matrix, display_labels =
                                            ['x up', 'x down', 'y up', 'y down', 'z up' ,'z down'])

    cm_display.plot(values_format='.0f')
    plt.show()


ReadData()
ParseCM()
displayCM()
