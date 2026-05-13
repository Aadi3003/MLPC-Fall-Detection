import serial
import numpy as np
import pandas as pd
import joblib
import time
import keyboard

# =====================================================
# LOAD MODEL
# =====================================================

print("\nLoading model...")

model = joblib.load(r"model\fall_detection_model.pkl")

print("Model loaded successfully.\n")

# =====================================================
# SERIAL SETUP
# =====================================================

COM_PORT = "COM3"
BAUD_RATE = 115200

print("Connecting to ESP32...")

ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)

time.sleep(2)

print("ESP32 connected.\n")

# =====================================================
# TEST LED IMMEDIATELY
# =====================================================

print("Testing LED...")

ser.write(b"BLINK\n")
ser.flush()

time.sleep(2)

ser.write(b"OFF\n")
ser.flush()

print("LED test complete.\n")

# =====================================================
# SETTINGS
# =====================================================

WINDOW_SIZE = 50

buffer = []

# =====================================================
# STATES
# =====================================================

FALL_LATCHED = False
WARNING_MODE = False
EMERGENCY_MODE = False

WARNING_START_TIME = 0

# =====================================================
# START
# =====================================================

print("===================================")
print(" REAL-TIME FALL DETECTION STARTED ")
print("===================================\n")

print("Press R to reset.\n")

# =====================================================
# MAIN LOOP
# =====================================================

while True:

    try:

        # =============================================
        # READ SERIAL
        # =============================================

        line = ser.readline().decode("utf-8").strip()

        if not line:
            continue

        # Ignore startup/debug lines
        if "READY" in line or "CMD:" in line:
            print(line)
            continue

        parts = line.split(",")

        if len(parts) != 7:
            continue

        # =============================================
        # PARSE DATA
        # =============================================

        try:

            timestamp, ax, ay, az, gx, gy, gz = map(float, parts)

        except:
            continue

        sample = [ax, ay, az, gx, gy, gz]

        # =============================================
        # WINDOW BUFFER
        # =============================================

        buffer.append(sample)

        if len(buffer) > WINDOW_SIZE:
            buffer.pop(0)

        # =============================================
        # ONLY PREDICT WHEN WINDOW FULL
        # =============================================

        if len(buffer) == WINDOW_SIZE:

            X = np.array(buffer).flatten()

            feature_names = []

            for i in range(WINDOW_SIZE):

                feature_names.extend([
                    f"ax_{i}",
                    f"ay_{i}",
                    f"az_{i}",
                    f"gx_{i}",
                    f"gy_{i}",
                    f"gz_{i}"
                ])

            X = pd.DataFrame([X], columns=feature_names)

            prediction = model.predict(X)[0]

            # print("Prediction:", prediction)

            # =========================================
            # FALL DETECTED
            # =========================================

            if prediction == "falling" and not FALL_LATCHED:

                print("\nFALL DETECTED")
                print("WARNING MODE ACTIVATED\n")

                FALL_LATCHED = True
                WARNING_MODE = True
                EMERGENCY_MODE = False

                WARNING_START_TIME = time.time()

                ser.write(b"BLINK\n")
                ser.flush()

            # =========================================
            # WARNING TIMER
            # =========================================

            if WARNING_MODE and not EMERGENCY_MODE:

                elapsed = time.time() - WARNING_START_TIME

                remaining = max(0, 3 - int(elapsed))

                print(f"Emergency in: {remaining}s", end="\r")

                if elapsed >= 3:

                    print("\nEMERGENCY MODE ACTIVATED\n")

                    WARNING_MODE = False
                    EMERGENCY_MODE = True

                    ser.write(b"ON\n")
                    ser.flush()

            # =========================================
            # RESET
            # =========================================

            if keyboard.is_pressed('r'):

                print("\nSYSTEM RESET\n")

                FALL_LATCHED = False
                WARNING_MODE = False
                EMERGENCY_MODE = False

                ser.write(b"OFF\n")
                ser.flush()

                buffer.clear()

                time.sleep(1)

    except Exception as e:

        print("ERROR:", e)