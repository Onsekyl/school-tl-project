# Telecommunication and Machine Learning Project
> [!IMPORTANT]
> IN PROGRESS

1. Collect acceleration data with GY-61 ADXL335 accelerometer and Nordic Semiconductor's nRF5340DK dev kit.
2. Send the data to Raspberry Pi 3 using Bluetooth Low Energy.
3. Raspberry Pi 3 forwards the data to a MySQL database which is located at the linux server in a campus network.
4. Fetch the collected orientation/acceleration data to a PC and use it for machine learning (Python, K-Means algorithm).
5. The end goal for the model is to recognise the correct orientation from the data.

# Architecture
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

# Confusion matrix from Nordic kit's random forest algorithm, plotted with python matplotlib
<img width="1051" height="1036" alt="image" src="https://github.com/user-attachments/assets/335a2c98-ae2b-411d-a4fc-b0752ac3290a" />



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








### kmeans dot cloud
 <img width="987" height="788" alt="Screenshot 2026-12-04 at 11 51 26" src="https://github.com/user-attachments/assets/43d8d114-675c-4172-8e46-9da5013854f0" />
