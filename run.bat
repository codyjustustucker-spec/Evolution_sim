@echo off

echo Checking requirements...
py -m pip install -r requirements.txt -q

echo Starting Evolution Simulation...
py sim\main.py

if errorlevel 1 pause
