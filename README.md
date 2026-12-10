# Telecommunication and Machine Learning Project
We had two different main goals:
1. The course's original: Detect accelerometer's orientation with K-means and random forest algorithms.
2. The extra: Detect Whole Body Vibration (WBV) level with random forest algorithm.

# The Original Goal: Orientation detection
1. Collect orientation (both up and down for x, y, and z) data with GY-61 ADXL335 accelerometer and Nordic Semiconductor's nRF5340DK dev kit.
2. Send the data to Raspberry Pi 3 using Bluetooth Low Energy.
3. Raspberry Pi 3 forwards the data to a MySQL database which is located at the linux server in a campus network.
4. Fetch the collected orientation/acceleration data and form decision structures with K-means and random forest algorithms (Python script on a PC).
5. Use generated decision structures with Nordic DK to predict the accelerometer orientation locally after the measurements.

## Core Components
- Nordic Semiconductor's nRF5340DK
- Raspberry Pi 3
- GY-61 ADXL335 accelerometer
- Linux server with the MySQL database
- End PC for the machine learning work

## Used Telecommunication Protocols
- Bluetooth Low Energy
- TCP over HTTP
- Ethernet
- Wi-Fi (end PC connection to the campus network)

## Architecture Diagram
<img width="2064" height="1704" alt="architecture drawio" src="https://github.com/user-attachments/assets/932a5799-b571-4b84-a705-3997e4e7c001" />

## Kmeans
Kmeans starts with data, either test data or actual sensor data. We have 100 rows of data per file and use the .csv format to store the data. The csv file has 5 columns, id, groupid, x, y, z and direction and looks like this:

## Csv data file
<img width="448" height="587" alt="Screenshot 2026-12-04 at 12 01 22" src="https://github.com/user-attachments/assets/1d005a2d-110a-4d85-980c-da2c0f5301e5" />

## Clusters
When we have imported the data they are used as clusters:
<img width="1914" height="1510" alt="image" src="https://github.com/user-attachments/assets/e1a49449-b2a5-417f-8093-0a0cffbd452f" />

---
When we have the clusters we can start calculating the center points (centroids), we appoint the center points randomly on the first round and calculate closest clusters using Euclidean distance formula:
<img width="870" height="198" alt="image" src="https://github.com/user-attachments/assets/78774d75-d013-434c-a2f0-3060c16511c5" />

---
After the first round, some of the center points might not win any clusters at all, we fixed this by setting a minimum winpoints a center point should have to 75. We loop the calculation until every center point has won atleast 75 points:

## Every center point has won atleast 75 points
<img width="896" height="212" alt="image" src="https://github.com/user-attachments/assets/ce76a386-24d5-447f-a08f-b5d888492543" />

---
Now the centroids should be centered to clusters, cannot expect perfect result since the data isn't perfect:

<img width="1846" height="1494" alt="image" src="https://github.com/user-attachments/assets/cbe28c19-f6b7-4610-a78a-60a41447a436" />

---
The next step we did is we wrote the same algorithm to Nordic Semiconductors NRF5340DK and made a confusion matrix, we read the data from the nrf using Python PySerial and display the matrix using matplotlib:
## Confusion matrix from Nordic kit's kmeans algorithm, plotted with python matplotlib
<img width="952" height="1036" alt="image" src="https://github.com/user-attachments/assets/3e08db7a-1df2-411d-9c8f-6377fa53e4cd" />

## Random Forest
We also made an random forest algorithm for the same data, 100 measurement per csv file, X,Y,Z axis and the data looks the same:
## Csv data file
<img width="448" height="587" alt="Screenshot 2026-12-04 at 12 01 22" src="https://github.com/user-attachments/assets/1d005a2d-110a-4d85-980c-da2c0f5301e5" />

---
First step is to split the data X,Y,Z goes on x_data and labels go on y_data. 

---
Then we train and create the forest, we have 10 trees which have depth 4.2 axes per split, we draw a bootstrap of 600 rows and build a decision tree on that sample and at each node it picks 2 random axes and run find_best_split and in the function we call gini_impurity. It keeps the axis with the higher gain, sends rows with value < threshold left and the rest right, and recurses. The whole left branch is built down to its leaves before the right branch starts. A node becomes a leaf when depth 4 is reached, when all labels are the same, or when no split gives any gain. The leaf stores the most common label. Then we call export_to_c script which generates a .h file which contains values for the decision tree, so we can use the random forest on Nordic NRF5340DK.

---
Then we import the .h file to Nordic NRF5340DK so we can compare measurements directly with the trained decision tree. Then we generate a confusion matrix and read it with python's PySerial and plot a confusion matrix using matplotlib.

## Confusion matrix from Nordic kit's random forest algorithm, plotted with python matplotlib
<img width="1051" height="1036" alt="image" src="https://github.com/user-attachments/assets/335a2c98-ae2b-411d-a4fc-b0752ac3290a" />

# The Extra Goal: Whole Body Vibration Level Detection
## TLDR Description
1. Collect the vibration level (minor, medium, and high) data with GY-61 ADXL335 accelerometer and Nordic Semiconductor's nRF5340DK dev kit.
2. Send the data to a PC using Bluetooth Low Energy.
4. Form decision structures with random forest algorithms (Python script on a PC).
5. Use generated decision structures with Nordic DK to predict the vibration level locally after the measurements.

## Sensor data converted to a waveform (axes sum)
<img width="952" height="1036" alt="image" src="https://github.com/user-attachments/assets/103ba01f-f85f-473d-b05c-8f603a6a5842" />

Our extra assignment was to collect the whole body vibration data and use it to determine eg. if excavator driver's bench is inflicting too great forces on the driver. This is important since if the bench accelerates too fast it can cause back pain and other problems for the driver. We solved this by collecting acceleration data, running it through a random forest algorithm to determine if the acceleration is too fast, we did 3 groups of measurement one where the acceleration is minor which is not dangerous, a measurement where the movement is on the medium level and one where the acceleration is dangerous level (high).

According to https://www.hseblog.com/whole-body-vibration/, EU exposure action value for acceleration is 0.5m/s^2 and hard legal ceiling value is 1.15m/s^2 average during the standard 8 hour work day. Here's a visualization of how the force affects the driver:
## Visualization https://www.hseblog.com/whole-body-vibration/
<img width="1412" height="1708" alt="image" src="https://github.com/user-attachments/assets/54235a3b-d125-438f-a235-77916a329e20" />

## Sensor data collection
We collected the data using NRF5340DK and GY-61 accelerometer, and transfered the data to the computer via BLE. The data has 3 labels (groups) and inside each one there are 5 measurements. 1 measurement is approximately 1 second long and creates a .csv file that is 4400 lines long. The data looks like this:

## Data before summing
<img width="460" height="1164" alt="image" src="https://github.com/user-attachments/assets/1f654786-99d1-464d-bb9f-4a80bf99ee38" />

## Random forest
The extra's random forest implementation is derived from the original. Instead of the 3D-space parameters, the input features; min, max and standard deviation is calculated from the sum of x, y, and z axes during an one second measurement (4400 measurements). Those features are then used to train the decision structure with a Python script, which is again exported as a .h file, and imported to the Nordic DK. Then the Nordic DK can compare freshly made one second measurements directly to the decision structure after calculating the same features (min, max, standard deviation) for them.

## Data after summing
<img width="177" height="417" alt="image" src="https://github.com/user-attachments/assets/066874dc-1748-4010-a4b3-70b236fc935b" />

## End result of the extras presented via confusion matrix
Here are five one second measurements per category made with the Nordic DK. The measurements are compared with the decision structure imported into the DK, which also creates the confusion matrix array that is printed to a serial port afterwards, where from a Python script reads it and generates the following confusion matrix plot using matplotlib:
<img width="1102" height="1036" alt="image" src="https://github.com/user-attachments/assets/7b1bf437-9eb3-4201-89f4-4b21d9453310" />



