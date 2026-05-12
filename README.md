Folder structure:
BTP2_Fall_Detection/
│
├── README.md
├── requirements.txt
│
├── docs/
│   ├── BTP2_MSE_PPT.pdf
│   ├── BTP2_MSE_Progress_Report.pdf
│   ├── BTP2_REF_PAPER_1.pdf
│   ├── BTP2_REF_PAPER_2.pdf
│   └── rough_writeup.jpg
│
├── data/
│   ├── synthetic_sample_data/
│   ├── imu_data.csv
│   └── windowed_dataset.csv
│
├── training/
│   ├── synthetic_test_ver1.ipynb
│   ├── synthetic_test_ver2.ipynb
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
│   ├── prediction_sketch/
│   ├── prediction_test_sketch/
│   ├── MPU6050_DMP6_labelling/
│   └── connection_test/
│       └── Connection_MPU6050_ESP32.ino
│
└── assets/
    └── demo_video.mp4

recommended environment: python 3.11
