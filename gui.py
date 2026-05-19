import tkinter as tk
from tkinter import messagebox
import subprocess

process = None  # global variable to store running process

def start_detection():
    global process
    if process is None:
        try:
            process = subprocess.Popen(["py", "-3.10", "drowsinessdetection.py"])
        except Exception as e:
            messagebox.showerror("Error", str(e))
    else:
        messagebox.showinfo("Info", "Camera already running!")

def stop_detection():
    global process
    if process is not None:
        process.terminate()  # stop the process
        process = None
    else:
        messagebox.showinfo("Info", "Camera is not running!")

# Create window
root = tk.Tk()
root.title("Driver Drowsiness Detection")
root.geometry("400x250")

# Title
label = tk.Label(root, text="🚗 Driver Drowsiness Detection", font=("Arial", 14))
label.pack(pady=20)

# Start button
start_button = tk.Button(root, text="Start Detection", font=("Arial", 12), command=start_detection)
start_button.pack(pady=10)

# Stop button
stop_button = tk.Button(root, text="Stop Detection", font=("Arial", 12), command=stop_detection)
stop_button.pack(pady=10)

# Run GUI
root.mainloop()