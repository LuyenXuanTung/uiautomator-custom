#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test script for setup_u2_server function in uiautomator2 library
"""

import sys
import os

# Add parent directory to Python path if needed
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2

def test_setup():
    """Test setup_u2_server and basic connection"""
    
    print("Testing setup_u2_server...")
    
    try:
        # Call the integrated setup function with correct adb_path
        adb_path = r"C:\Users\Admin\AppData\Local\Android\Sdk\platform-tools\adb.exe"  # Full path thực tế
        device_serial = "15291FDD4006W0"
        device_ip = u2.setup_device_server(adb_path=adb_path,device_serial=device_serial)
        print(f"✓ Setup successful! Device IP: {device_ip}")
        
        # Test connection
        d = u2.connect_direct(device_ip, 9008)
        print("✓ Connected successfully")
        
        # Optional: Simple test action
        print("Performing test swipe...")
        d.swipe(500, 200, 500, 800, duration=0.5)
        print("✓ Test swipe completed")
        
    except ValueError as e:
        print(f"✗ Setup failed: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    test_setup()
