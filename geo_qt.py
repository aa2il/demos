#!/usr/bin/env -S uv run --script

# Eaxmple showing how to save & restore window geomtery - Gemini-slop

import sys
from PyQt6.QtCore import QByteArray, QSettings
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow

class MainWindow(QMainWindow):

  def __init__(self):
    super().__init__()
    self.setWindowTitle("Geometry Persistence Example")
    self.setCentralWidget(
        QLabel("Move or resize me, then close and reopen the app.")
    )

    # Initialize QSettings with Organization and Application names
    # Data is stored in ~/.config/AA2IL/GeoDemo
    self.settings = QSettings("AA2IL", "GeoDemo")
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


if __name__ == "__main__":
  app = QApplication(sys.argv)
  window = MainWindow()
  window.show()
  sys.exit(app.exec())
