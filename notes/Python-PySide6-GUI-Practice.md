# PySide6 GUI Practice — essential notes

Repo topic: `Python-PySide6-GUI-Practice` · 16 lessons · full lessons live in that repo.

## Topics
- **1. PySide6 setup and Qt Designer workflow** — uic .ui files vs code-built UIs, and pyside6-uic generation.
  - Real-world: Desktop admin tools maintained by non-Qt specialists.
- **2. QApplication lifecycle and event loop** — App creation, exec(), signals/slots and clean shutdown.
  - Real-world: A kiosk app that exits without zombie processes.
- **3. Widgets: layouts and sizing policies** — QVBox/HBox/Grid layouts, stretch factors and HiDPI scaling.
  - Real-world: Windows that resize gracefully from phone-sized to 4K.
- **4. Buttons, inputs and forms** — QLineEdit validation, QValidator and form error display.
  - Real-world: Data-entry screens rejecting bad values before submit.
- **5. Signals and slots (Qt style)** — connect/disconnect, lambda slots and queued connections.
  - Real-world: Wiring a button to a background save without blocking UI.
- **6. Model/View architecture** — QAbstractListModel and QTableView for large data.
  - Real-world: A 100k-row grid scrolling smoothly instead of a frozen QListWidget.
- **7.  QPixmap/QImage and painting** — QPainter basics, icons and retina assets.
  - Real-world: Custom charts drawn without external dependencies.
- **8. Threads: QThread and QRunnable** — Moving work off the UI thread, signals for progress.
  - Real-world: Exports that show progress bars and stay cancellable.
- **9. Timers, events and shortcuts** — QTimer, key events and global shortcut handling.
  - Real-world: Autosave every 30s and Ctrl+S handled consistently.
- **10. Dialogs, file pickers, message boxes** — Modal vs modeless, QFileDialog filters and confirmations.
  - Real-world: Destructive actions requiring explicit confirmation.
- **11. Stylesheets (Qt CSS) and themes** — QSS theming, dark mode and accessibility contrast.
  - Real-world: One stylesheet re-skins every internal tool consistently.
- **12. Resources and packaging** — .qrc resources, PyInstaller/fbs packaging and code signing notes.
  - Real-world: A single-file installer for non-technical staff.
- **13. Settings: QSettings and config** — Persistent user settings per-OS locations.
  - Real-world: Window positions and recent files remembered per user.
- **14. Testing PySide6 apps** — pytest-qt, offscreen platform and testing slots without pixels.
  - Real-world: CI verifying a form cannot submit invalid data.
- **15. Accessibility and i18n** — Accessible names, tr() translations and keyboard-only flows.
  - Real-world: Public kiosks usable with screen readers.
- **16. Real app: file organiser project** — Capstone: browse, preview, rename in bulk with undo and tests.
  - Real-world: A production-shaped desktop utility end to end.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
