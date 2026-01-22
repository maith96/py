import pyautogui
import time
import keyboard
import pyperclip

pyautogui.FAILSAFE = True

# Load codes from file
with open("codes.txt", "r") as f:
    codes = [line.strip() for line in f if line.strip()]

index = 10
total = len(codes)

print(f"Loaded {total} codes. Press N to paste next. Press Q to quit.")
time.sleep(1)

while True:

    if keyboard.is_pressed("n"):
        if index >= total:
            print("No more codes!")
            time.sleep(0.5)
            continue

        code = codes[index]
        print(f"Pasting code {index+1}/{total}: {code}")
        index += 1

        # current cursor position
        x, y = pyautogui.position()


        time.sleep(0.6)  # give yourself time to switch

        # 1. Click first spot
        pyautogui.moveTo(320, 115, duration=0.2)
        pyautogui.click(button='left')
        
        time.sleep(0.15)

        # # 2. Move to paste location
        # pyautogui.moveTo(320, 480, duration=0.2)
        # time.sleep(0.1)

        # # Paste the CURRENT CODE
        pyperclip.copy(code)
        pyautogui.hotkey('ctrl', 'v')
        # time.sleep(0.15)

        # # 3. Click final location
        # pyautogui.moveTo(379, 956, duration=0.2)
        # pyautogui.click(button='left')

        # Move back to original position
        pyautogui.moveTo(x, y, duration=0.2)
        # Small delay
        time.sleep(0.1)

        # Prevent multiple triggers
        time.sleep(0.4)

    if keyboard.is_pressed("q"):
        print("Quit")
        break
