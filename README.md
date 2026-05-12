# ML-Based Fall Detection System using ESP32 + MPU6050
## Overview
This project is a real-time fall detection system using machine learning, built with an ESP32 microcontroller and MPU6050 motion sensor.

The system collects accelerometer and gyroscope data from the MPU6050, processes it using a trained MLPClassifier model, and detects human fall events in real time.

When a fall is detected:
- The ESP32 enters a warning state (blinking LED)
- After 3 seconds, the system escalates to emergency mode (solid LED)
- The system can be manually reset using keyboard input

# Features
- Real-time motion data acquisition
- ESP32 + MPU6050 sensor integration
- Machine learning based fall detection
- Sliding window data processing
- Trained MLPClassifier model
- Live serial communication between ESP32 and Python
- Warning and emergency alert system using LED
- Manual reset functionality
- Dataset preprocessing and training pipeline included

# Hardware Used
- ESP32 Development Board
- MPU6050 Accelerometer + Gyroscope Sensor
- LED
- Breadboard + jumper wires

# Software & Libraries
## Python
- Python 3.11 recommended
### Main Libraries
- numpy
- pandas
- scikit-learn
- pyserial
- keyboard
- joblib

## Arduino
### Libraries
- Wire.h
- I2Cdev.h
- MPU6050.h

# Project Structure
```text
BTP2_Fall_Detection/
│
├── README.md
├── requirements.txt
│
├── docs/
│   ├── BTP2_MSE_PPT.pdf
│   ├── BTP2_MSE_Progress_Report.pdf
│   ├── BTP2_REF_PAPER_1.pdf
│   └── BTP2_REF_PAPER_2.pdf
│
├── data/
│   ├── synthetic_sample_data/
│   ├── imu_data.csv
│   └── windowed_dataset.csv
│
├── training/
│   ├── synthetic_test_v1.ipynb
│   ├── synthetic_test_v2.ipynb
│   ├── train_model.py
│   └── windowing.py
│
├── model/
│   └── fall_detection_model.pkl
│
├── realtime/
│   └── realtime_predict.py
│
├── arduino/
│   └── esp32_fall_detection/
│       └── esp32_fall_detection.ino
│
└── assets/
```

# Dataset
The dataset was created manually using recorded MPU6050 motion sessions.

## Data Collected
- Accelerometer:
  - ax
  - ay
  - az
- Gyroscope:
  - gx
  - gy
  - gz

## Classes
- falling
- not-fall

# Data Collection Methodology
Sensor data was collected manually using the MPU6050 connected to the ESP32.
The ESP32 continuously streamed accelerometer and gyroscope readings over serial communication.

During recording:
- `S` was used to mark normal/non-fall activity
- `F` was used to mark fall activity

The serial output was copied and stored into CSV files for dataset generation.
Collected raw data was then processed using a custom Python windowing script.

The windowing process:
- grouped continuous motion samples into fixed-size windows
- flattened the features
- generated labeled training samples for the MLPClassifier

This processed dataset was used for model training.

## Dataset Details
- 10 recorded sessions
- 5 fall sessions
- 5 non-fall sessions
- Approximately 3300 rows per session

# Machine Learning Model
## Model Used
MLPClassifier (Multi-Layer Perceptron)

## Workflow
Raw Sensor Data
→ Windowing
→ Feature Flattening
→ Training
→ Model Export (.pkl)
→ Real-time Prediction

## Window Size
50 samples

## Accuracy Achieved
~91%

# Real-Time Detection Workflow
1. ESP32 continuously reads MPU6050 data
2. Sensor values are sent to Python over serial communication
3. Python creates sliding windows of motion data
4. The trained MLP model predicts motion state
5. If a fall is detected:
   - LED blinks for 3 seconds
   - System enters emergency mode
   - LED remains ON
6. User can press `R` to reset the system

# LED Alert States
| State | LED Behavior |
|------|------|
| Normal | OFF |
| Warning | Blinking |
| Emergency | Solid ON |

# Pin Connections
## MPU6050 → ESP32
| MPU6050 | ESP32 |
|---|---|
| VCC | 3.3V |
| GND | GND |
| SDA | GPIO21 |
| SCL | GPIO22 |

## LED
| LED | ESP32 |
|---|---|
| Positive | GPIO33 |
| Negative | GND |

# Installation
## 1. Clone Repository
```bash
git clone <repository-link>
```

## 2. Create Virtual Environment
```bash
python -m venv venv
```

## 3. Activate Environment
### Windows
```bash
venv\Scripts\activate
```

## 4. Install Dependencies
```bash
pip install -r requirements.txt
```

# Running the Project
## Step 1
Upload Arduino code to ESP32 using Arduino IDE.

## Step 2
Connect ESP32 via USB.

## Step 3
Run Python real-time prediction script.
```bash
python realtime_predict.py
```

# Controls
| Key | Function |
|---|---|
| R | Reset System |

# Important Notes
- Recommended Python Version: 3.11
- Close Arduino Serial Monitor before running Python
- Only one application can access COM port at a time
- Serial baud rate: 115200

# Future Improvements
- Buzzer and SMS alert system
- Wireless communication
- Mobile app integration
- Better dataset collection
- Deep learning based sequence models (LSTM)
- Real human activity datasets
- Battery-powered wearable implementation

# References
- MPU6050 Documentation
- ESP32 Documentation
- Scikit-learn Documentation
- Research papers included in `/docs`

# Author
B.Tech Project (BTP2)
ML-Based Fall Detection System using ESP32 and MPU6050
