#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test chỉ nhập text với direct connection (không cần ADB)
"""

import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2
import time

def type_character_by_character(d, text, delay=0.1):
    """Gõ từng ký tự một với delay"""
    print(f"   Gõ từng ký tự: '{text}'")
    for char in text:
        d.send_keys(char)
        time.sleep(delay)
        print(f"     Đã gõ: '{char}'")

def test_input_only():
    """Test chỉ nhập text không cần ADB"""
    
    device_ip = "10.21.1.144"
    device_port = 9008
    
    print(f"Testing text input without ADB on {device_ip}:{device_port}")
    
    try:
        # Kết nối trực tiếp không cần ADB
        d = u2.connect_direct(device_ip, device_port)
        print("✓ Connected successfully without ADB")
        
        # Test 2: Gõ từng ký tự một
        print("\n2. Testing character-by-character typing...")
        print("   Mở text field mới")
        input("   Nhấn Enter khi sẵn sàng...")
        
        text_to_type = "Luyen Xuan Tung"
        type_character_by_character(d, text_to_type, delay=0.2)
        
        print("✅ Character-by-character typing completed!")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    print("Testing text input without ADB...")
    test_input_only() 