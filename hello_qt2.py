#!/usr/bin/env -S uv run --script

# A simple Hello World using Qt
# Also shows how to save and restore window geometry 

import sys
#from PyQt6.QtWidgets import *       # Exists fine
#from PySide6.QtWidgets import *    # Hangs on exit --> bug in PySide6
from PyQt6.QtCore import Qt,qVersion,QByteArray, QSettings
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow


class MainWindow(QMainWindow):

   def __init__(self,msg):
      super().__init__()
      self.setWindowTitle('Hello World from PyQt!')

      print(QFont.__dict__)
      print(dir(QFont))
      font=QFont('Arial',20)
      font.setBold(True)   
            
      self.setCentralWidget(
         QLabel(msg,font=font)
      )

      # Initialize QSettings with Organization and Application names
      # Data is stored in ~/.config/AA2IL/GeoDemo
      self.settings = QSettings("AA2IL", "HelloWorldQT")
      self.restore_window_state()
      
   
   def restore_window_state(self):
      # Retrieve the saved byte array (defaulting to an empty QByteArray if none exists)
      geometry = self.settings.value("window_geometry", QByteArray())
      if not geometry.isEmpty():
         self.restoreGeometry(geometry)
         
      # Optional: Also restore dock widgets and toolbars if using QMainWindow
      state = self.settings.value("window_state", QByteArray())
      if not state.isEmpty():
         self.restoreState(state)

   def closeEvent(self, event):
      # Save geometry and state right before the window closes
      self.settings.setValue("window_geometry", self.saveGeometry())
      self.settings.setValue("window_state", self.saveState())
      super().closeEvent(event)
         
if __name__ == '__main__':
   msg="Hello World! - QT Version ="+qVersion()
   print(msg)
   app = QApplication(sys.argv)
   window = MainWindow(msg)
   window.show()
   sys.exit(app.exec())


