import pandas as pd
import numpy as np

# =========================
# LOAD CSV
# =========================

df = pd.read_csv(r"data\imu_data.csv")

# =========================
# SETTINGS
# =========================

WINDOW_SIZE = 50
STEP_SIZE = 25

# sensor columns
features = ['ax', 'ay', 'az', 'gx', 'gy', 'gz']

windowed_data = []

# =========================
# PROCESS EACH SESSION
# =========================

sessions = df['session ID'].unique()

for session in sessions:

    session_df = df[df['session ID'] == session]

    session_df = session_df.reset_index(drop=True)

    label = session_df['label'].iloc[0]

    # sliding windows
    for start in range(0, len(session_df) - WINDOW_SIZE, STEP_SIZE):

        end = start + WINDOW_SIZE

        window = session_df.iloc[start:end]

        flattened = []

        # preserve sequence order
        for _, row in window.iterrows():

            for col in features:
                flattened.append(row[col])

        flattened.append(label)

        windowed_data.append(flattened)

# =========================
# CREATE OUTPUT DATAFRAME
# =========================

column_names = []

for i in range(WINDOW_SIZE):

    for feature in features:
        column_names.append(f"{feature}_{i}")

column_names.append("label")

windowed_df = pd.DataFrame(windowed_data, columns=column_names)

# =========================
# SAVE OUTPUT
# =========================

windowed_df.to_csv("data\windowed_dataset.csv", index=False)

print("DONE!")
print(windowed_df.head())