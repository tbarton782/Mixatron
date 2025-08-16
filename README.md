# RGB LED Controller for Raspberry Pi 4

This program controls an RGB LED connected to a Raspberry Pi 4, creating various blinking patterns and color effects.

## Hardware Requirements

- Raspberry Pi 4 (or Pi 3/Zero)
- RGB LED (common anode or common cathode)
- 3x 220Ω resistors
- Breadboard and jumper wires

## Wiring Diagram

Connect the RGB LED to the following GPIO pins:

| Color | GPIO Pin | Physical Pin | Resistor |
|-------|----------|--------------|----------|
| Red   | GPIO21   | Pin 40       | 220Ω     |
| Green | GPIO20   | Pin 38       | 220Ω     |
| Blue  | GPIO16   | Pin 36       | 220Ω     |

### Common Cathode RGB LED Wiring:
```
Raspberry Pi 4    Resistor    RGB LED
GPIO21 (Pin 40) → 220Ω → Red Anode
GPIO20 (Pin 38) → 220Ω → Green Anode  
GPIO16 (Pin 36) → 220Ω → Blue Anode
GND → Common Cathode
```

### Common Anode RGB LED Wiring:
```
Raspberry Pi 4    Resistor    RGB LED
GPIO21 (Pin 40) → 220Ω → Red Cathode
GPIO20 (Pin 38) → 220Ω → Green Cathode
GPIO16 (Pin 36) → 220Ω → Blue Cathode
3.3V → Common Anode
```

## Installation

1. **Update your Raspberry Pi:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

2. **Install Python dependencies:**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Enable GPIO access:**
   - The program should work by default on recent Raspberry Pi OS versions
   - If you encounter permission issues, add your user to the `gpio` group:
     ```bash
     sudo usermod -a -G gpio $USER
     ```
   - Or run with sudo (not recommended for production):
     ```bash
     sudo python3 rgb_led_controller.py
     ```

## Usage

### Basic Usage
Run the program to start the automatic pattern cycling:
```bash
python3 rgb_led_controller.py
```

### Available Patterns

1. **Rainbow Pattern**: Cycles through 7 different colors
2. **Traffic Light**: Red → Yellow → Green sequence
3. **Breathing**: Smooth fade in/out of white light
4. **Alternating**: Red, Green, Blue in sequence

### Program Control

- **Start**: The program automatically cycles through all patterns
- **Stop**: Press `Ctrl+C` to gracefully shut down
- **Patterns**: Each pattern runs for a few seconds before moving to the next

## Customization

### Modify Pin Assignments
Edit the pin constants in `rgb_led_controller.py`:
```python
RED_PIN = 21    # Change to your desired GPIO pin
GREEN_PIN = 20  # Change to your desired GPIO pin
BLUE_PIN = 16   # Change to your desired GPIO pin
```

### Add New Patterns
Create new pattern methods in the `RGBLEDController` class:
```python
def _custom_pattern(self):
    """Your custom pattern here"""
    # Add your pattern logic
    pass
```

Then add it to the `blink_pattern` method and the patterns list in `main()`.

### Adjust Timing
Modify the `time.sleep()` values in pattern methods to change the speed of effects.

## Troubleshooting

### LED Not Lighting Up
1. Check wiring connections
2. Verify GPIO pin numbers
3. Ensure resistors are properly connected
4. Check if LED is common anode vs common cathode

### Permission Denied Errors
1. Add user to gpio group: `sudo usermod -a -G gpio $USER`
2. Log out and back in, or reboot
3. Check GPIO permissions: `ls -la /dev/gpiomem`

### Import Error for RPi.GPIO
1. Install the package: `pip3 install RPi.GPIO`
2. Ensure you're running on a Raspberry Pi (not emulated)

### LED Colors Appear Wrong
1. Verify resistor values (220Ω recommended)
2. Check if LED is common anode vs common cathode
3. Adjust PWM frequency if needed

## Safety Notes

- Always use current-limiting resistors (220Ω recommended)
- Don't exceed 3.3V on GPIO pins
- Ensure proper grounding
- Don't touch GPIO pins while powered on

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project.
