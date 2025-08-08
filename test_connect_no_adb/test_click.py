#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test click với direct connection
"""
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))


import uiautomator2 as u2
import socket
import time

def test_click():
    """Test click operation with direct connection"""
    
    # Device IP - thay bằng IP thực của điện thoại
    device_ip = "10.21.1.144"  # IP của điện thoại bạn
    device_port = 9008  # Default u2.jar port
    
    print(f"Testing click on device at {device_ip}:{device_port}")
    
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
    
    # Test 2: Kết nối và test click
    print("\n2. Testing click operations...")
    try:
        # Connect directly to u2.jar without ADB
        d = u2.connect_direct(device_ip, device_port)
        print(f"✓ Connected to device at {device_ip}:{device_port}")
        
        # Get screen size
        w, h = d.window_size()
        print(f"   Screen size: {w}x{h}")
        
        # Test 1: Click ở center
        print("\n   Testing center click...")
        center_x, center_y = w//2, h//2
        print(f"   Clicking at center: ({center_x}, {center_y})")
        d.click(center_x, center_y)
        time.sleep(1)
        
        # Test 2: Click ở top-left
        print("\n   Testing top-left click...")
        top_left_x, top_left_y = 100, 100
        print(f"   Clicking at top-left: ({top_left_x}, {top_left_y})")
        d.click(top_left_x, top_left_y)
        time.sleep(1)
        
        # Test 3: Click ở bottom-right
        print("\n   Testing bottom-right click...")
        bottom_right_x, bottom_right_y = w-100, h-100
        print(f"   Clicking at bottom-right: ({bottom_right_x}, {bottom_right_y})")
        d.click(bottom_right_x, bottom_right_y)
        time.sleep(1)
        
        # Test 4: Click với relative coordinates (0.5, 0.5 = center)
        print("\n   Testing relative click (center)...")
        print("   Clicking at relative position (0.5, 0.5)")
        d.click(0.5, 0.5)  # Relative coordinates
        time.sleep(1)
        
        # Test 5: Click với relative coordinates (0.1, 0.1 = top-left)
        print("\n   Testing relative click (top-left)...")
        print("   Clicking at relative position (0.1, 0.1)")
        d.click(0.1, 0.1)  # Relative coordinates
        time.sleep(1)
        
        # Test 6: Click với relative coordinates (0.9, 0.9 = bottom-right)
        print("\n   Testing relative click (bottom-right)...")
        print("   Clicking at relative position (0.9, 0.9)")
        d.click(0.9, 0.9)  # Relative coordinates
        time.sleep(1)
        
        print("\n🎉 Click test completed successfully!")
        print("✅ Click operations work with direct connection!")
        
    except Exception as e:
        print(f"✗ Click test failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure u2.jar is running on device")
        print("2. Check if port 9008 is accessible")
        print("3. Verify device and PC are on same network")

if __name__ == "__main__":
    print("Testing click with direct connection...")
    test_click() 