#!/usr/bin/env python3
"""
RGB LED Controller using GPIOZero
- Works with Raspberry Pi OS (Bullseye/Bookworm) and Pi 4/5 when used with lgpio
- Requires: python3-gpiozero and python3-lgpio (or rpi-lgpio) dasfkljasd

Pins:
- Red: GPIO21
- Green: GPIO20
- Blue: GPIO16

If your LED is common anode, set COMMON_ANODE=True.
"""

import time
import signal
import sys
from gpiozero import RGBLED

RED_PIN = 21
GREEN_PIN = 20
BLUE_PIN = 16

COMMON_ANODE = False  # Set to True if using a common anode RGB LED

# active_high should be False for common anode, True for common cathode
ACTIVE_HIGH = not COMMON_ANODE

class GPIOZeroRGBController:
	def __init__(self) -> None:
		self.led = RGBLED(red=RED_PIN, green=GREEN_PIN, blue=BLUE_PIN, pwm=True, active_high=ACTIVE_HIGH)
		print("GPIOZero RGB LED Controller initialized")
		print(f"Red: GPIO{RED_PIN}, Green: GPIO{GREEN_PIN}, Blue: GPIO{BLUE_PIN}, active_high={ACTIVE_HIGH}")

	def set_color(self, r: float, g: float, b: float) -> None:
		self.led.color = (r, g, b)

	def turn_off(self) -> None:
		self.led.off()

	def rainbow(self) -> None:
		colors = [
			(1.0, 0.0, 0.0),  # Red
			(1.0, 0.5, 0.0),  # Orange
			(1.0, 1.0, 0.0),  # Yellow
			(0.0, 1.0, 0.0),  # Green
			(0.0, 0.0, 1.0),  # Blue
			(0.5, 0.0, 1.0),  # Purple
			(1.0, 0.0, 1.0),  # Magenta
		]
		for color in colors:
			self.set_color(*color)
			time.sleep(0.5)

	def traffic_light(self) -> None:
		self.set_color(1.0, 0.0, 0.0)
		time.sleep(2)
		self.set_color(1.0, 1.0, 0.0)
		time.sleep(1)
		self.set_color(0.0, 1.0, 0.0)
		time.sleep(2)

	def breathing(self) -> None:
		for b in list(range(0, 101, 5)) + list(range(100, -1, -5)):
			val = b / 100.0
			self.set_color(val, val, val)
			time.sleep(0.1)

	def alternating(self) -> None:
		for _ in range(3):
			self.set_color(1.0, 0.0, 0.0)
			time.sleep(0.5)
			self.turn_off(); time.sleep(0.2)
			self.set_color(0.0, 1.0, 0.0)
			time.sleep(0.5)
			self.turn_off(); time.sleep(0.2)
			self.set_color(0.0, 0.0, 1.0)
			time.sleep(0.5)
			self.turn_off(); time.sleep(0.2)

	def cleanup(self) -> None:
		self.turn_off()
		self.led.close()


def main() -> None:
	controller = GPIOZeroRGBController()

	def _handle_sigint(sig, frame):
		print("\nShutting down...")
		controller.cleanup()
		sys.exit(0)

	signal.signal(signal.SIGINT, _handle_sigint)

	patterns = [
		("rainbow", controller.rainbow),
		("traffic_light", controller.traffic_light),
		("breathing", controller.breathing),
		("alternating", controller.alternating),
	]

	print("\nGPIOZero Controller Ready! Press Ctrl+C to exit.\n")
	while True:
		for name, func in patterns:
			print(f"Running {name} pattern...")
			func()
			controller.turn_off()
			time.sleep(1)

if __name__ == "__main__":
	main()
