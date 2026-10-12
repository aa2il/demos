#!/usr/bin/env -S uv run --script

#! /usr/bin/python3

# Script to test splash screens for qt

import sys
from PyQt6.QtWidgets import *       # Exists fine
from PyQt6.QtCore import Qt,qVersion
from widgets_qt import SPLASH_SCREEN
import time

def window():
    # Create the main window
   app = QApplication(sys.argv)
   win = QWidget()
   win.setGeometry(250, 250, 500, 300)
   win.setWindowTitle("Splish Splash")

   b = QLabel(win)
   b.setText("Hello World!")

    # Test my library routine
   splash  = SPLASH_SCREEN(app,'splash.png',
                           TITLE='Splash Screen')

   # Schedule splash screen to close after N seconds 
   print('Tic Toc ...')
   time.sleep(5)
   splash.destroy()
   print('... destroyed ...')
   
   win.show()
   print('... Main Shown ...')
   sys.exit(app.exec())
	
if __name__ == '__main__':
   msg="Splish Splash - I was taking a bath! - QT Version ="+qVersion()
   print(msg)
   window()
   sys.exit(0)

