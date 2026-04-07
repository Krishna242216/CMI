import pyautogui
import time

def run_pad_flow():
    # Step 1: Open Windows Search and type the correct app filter
    pyautogui.hotkey('win', 's')
    time.sleep(1)
    pyautogui.write('apps: power automate')
    time.sleep(2)  # Wait for results to populate

    # Step 2: Press Enter to launch the correct Power Automate app
    pyautogui.press('enter')
    time.sleep(10)  # Wait for app to load

    # Step 3: Maximize the PAD window
    pyautogui.hotkey('alt', 'space')
    time.sleep(0.5)
    pyautogui.press('x')
    time.sleep(2)

    # Step 4: to click on the flow button
    pyautogui.moveTo(60, 262)
    time.sleep(1)
    pyautogui.click()
    time.sleep(2)

    # Step 5: Click on the "Final_AIQ - safe" flow (adjust coordinates if needed)
    pyautogui.moveTo(669, 433)
    time.sleep(1)
    pyautogui.click()
    time.sleep(2)

    # Step 6: Click on the Play button (adjust coordinates if needed)
    pyautogui.moveTo(612, 400)
    time.sleep(1)
    pyautogui.click()

    # Optional: Log action
    with open(r"C:\Users\MM3815\Documents\test_log.txt", "a", encoding="utf-8") as f:
        f.write("✅ PAD flow was triggered successfully\n")

# Run the function
run_pad_flow()