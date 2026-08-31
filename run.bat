@echo off

py -c "import pygame, pygame_gui" >nul 2>&1

if errorlevel 1 (
    echo First-time setup: installing required packages...
    py -m pip install -r requirements.txt

    if errorlevel 1 (
        echo.
        echo Setup failed.
        pause
        exit /b 1
    )
)

echo Starting Evolution Simulation...
py sim\main.py

if errorlevel 1 (
    echo.
    echo Something went wrong.
    pause
)
