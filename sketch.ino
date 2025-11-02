#include <Arduino.h>
#include <Stepper.h>

// Stepper motor setup (28BYJ-48)
const int stepsPerRevolution = 2048;
Stepper myStepper(stepsPerRevolution, 8, 10, 9, 11);

char lastCommand = 'C';  // Current motor state

void setup() {
  Serial.begin(9600);
  myStepper.setSpeed(15);  // RPM
  Serial.println("Stepper Initialized");
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    // Ignore newline/carriage return
    if (command == '\n' || command == '\r') return;

    lastCommand = command; // Update current motor direction
  }

  // Continuous movement based on last command
  if (lastCommand == 'L') {
    myStepper.step(1);  // Move left
  }
  else if (lastCommand == 'R') {
    myStepper.step(-1); // Move right
  }
  // 'C' or unknown → stop
}
