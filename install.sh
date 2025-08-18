#!/bin/bash

# RGB LED Controller Installation Script for Raspberry Pi
# This script sets up the necessary dependencies and permissions

echo "RGB LED Controller Installation Script"
echo "====================================="
echo

# Check if running on Raspberry Pi
if ! grep -q "Raspberry Pi" /proc/cpuinfo 2>/dev/null; then
    echo "Warning: This script is designed for Raspberry Pi devices."
    echo "You may encounter issues running this on other systems."
    echo
fi

# Update system packages
echo "Updating system packages..."
sudo apt update && sudo apt upgrade -y
echo

# Install Python3 and pip if not already installed
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "Installing Python3..."
    sudo apt install -y python3 python3-pip
else
    echo "Python3 is already installed."
fi

# Prefer apt package for RPi.GPIO on Raspberry Pi OS
echo "Installing GPIO libraries..."
sudo apt install -y python3-rpi.gpio python3-gpiozero python3-lgpio rpi-lgpio

# Fallback to pip for RPi.GPIO if apt didn't provide it
python3 -c "import RPi.GPIO" 2>/dev/null || {
    echo "Installing RPi.GPIO via pip..."
    pip3 install --no-cache-dir --upgrade RPi.GPIO==0.7.1
}

# Check if installation was successful
if python3 -c "import RPi.GPIO" 2>/dev/null; then
    echo "RPi.GPIO available."
else
    echo "RPi.GPIO not available; GPIOZero + lgpio will be used instead."
fi

# Set up GPIO permissions
echo "Setting up GPIO permissions..."
if ! groups $USER | grep -q "gpio"; then
    echo "Adding user to gpio group..."
    sudo usermod -a -G gpio $USER
    echo "Note: You may need to log out and back in for group changes to take effect."
else
    echo "User is already in gpio group."
fi

# Check GPIO device permissions
echo "Checking GPIO device permissions..."
if [ -e "/dev/gpiomem" ]; then
    ls -la /dev/gpiomem
else
    echo "/dev/gpiomem not found; using lgpio backend should still work."
fi

echo
echo "Installation complete!"
echo
echo "Next steps:"
echo "1. Wire your RGB LED according to the README.md instructions"
echo "2. Test the setup: python3 test_gpio.py (RPi.GPIO)"
echo "3. Run the main program: python3 rgb_led_controller.py (RPi.GPIO)"
echo "   or use the GPIOZero version: python3 rgb_led_gpiozero.py"
echo
echo "If you encounter 'Cannot determine SOC peripheral base address':"
echo "  - Ensure RPi.GPIO==0.7.1 is installed (pip3 install -U RPi.GPIO==0.7.1)"
echo "  - Or switch to GPIOZero backend: sudo apt install -y python3-gpiozero python3-lgpio rpi-lgpio"
echo "    then run: python3 rgb_led_gpiozero.py"
echo
echo "For troubleshooting, see README.md"
