#!/usr/bin/env python3
"""
RGB LED Controller for Raspberry Pi 4
Controls an RGB LED connected to GPIO pins:
- Red: GPIO21 (Pin 40)
- Green: GPIO20 (Pin 38) 
- Blue: GPIO16 (Pin 36)
"""

import RPi.GPIO as GPIO
import time
import signal
import sys

# GPIO Pin definitions
RED_PIN = 21
GREEN_PIN = 20
BLUE_PIN = 16

# PWM frequency for smooth color transitions
PWM_FREQ = 100

class RGBLEDController:
    def __init__(self):
        """Initialize GPIO and PWM channels for RGB LED control"""
        # Set GPIO mode to BCM numbering
        GPIO.setmode(GPIO.BCM)
        
        # Setup pins as outputs
        GPIO.setup(RED_PIN, GPIO.OUT)
        GPIO.setup(GREEN_PIN, GPIO.OUT)
        GPIO.setup(BLUE_PIN, GPIO.OUT)
        
        # Initialize PWM channels
        self.red_pwm = GPIO.PWM(RED_PIN, PWM_FREQ)
        self.green_pwm = GPIO.PWM(GREEN_PIN, PWM_FREQ)
        self.blue_pwm = GPIO.PWM(BLUE_PIN, PWM_FREQ)
        
        # Start PWM with 0% duty cycle (LEDs off)
        self.red_pwm.start(0)
        self.green_pwm.start(0)
        self.blue_pwm.start(0)
        
        print("RGB LED Controller initialized")
        print(f"Red: GPIO{RED_PIN}, Green: GPIO{GREEN_PIN}, Blue: GPIO{BLUE_PIN}")
    
    def set_color(self, red, green, blue):
        """Set RGB color values (0-100 for each channel)"""
        self.red_pwm.ChangeDutyCycle(red)
        self.green_pwm.ChangeDutyCycle(green)
        self.blue_pwm.ChangeDutyCycle(blue)
    
    def turn_off(self):
        """Turn off all LEDs"""
        self.set_color(0, 0, 0)
    
    def blink_pattern(self, pattern_name="rainbow"):
        """Execute different blinking patterns"""
        if pattern_name == "rainbow":
            self._rainbow_pattern()
        elif pattern_name == "traffic_light":
            self._traffic_light_pattern()
        elif pattern_name == "breathing":
            self._breathing_pattern()
        elif pattern_name == "alternating":
            self._alternating_pattern()
        else:
            print(f"Unknown pattern: {pattern_name}")
    
    def _rainbow_pattern(self):
        """Rainbow color cycling pattern"""
        print("Running rainbow pattern...")
        colors = [
            (100, 0, 0),    # Red
            (100, 50, 0),   # Orange
            (100, 100, 0),  # Yellow
            (0, 100, 0),    # Green
            (0, 0, 100),    # Blue
            (50, 0, 100),   # Purple
            (100, 0, 100),  # Magenta
        ]
        
        for red, green, blue in colors:
            self.set_color(red, green, blue)
            time.sleep(0.5)
    
    def _traffic_light_pattern(self):
        """Traffic light pattern"""
        print("Running traffic light pattern...")
        # Red
        self.set_color(100, 0, 0)
        time.sleep(2)
        # Yellow
        self.set_color(100, 100, 0)
        time.sleep(1)
        # Green
        self.set_color(0, 100, 0)
        time.sleep(2)
    
    def _breathing_pattern(self):
        """Breathing effect with white light"""
        print("Running breathing pattern...")
        for brightness in range(0, 101, 5):
            self.set_color(brightness, brightness, brightness)
            time.sleep(0.1)
        for brightness in range(100, -1, -5):
            self.set_color(brightness, brightness, brightness)
            time.sleep(0.1)
    
    def _alternating_pattern(self):
        """Alternate between red, green, and blue"""
        print("Running alternating pattern...")
        for _ in range(3):
            # Red
            self.set_color(100, 0, 0)
            time.sleep(0.5)
            self.turn_off()
            time.sleep(0.2)
            
            # Green
            self.set_color(0, 100, 0)
            time.sleep(0.5)
            self.turn_off()
            time.sleep(0.2)
            
            # Blue
            self.set_color(0, 0, 100)
            time.sleep(0.5)
            self.turn_off()
            time.sleep(0.2)
    
    def cleanup(self):
        """Clean up GPIO resources"""
        print("Cleaning up GPIO...")
        self.turn_off()
        self.red_pwm.stop()
        self.green_pwm.stop()
        self.blue_pwm.stop()
        GPIO.cleanup()
        print("GPIO cleanup complete")

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\nReceived interrupt signal, shutting down...")
    if 'controller' in globals():
        controller.cleanup()
    sys.exit(0)

def main():
    """Main function to run the RGB LED controller"""
    global controller
    
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    
    try:
        # Initialize the controller
        controller = RGBLEDController()
        
        print("\nRGB LED Controller Ready!")
        print("Available patterns: rainbow, traffic_light, breathing, alternating")
        print("Press Ctrl+C to exit\n")
        
        # Run patterns in a loop
        patterns = ["rainbow", "traffic_light", "breathing", "alternating"]
        pattern_index = 0
        
        while True:
            current_pattern = patterns[pattern_index]
            print(f"Running {current_pattern} pattern...")
            controller.blink_pattern(current_pattern)
            
            # Turn off between patterns
            controller.turn_off()
            time.sleep(1)
            
            # Move to next pattern
            pattern_index = (pattern_index + 1) % len(patterns)
            
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'controller' in globals():
            controller.cleanup()

if __name__ == "__main__":
    main()
