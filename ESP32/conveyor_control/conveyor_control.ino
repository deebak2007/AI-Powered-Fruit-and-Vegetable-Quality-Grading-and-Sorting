/*
 ESP32 -> TB6600:
 GPIO18 -> PUL+
 GPIO19 -> DIR+
 GND -> PUL- and DIR- (common cathode)
 Confirm driver signal compatibility, motor coil pairs and current setting.
 Never connect 24V to ESP32. Power off before changing motor wiring.
*/
#define STEP_PIN 18
#define DIR_PIN 19
const unsigned int STEP_DELAY_US = 400; // Prior test starting value; verify/tune.
const bool MOTOR_DIRECTION = HIGH;

void setup() {
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  digitalWrite(STEP_PIN, LOW);
  digitalWrite(DIR_PIN, MOTOR_DIRECTION);
}

void loop() {
  digitalWrite(STEP_PIN, HIGH);
  delayMicroseconds(STEP_DELAY_US);
  digitalWrite(STEP_PIN, LOW);
  delayMicroseconds(STEP_DELAY_US);
}
