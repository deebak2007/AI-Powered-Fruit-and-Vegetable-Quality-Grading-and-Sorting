/*
 PLANNED SORTING INTEGRATION SCAFFOLD ONLY.
 IR1 output GPIO32 (planned Grade B gate)
 IR2 output GPIO33 (planned Grade C gate)
 Servo1 signal GPIO25; Servo2 signal GPIO26
 This sketch reads sensor states only. It does not actuate servos, receive AI
 predictions, track tomatoes, or perform automatic sorting.
 Verify the exact E18-D80NK variant/output before relying on active-LOW logic.
*/
#define IR_B_PIN 32
#define IR_C_PIN 33

void setup() {
  Serial.begin(115200);
  pinMode(IR_B_PIN, INPUT_PULLUP);
  pinMode(IR_C_PIN, INPUT_PULLUP);
  Serial.println("Sensor test scaffold; servo sorting not implemented.");
}
void loop() {
  if (digitalRead(IR_B_PIN) == LOW) Serial.println("Object near planned Grade B gate");
  if (digitalRead(IR_C_PIN) == LOW) Serial.println("Object near planned Grade C gate");
  delay(100);
}
