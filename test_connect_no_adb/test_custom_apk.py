#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test script for custom APK installation
"""
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


import uiautomator2 as u2
import time

def test_custom_apk():
    try:
        print("Connecting to device...")
        d = u2.connect()
        print(f"Connected to device: {d.serial}")
        
        print("Testing device info...")
        info = d.info
        print(f"Device info: {info}")

        # Test text input thay vì swipe
        print("\nTesting text input...")
        print("   Mở app Notes hoặc bất kỳ text field nào")
        input("   Nhấn Enter khi sẵn sàng để nhập text...")
        
        # Nhập text
        text_to_input = "Hello from Custom APK Test"
        print(f"   Đang nhập: '{text_to_input}'")
        d.send_keys(text_to_input)
        time.sleep(2)
        
        print("Test completed successfully!")
        
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_custom_apk() 