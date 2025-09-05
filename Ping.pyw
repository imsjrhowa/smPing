import tkinter as tk
from tkinter import ttk
from ping3 import ping
import ctypes
import sys
import os

# Track ping history
ping_times = []

# Ping targets
PING_TARGETS = {
    "Google DNS": "8.8.8.8",
    "Cloudflare DNS": "1.1.1.1", 
    "Quad9 DNS": "9.9.9.9",
    "OpenDNS": "208.67.222.222",
    "Google Secondary": "8.8.4.4",
    "Cloudflare Secondary": "1.0.0.1"
}

def resource_path(relative_path):
    """ Get absolute path to resource (for PyInstaller bundled app) """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def on_target_change():
    global ping_times
    ping_times = []
    selected_name = target_var.get()
    target_ip = PING_TARGETS[selected_name]
    ping_label.config(text=f"Pinging {target_ip}...")
    stats_label.config(text="Min: -- | Avg: -- | Max: --")

def update_ping():
    selected_name = target_var.get()
    target_ip = PING_TARGETS[selected_name]
    delay = ping(target_ip, unit="ms")
    if delay is not None:
        ping_times.append(delay)
        avg_ping = sum(ping_times) / len(ping_times)
        min_ping = min(ping_times)
        max_ping = max(ping_times)

        # Update display
        ping_label.config(text=f"{delay:.2f} ms")
        stats_label.config(text=f"Min: {min_ping:.2f} | Avg: {avg_ping:.2f} | Max: {max_ping:.2f}")
        root.config(bg="SystemButtonFace")
        ping_label.config(bg="SystemButtonFace")
        stats_label.config(bg="SystemButtonFace")
        target_dropdown.config(background="SystemButtonFace")
    else:
        ping_label.config(text="Ping: Timeout")
        stats_label.config(text="Min: -- | Avg: -- | Max: --")
        root.config(bg="red")
        ping_label.config(bg="red")
        stats_label.config(bg="red")
        target_dropdown.config(background="red")

    root.after(1000, update_ping)

def disable_min_max():
    root.update_idletasks()
    hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
    GWL_STYLE = -16
    WS_SYSMENU     = 0x00080000
    WS_MINIMIZEBOX = 0x00020000
    WS_MAXIMIZEBOX = 0x00010000

    style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_STYLE)
    style &= ~WS_MINIMIZEBOX
    style &= ~WS_MAXIMIZEBOX
    ctypes.windll.user32.SetWindowLongW(hwnd, GWL_STYLE, style)
    ctypes.windll.user32.SetWindowPos(hwnd, None, 0, 0, 0, 0,
        0x0001 | 0x0002 | 0x0020)  # SWP_NOSIZE | SWP_NOMOVE | SWP_FRAMECHANGED

# GUI setup
root = tk.Tk()
root.title("smPing")
root.geometry("220x130")
root.resizable(False, False)
root.iconbitmap(resource_path("ping_app_icon.ico"))

# Target selection dropdown
target_var = tk.StringVar(value="Google DNS")
target_dropdown = ttk.Combobox(root, textvariable=target_var, values=list(PING_TARGETS.keys()), 
                              state="readonly", width=25, font=("Arial", 8))
target_dropdown.pack(pady=(5, 0))
target_dropdown.bind("<<ComboboxSelected>>", lambda e: on_target_change())

ping_label = tk.Label(root, text="Pinging 8.8.8.8...", font=("Arial", 14))
ping_label.pack(pady=(5, 0))

stats_label = tk.Label(root, text="Min: -- | Avg: -- | Max: --", font=("Arial", 10))
stats_label.pack(pady=(5, 10))

# Apply window style changes
root.after(10, disable_min_max)
update_ping()
root.mainloop()
