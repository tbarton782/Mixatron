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

# Install RPi.GPIO
echo "Installing RPi.GPIO..."
pip3 install RPi.GPIO

# Check if installation was successful
if python3 -c "import RPi.GPIO" 2>/dev/null; then
    echo "RPi.GPIO installed successfully!"
else
    echo "Failed to install RPi.GPIO. Trying with sudo..."
    sudo pip3 install RPi.GPIO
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
    GPIO_PERMS=$(ls -la /dev/gpiomem | awk '{print $1}')
    if [[ $GPIO_PERMS == *"rw"* ]]; then
        echo "GPIO permissions look good."
    else
        echo "GPIO permissions may need adjustment."
        echo "Current permissions: $GPIO_PERMS"
    fi
else
    echo "GPIO device not found. This may indicate a kernel issue."
fi

echo
echo "Installation complete!"
echo
echo "Next steps:"
echo "1. Wire your RGB LED according to the README.md instructions"
echo "2. Test the setup: python3 test_gpio.py"
echo "3. Run the main program: python3 rgb_led_controller.py"
echo
echo "If you encounter permission issues, try:"
echo "  sudo python3 rgb_led_controller.py"
echo "  (Then fix permissions by logging out/in or rebooting)"
echo
echo "For troubleshooting, see README.md"
