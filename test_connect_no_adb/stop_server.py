#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script to stop u2.jar server using direct connection
"""

import sys
import os
import subprocess

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2

def stop_server():
    """Stop u2.jar server using library function"""
    
    print("Stopping server...")
    
    try:
        adb_path = r"C:\Users\Admin\AppData\Local\Android\Sdk\platform-tools\adb.exe"
        device_serial = "15291FDD4006W0"
        success = u2.stop_device_server(adb_path=adb_path, device_serial=device_serial)
        if success:
            print("✓ Server stopped successfully")
    except ValueError as e:
        print(f"✗ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure device is connected via USB if auto-detect")
        print("2. Provide device_serial if multiple devices")
        print("3. Check ADB path in environment or provide via arg")

if __name__ == "__main__":
    stop_server()  # Gọi without args
