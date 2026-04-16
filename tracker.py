import time
import requests
import win32gui
from pynput import keyboard, mouse

last_activity = time.time()
last_window = ""
switch_count = 0

def on_key_press(key):
    global last_activity
    last_activity = time.time()

def on_move(x, y):
    global last_activity
    last_activity = time.time()

keyboard.Listener(on_press=on_key_press).start()
mouse.Listener(on_move=on_move).start()

def get_active_window():
    window = win32gui.GetForegroundWindow()
    return win32gui.GetWindowText(window)

while True:
    idle = int(time.time() - last_activity)

    current_window = get_active_window()

    if current_window != last_window:
        switch_count += 1
        last_window = current_window

    try:
        requests.post(
            "http://127.0.0.1:5000/update",
            json={
                "idle": idle,
                "window": current_window,
                "switches": switch_count
            }
        )
        print("Idle:", idle, "| App:", current_window)

    except Exception as e:
        print("Error:", e)

    time.sleep(2)