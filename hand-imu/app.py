import serial
import tkinter as tk
from PIL import Image, ImageTk
import threading

# ===== CONFIG SERIAL =====
PORT = "/dev/cu.usbmodem1101"  # ⚠️ Change this to your port
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=1)

# ===== GUI =====
root = tk.Tk()
root.title("Hand IMU Viewer - By Walderlan Lab")
root.geometry("600x600")

up_img = ImageTk.PhotoImage(Image.open("up.png").resize((600, 600)))
down_img = ImageTk.PhotoImage(Image.open("down.png").resize((600, 600)))
side_img = ImageTk.PhotoImage(Image.open("side.png").resize((600, 600)))

label = tk.Label(root)
label.pack(expand=True)

state = "SIDE"

def set_image():
    global state

    if state == "UP":
        label.config(image=up_img)
    elif state == "DOWN":
        label.config(image=down_img)
    else:
        label.config(image=side_img)

    root.after(100, set_image)

def read_serial():
    global state

    while True:
        try:
            line = ser.readline().decode('utf-8').strip()

            if line in ["UP", "DOWN", "SIDE"]:
                state = line

        except:
            pass

threading.Thread(target=read_serial, daemon=True).start()

set_image()
root.mainloop()


