# RGB LED Controller for Raspberry Pi 4

This program controls an RGB LED connected to a Raspberry Pi 4, creating various blinking patterns and color effects.

## Hardware Requirements

- Raspberry Pi 4 (or Pi 3/Zero; Raspberry Pi 5 supported via GPIOZero)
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
   chmod +x install.sh
   ./install.sh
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

### Option A: RPi.GPIO (original implementation)
```bash
python3 rgb_led_controller.py
```

### Option B: GPIOZero + lgpio (recommended for Bookworm / Pi 5)
```bash
python3 rgb_led_gpiozero.py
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
Edit the pin constants in `rgb_led_controller.py` or `rgb_led_gpiozero.py`:
```python
RED_PIN = 21
GREEN_PIN = 20
BLUE_PIN = 16
```

### Common Anode vs Cathode (GPIOZero version)
Set `COMMON_ANODE = True` in `rgb_led_gpiozero.py` if your LED is common anode.

### Add New Patterns
Create new pattern methods in the controller class and add them to the patterns list.

## Troubleshooting

### Error: "Cannot determine SOC peripheral base address"
This comes from `RPi.GPIO` when it cannot detect your SoC or access the peripheral base (commonly on newer OS/kernel or unsupported boards like Pi 5).

Try the following, in order:
1. Ensure you are running on a Raspberry Pi (not on a PC/WSL/macOS).
2. Install/update RPi.GPIO to a version that supports Pi 4:
   ```bash
   sudo apt install -y python3-rpi.gpio
   # or
   pip3 install --upgrade RPi.GPIO==0.7.1
   ```
3. Ensure `/dev/gpiomem` exists and you have permissions (log out/in after adding to `gpio` group).
4. If still failing (e.g., Raspberry Pi OS Bookworm or Raspberry Pi 5), switch to the GPIOZero implementation:
   ```bash
   sudo apt install -y python3-gpiozero python3-lgpio rpi-lgpio
   python3 rgb_led_gpiozero.py
   ```

### LED Not Lighting Up
1. Check wiring connections and resistor values (220Ω recommended)
2. Verify GPIO pin numbers
3. Confirm LED type (common anode vs common cathode)
4. Adjust PWM frequency if you observe flicker (RPi.GPIO version)

### Import Error for RPi.GPIO
1. Install the package: `sudo apt install -y python3-rpi.gpio` or `pip3 install RPi.GPIO`
2. Ensure you're running on a Raspberry Pi

## Safety Notes

- Always use current-limiting resistors (220Ω recommended)
- Don't exceed 3.3V on GPIO pins
- Ensure proper grounding
- Don't touch GPIO pins while powered on

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project.
