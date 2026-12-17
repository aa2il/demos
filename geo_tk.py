#!/usr/bin/env -S uv run --script

# Eaxmple showing how to save & restore window geomtery - Gemini-slop
# This version corrects the shift due to the title bar - ugh!

import json
import re
import tkinter as tk
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "AA2IL" 
STATE_FILE = CONFIG_DIR / "GeoDemo2.json"

class App(tk.Tk):

  def __init__(self):
    super().__init__()
    self.title("Linux Geometry Persistence")
    self.geometry("600x400")

    label = tk.Label(
        self,
        text="Move or resize this window, close it, and reopen.",
        padx=20,
        pady=20,
    )
    label.pack(expand=True)

    # Track the exact offset your window manager applies on startup
    self.wm_offset_x = 0
    self.wm_offset_y = 0

    self.restore_geometry()
    self.protocol("WM_DELETE_WINDOW", self.on_close)

  def restore_geometry(self):
    if not STATE_FILE.exists():
      # Even on first run, measure WM offset so the first save is accurate
      self.update()
      return

    try:
      data = json.loads(STATE_FILE.read_text())
      saved_geometry = data.get("geometry")
      is_zoomed = data.get("zoomed", False)

      if saved_geometry:
        self.geometry(saved_geometry)

        # Force the window manager to map and position the window right now
        self.update()

        # Parse the X and Y we just requested from "WxH+X+Y"
        match = re.search(r"\+(-?\d+)\+(-?\d+)$", saved_geometry)
        if match:
          requested_x = int(match.group(1))
          requested_y = int(match.group(2))

          # Measure the exact shift the window manager added
          self.wm_offset_x = self.winfo_x() - requested_x
          self.wm_offset_y = self.winfo_y() - requested_y

      if is_zoomed:
        self.update_idletasks()
        self.attributes("-zoomed", True)

    except (json.JSONDecodeError, tk.TclError) as e:
      print(f"Could not restore window state: {e}")

  def on_close(self):
    self.update_idletasks()
    is_zoomed = bool(self.attributes("-zoomed"))

    width = self.winfo_width()
    height = self.winfo_height()

    # Subtract the exact WM offset measured on startup
    calibrated_x = self.winfo_x() - self.wm_offset_x
    calibrated_y = self.winfo_y() - self.wm_offset_y

    adjusted_geometry = f"{width}x{height}+{calibrated_x}+{calibrated_y}"
    state = {"geometry": adjusted_geometry, "zoomed": is_zoomed}

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2))

    self.destroy()


if __name__ == "__main__":
  app = App()
  app.mainloop()
