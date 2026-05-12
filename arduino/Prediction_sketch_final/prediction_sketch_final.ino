#include <Wire.h>
#include "I2Cdev.h"
#include "MPU6050.h"

MPU6050 mpu;

// ==========================
// MPU VARIABLES
// ==========================

int16_t ax, ay, az;
int16_t gx, gy, gz;

// ==========================
// LED
// ==========================

#define LED_PIN 33

// ==========================
// STATES
// ==========================

bool blinking = false;
bool emergency = false;

bool ledState = false;

unsigned long lastBlink = 0;
const int blinkInterval = 300;

// ==========================
// SETUP
// ==========================

void setup() {

    Serial.begin(115200);

    Wire.begin();

    mpu.initialize();

    pinMode(LED_PIN, OUTPUT);

    digitalWrite(LED_PIN, LOW);

    Serial.println("READY");
}

// ==========================
// SERIAL COMMAND HANDLER
// ==========================

void readCommands() {

    while (Serial.available()) {

        String cmd = Serial.readStringUntil('\n');

        cmd.trim();

        Serial.print("CMD:");
        Serial.println(cmd);

        // ======================
        // OFF
        // ======================

        if (cmd == "OFF") {

            blinking = false;
            emergency = false;

            ledState = false;

            digitalWrite(LED_PIN, LOW);
        }

        // ======================
        // BLINK
        // ======================

        else if (cmd == "BLINK") {

            blinking = true;
            emergency = false;
        }

        // ======================
        // ON
        // ======================

        else if (cmd == "ON") {

            blinking = false;
            emergency = true;

            digitalWrite(LED_PIN, HIGH);
        }
    }
}

// ==========================
// LOOP
// ==========================

void loop() {

    // ======================
    // READ COMMANDS FIRST
    // ======================

    readCommands();

    // ======================
    // READ MPU6050
    // ======================

    mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);

    // ======================
    // SEND SENSOR DATA
    // ======================

    Serial.print(millis());
    Serial.print(",");

    Serial.print(ax);
    Serial.print(",");

    Serial.print(ay);
    Serial.print(",");

    Serial.print(az);
    Serial.print(",");

    Serial.print(gx);
    Serial.print(",");

    Serial.print(gy);
    Serial.print(",");

    Serial.println(gz);

    // ======================
    // BLINK MODE
    // ======================

    if (blinking) {

        if (millis() - lastBlink >= blinkInterval) {

            lastBlink = millis();

            ledState = !ledState;

            digitalWrite(LED_PIN, ledState);
        }
    }

    // ======================
    // EMERGENCY MODE
    // ======================

    if (emergency) {

        digitalWrite(LED_PIN, HIGH);
    }

    // ======================
    // STABLE SERIAL TIMING
    // ======================

    delay(15);
}