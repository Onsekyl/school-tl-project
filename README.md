# Telecommunication and Machine Learning Project
> [!IMPORTANT]
> IN PROGRESS

1. Collect acceleration data with GY-61 ADXL335 accelerometer and Nordic Semiconductor's nRF5340DK dev kit.
2. Send the data to Raspberry Pi 3 using Bluetooth Low Energy.
3. Raspberry Pi 3 forwards the data to a MySQL database which is located at the linux server in a campus network.
4. Fetch the collected orientation/acceleration data to a PC and use it for machine learning (Python, K-Means algorithm, Random Forest Algorithm).
5. The end goal for the model is to recognise the correct orientation from the data.

# Architecture
<img width="2064" height="1704" alt="tl-project-architecture-diagram drawio (1)" src="https://github.com/user-attachments/assets/467bfd98-2f25-47df-a355-b7bf08d1e22c" />
TODO: INSERT THE FINAL ARCHITECTURE DIAGRAM

# Core Components
- Nordic Semiconductor's nRF5340DK
- Raspberry Pi 3
- GY-61 ADXL335 accelerometer
- Linux server with the MySQL database
- End PC for the machine learning work

# Used Telecommunication Protocols
- Bluetooth Low Energy
- TCP over HTTP
- Ethernet
- Wi-Fi (end PC connection to the campus network)


# Sensor data converted to a waveform
<img width="2384" height="1482" alt="image" src="https://github.com/user-attachments/assets/519a9b01-2dba-400a-b70b-465b56a12286" />





# Kmeans
Kmeans starts with data, either test data or actual sensor data. We have 100 rows of data per file and use the .csv format to store the data. The csv file has 5 columns, id, groupid, x, y, z and direction and looks like this:

### Csv data file
<img width="448" height="587" alt="Screenshot 2026-12-04 at 12 01 22" src="https://github.com/user-attachments/assets/1d005a2d-110a-4d85-980c-da2c0f5301e5" />

---

When we have imported the data they are used as clusters:

### Clusters
<img width="1914" height="1510" alt="image" src="https://github.com/user-attachments/assets/e1a49449-b2a5-417f-8093-0a0cffbd452f" />

---

When we have the clusters we can start calculating the center points (centroids), we appoint the center points randomly on the first round and calculate closest clusters using Euclidean distance formula:

<img width="870" height="198" alt="image" src="https://github.com/user-attachments/assets/78774d75-d013-434c-a2f0-3060c16511c5" />

---

After the first round, some of the center points might not win any clusters at all, we fixed this by setting a minimum winpoints a center point should have to 75. We loop the calculation until every center point has won atleast 75 points:

### Every center point has won atleast 75 points
<img width="896" height="212" alt="image" src="https://github.com/user-attachments/assets/ce76a386-24d5-447f-a08f-b5d888492543" />

---
Now the centroids should be centered to clusters, cannot expect perfect result since the data isn't perfect:

<img width="1846" height="1494" alt="image" src="https://github.com/user-attachments/assets/cbe28c19-f6b7-4610-a78a-60a41447a436" />

---

The next step we did is we wrote the same algorithm to Nordic Semiconductors NRF5340DK and made a confusion matrix, we read the data from the nrf using Python PySerial and display the matrix using matplotlib:
# Confusion matrix from Nordic kit's kmeans algorithm, plotted with python matplotlib
<img width="952" height="1036" alt="image" src="https://github.com/user-attachments/assets/3e08db7a-1df2-411d-9c8f-6377fa53e4cd" />

# Random Forest
We also made an random forest algorithm for the same data, 100 measurement per csv file, X,Y,Z axis and the data looks the same:
### Csv data file
<img width="448" height="587" alt="Screenshot 2026-12-04 at 12 01 22" src="https://github.com/user-attachments/assets/1d005a2d-110a-4d85-980c-da2c0f5301e5" />

---

First step is to split the data X,Y,Z goes on x_data and labels go on y_data. 

---

Then we train and create the forest, we have 10 trees which have depth 4.2 axes per split, we draw a bootstrap of 600 rows and build a decision tree on that sample and at each node it picks 2 random axes and run find_best_split and in the function we call gini_impurity. It keeps the axis with the higher gain, sends rows with value < threshold left and the rest right, and recurses. The whole left branch is built down to its leaves before the right branch starts. A node becomes a leaf when depth 4 is reached, when all labels are the same, or when no split gives any gain. The leaf stores the most common label. Then we call export_to_c script which generates a .h file which contains values for the decision tree, so we can do the random forest on Nordic NRF5340DK.

---

Then we import the .h to Nordic NRF5340DK and train a forest. We do this with the Nordics push button and GY-61 sensor. When button is pushed we take 100 measurements and train the forest by comparing the measurements to the .h file's values and make decisions based on that. Then we generate a confusion matrix and read it with python's PySerial and plot a confusion matrix using matplotlib.

### Confusion matrix from Nordic kit's random forest algorithm, plotted with python matplotlib
<img width="1051" height="1036" alt="image" src="https://github.com/user-attachments/assets/335a2c98-ae2b-411d-a4fc-b0752ac3290a" />

# Extras

Our extra assignment was to collect Z axis acceleration and use it to determine eg. if excavator driver's bench was moving up and down too fast. This is important since if the bench accelerates too fast it can cause back pain and other problems for the driver. We solved this by collecting acceleration data, running it through a random forest algorithm to determine if the acceleration is too fast, we did 3 groups of measurement one where the acceleration is slow which is not dangerous, a measurement where the movement is on the normal level and one where the acceleration is dangerous.

According to https://www.hseblog.com/whole-body-vibration/, EU exposure action value for acceleration is 0.5m/s^2 and hard legal ceiling value is 1.15m/s^2 here's a visualization of how the force affects the driver:
### Visualization https://www.hseblog.com/whole-body-vibration/
<img width="1412" height="1708" alt="image" src="https://github.com/user-attachments/assets/54235a3b-d125-438f-a235-77916a329e20" />

---

### Sensor data collection
We collected the data using NRF5340DK and GY-61 accelerometer, and transfered the data to the computer via BLE. The data has 3 labels (groups) and inside each one there are 5 measurements. 1 measurement is approximately 1 second long and creates a .csv file that is 4400 lines long. The data looks like this:

### Data
<img width="460" height="1164" alt="image" src="https://github.com/user-attachments/assets/1f654786-99d1-464d-bb9f-4a80bf99ee38" />




