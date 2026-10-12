#!/usr/bin/env -S uv run --script

#! /usr/bin/python3

# Script to test splash screens

import sys
import tkinter as tk

from widgets_tk import SPLASH_SCREEN


# Create the main window
root = tk.Tk()
root.title("Splish Splash")
lab1=tk.Label(root, text="I was taking a bath!")
lab1.pack()
root.withdraw()

if 0:
    # Test my library routine
    splash  = SPLASH_SCREEN(root,'splash.png',
                            TITLE='Splash Screen')
    root.mainloop()

# Create splash screen
win  = tk.Toplevel(root)
win.title("Splash Screen")

# Set trasparency and make the window stay on top
# This doesn't work
#root.attributes('-transparentcolor', 'white', '-topmost', True)
if sys.platform == "linux" or sys.platform == "linux2":
    # linux
    win.attributes("-topmost", True,'-type', 'splash')
elif sys.platform == "win32":
    # Windows...
    win.attributes("-topmost", True)
elif sys.platform == "darwin":
    # OS X
    print('No support for Mac OS')
    sys.exit(0)

# Add image    
pic = tk.PhotoImage(file='splash.png')
#pic = tk.PhotoImage(file='splash.jpg')
lab2=tk.Label(win, bg='white', image=pic)
lab2.pack()

# Move root window to center
root.eval('tk::PlaceWindow . Center')

# Schedule splash screen to close after N seconds
N=10
win.after(N*1000, win.destroy)
root.deiconify()

# Main loop
root.mainloop()
