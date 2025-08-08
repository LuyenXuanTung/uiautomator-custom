#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Simple test: Direct connection to u2.jar and swipe
"""

import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2
import socket
import time

def test_swipe():
    """Test swipe operation with direct connection"""
    
    # Device IP - thay bằng IP thực của điện thoại
    device_ip = "10.21.1.144"  # IP của điện thoại bạn
    device_port = 9008  # Default u2.jar port
    
    print(f"Testing swipe on device at {device_ip}:{device_port}")
    
    # Test 1: Kiểm tra kết nối mạng
    print("\n1. Testing network connectivity...")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex((device_ip, device_port))
        sock.close()
        
        if result == 0:
            print(f"✓ Network connection to {device_ip}:{device_port} is OK")
        else:
            print(f"✗ Cannot connect to {device_ip}:{device_port}")
            print("   Make sure u2.jar is running on device")
            return
    except Exception as e:
        print(f"✗ Network test failed: {e}")
        return
    
    # Test 2: Kết nối và swipe
    print("\n2. Testing swipe operation...")
    try:
        # Connect directly to u2.jar without ADB
        d = u2.connect_direct(device_ip, device_port)
        print(f"✓ Connected to device at {device_ip}:{device_port}")
        
        # Test swipe từ trên xuống dưới (swipe down)
        print("   Swiping down...")
        d.swipe(500, 200, 500, 800, duration=0.5)
        time.sleep(1)
        
        # Test swipe từ dưới lên trên (swipe up)
        print("   Swiping up...")
        d.swipe(500, 800, 500, 200, duration=0.5)
        time.sleep(1)
        
        # Test swipe từ trái sang phải
        print("   Swiping right...")
        d.swipe(200, 500, 800, 500, duration=0.5)
        time.sleep(1)
        
        # Test swipe từ phải sang trái
        print("   Swiping left...")
        d.swipe(800, 500, 200, 500, duration=0.5)
        
        print("\n🎉 Swipe test completed successfully!")
        
    except Exception as e:
        print(f"✗ Swipe test failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure u2.jar is running on device")
        print("2. Check if port 9008 is accessible")
        print("3. Verify device and PC are on same network")

if __name__ == "__main__":
    print("Testing swipe with direct connection...")
    test_swipe() 