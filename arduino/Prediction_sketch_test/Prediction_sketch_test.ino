#include <Wire.h>
#include "I2Cdev.h"
#include "MPU6050.h"

MPU6050 mpu;

// Sensor data
int16_t ax, ay, az;
int16_t gx, gy, gz;

// LED
#define LED_PIN 33

// State
bool blinking = false;
bool emergency = false;

unsigned long lastBlink = 0;
bool ledState = false;

void setup() {

    Serial.begin(115200);
    Wire.begin();

    mpu.initialize();

    pinMode(LED_PIN, OUTPUT);
    digitalWrite(LED_PIN, LOW);

    Serial.println("READY");
}

// =============================
// NON-BLOCKING SERIAL READ
// =============================
void readCommands() {

    if (Serial.available() > 0) {

        String cmd = Serial.readStringUntil('\n');
        cmd.trim();

        if (cmd == "OFF") {
            blinking = false;
            emergency = false;
            digitalWrite(LED_PIN, LOW);
        }

        else if (cmd == "BLINK") {
            blinking = true;
            emergency = false;
        }

        else if (cmd == "ON") {
            blinking = false;
            emergency = true;
            digitalWrite(LED_PIN, HIGH);
        }
    }
}

void loop() {

    // =============================
    // READ SENSOR
    // =============================
    mpu.getMotion6(&ax, &ay, &az, &gx, &gy, &gz);

    Serial.print(millis()); Serial.print(",");
    Serial.print(ax); Serial.print(",");
    Serial.print(ay); Serial.print(",");
    Serial.print(az); Serial.print(",");
    Serial.print(gx); Serial.print(",");
    Serial.print(gy); Serial.print(",");
    Serial.println(gz);

    // =============================
    // COMMANDS (IMPORTANT FIRST)
    // =============================
    readCommands();

    // =============================
    // BLINK LOGIC
    // =============================
    if (blinking) {

        if (millis() - lastBlink > 300) {
            lastBlink = millis();
            ledState = !ledState;
            digitalWrite(LED_PIN, ledState);
        }
    }

    // =============================
    // EMERGENCY OVERRIDE
    // =============================
    if (emergency) {
        digitalWrite(LED_PIN, HIGH);
    }

    delay(50);
}