#!/usr/bin/env python3
"""
Simple GPIO Test Script for RGB LED
Tests each GPIO pin individually to verify wiring
"""

import RPi.GPIO as GPIO
import time

# GPIO Pin definitions
RED_PIN = 21
GREEN_PIN = 20
BLUE_PIN = 16

def test_individual_pins():
    """Test each GPIO pin individually"""
    print("Testing individual GPIO pins...")
    
    # Setup GPIO
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(RED_PIN, GPIO.OUT)
    GPIO.setup(GREEN_PIN, GPIO.OUT)
    GPIO.setup(BLUE_PIN, GPIO.OUT)
    
    try:
        # Test Red LED
        print("Testing Red LED (GPIO21)...")
        GPIO.output(RED_PIN, GPIO.HIGH)
        time.sleep(2)
        GPIO.output(RED_PIN, GPIO.LOW)
        
        # Test Green LED
        print("Testing Green LED (GPIO20)...")
        GPIO.output(GREEN_PIN, GPIO.HIGH)
        time.sleep(2)
        GPIO.output(GREEN_PIN, GPIO.LOW)
        
        # Test Blue LED
        print("Testing Blue LED (GPIO16)...")
        GPIO.output(BLUE_PIN, GPIO.HIGH)
        time.sleep(2)
        GPIO.output(BLUE_PIN, GPIO.LOW)
        
        print("Individual pin test complete!")
        
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    finally:
        GPIO.cleanup()
        print("GPIO cleanup complete")

def test_all_pins():
    """Test all pins together"""
    print("Testing all GPIO pins together...")
    
    # Setup GPIO
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(RED_PIN, GPIO.OUT)
    GPIO.setup(GREEN_PIN, GPIO.OUT)
    GPIO.setup(BLUE_PIN, GPIO.OUT)
    
    try:
        # Turn all LEDs on
        print("Turning all LEDs ON...")
        GPIO.output(RED_PIN, GPIO.HIGH)
        GPIO.output(GREEN_PIN, GPIO.HIGH)
        GPIO.output(BLUE_PIN, GPIO.HIGH)
        time.sleep(3)
        
        # Turn all LEDs off
        print("Turning all LEDs OFF...")
        GPIO.output(RED_PIN, GPIO.LOW)
        GPIO.output(GREEN_PIN, GPIO.LOW)
        GPIO.output(BLUE_PIN, GPIO.LOW)
        
        print("All pins test complete!")
        
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    finally:
        GPIO.cleanup()
        print("GPIO cleanup complete")

def main():
    """Main test function"""
    print("RGB LED GPIO Test Script")
    print("=" * 30)
    print(f"Red: GPIO{RED_PIN}, Green: GPIO{GREEN_PIN}, Blue: GPIO{BLUE_PIN}")
    print()
    
    try:
        # Test individual pins
        test_individual_pins()
        print()
        
        # Test all pins together
        test_all_pins()
        
    except Exception as e:
        print(f"Error during testing: {e}")
        GPIO.cleanup()

if __name__ == "__main__":
    main()
