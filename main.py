import pyautogui
import keyboard
import time

# Coordinates to monitor for the obstacle
x, y = 808, 302

print("Running... Press Ctrl+C to stop.")

time.sleep(5)

try:
    while True:
        # Get the current color of the pixel
        pixel_color = pyautogui.pixel(x, y)

        # Check if the pixel color is NOT black (indicating an approaching obstacle)
        if pixel_color != (32, 33, 36):  # Black background
            print(f"Obstacle detected at ({x}, {y}) with color {pixel_color}. Jumping!")
            keyboard.press_and_release('up')  # Simulate jump key press
            time.sleep(0.2)  # Small delay to prevent multiple jumps for one obstacle

except KeyboardInterrupt:
    print("\nProgram terminated.")
