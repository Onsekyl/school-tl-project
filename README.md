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

# Confusion matrix from Nordic kit's kmeans algorithm, plotted with python matplotlib
<img width="952" height="1036" alt="image" src="https://github.com/user-attachments/assets/3e08db7a-1df2-411d-9c8f-6377fa53e4cd" />

# Confusion matrix from Nordic kit's random forest algorithm, plotted with python matplotlib
<img width="1051" height="1036" alt="image" src="https://github.com/user-attachments/assets/335a2c98-ae2b-411d-a4fc-b0752ac3290a" />
