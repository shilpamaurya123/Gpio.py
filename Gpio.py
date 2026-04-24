import RPi.GPIO as GPIO
import time

#Set the GPIO mode
GPIO.setmode(GPIO.BCM)

#Set up GPIO pin 6 as an output pin
GPIO.setup(6, GPIO.OUT)

GPIO.output(6, GPIO.HIGH)
time.sleep(1)

#Set GPIO pin 6 to low
GPIO.output(6, GPIO.LOW)

#Read GPIO pin 6 state
pin_state = GPIO.input(6)

#Print the pin state (0 for LOW, 1 for HIGH)
print("GPIO pin 6 state:", pin_state)