#include <Wire.h>
#include <SparkFunLSM6DS3.h>

LSM6DS3 motionSensor;

void setup() 
{
  Serial.begin(115200);
  
  // SDA / SCL
  Wire.begin(9, 8, 100000);

  if (motionSensor.begin() != 0) {
    Serial.println("Error IMU");
    while (1);
  }

  Serial.println("IMU OK");
}

void loop() 
{
  float zAcceleration = motionSensor.readFloatAccelZ();

  if (zAcceleration > 0.5) {
    Serial.println("UP");
    delay(100);
    return;
  }

  if (zAcceleration < -0.5) {
    Serial.println("DOWN");
    delay(100);
    return;
  }

  Serial.println("SIDE");
  delay(100);
}