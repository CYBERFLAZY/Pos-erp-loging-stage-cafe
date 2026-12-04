@echo off
cd /d "%~dp0"
py -3 print_bridge.py
if errorlevel 1 (
  echo.
  echo Could not start. Install Python 3 from python.org and try again.
  pause
)
