#!/bin/bash

echo "Installing browsers..."
playwright install chromium

echo "Starting bot..."
python main.py
