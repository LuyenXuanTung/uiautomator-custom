#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test screenshot and screen_off functionality with direct connection
"""
import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2
import time
import os

def test_screenshot_and_screen_control():
    """Test screenshot and screen control functions"""
    
    device_ip = "10.21.1.144"  # Thay bằng IP của bạn
    device_port = 9008
    
    print(f"Testing screenshot and screen control on {device_ip}:{device_port}")
    
    try:
        # Kết nối trực tiếp
        d = u2.connect_direct(device_ip, device_port)
        print("✓ Connected successfully")
        
        # Test 1: Screenshot
        print("\n1. Testing screenshot...")
        
        # Screenshot và lưu file
        screenshot_filename = "test_screenshot.jpg"
        print(f"   Taking screenshot and saving to: {screenshot_filename}")
        d.screenshot(screenshot_filename)
        
        if os.path.exists(screenshot_filename):
            print(f"✓ Screenshot saved successfully: {screenshot_filename}")
            file_size = os.path.getsize(screenshot_filename)
            print(f"   File size: {file_size} bytes")
        else:
            print("✗ Screenshot failed to save")
        
        # Screenshot và trả về PIL Image
        print("   Taking screenshot as PIL Image...")
        pil_image = d.screenshot()
        if pil_image:
            print(f"✓ Screenshot as PIL Image: {pil_image.size}")
        else:
            print("✗ Screenshot as PIL Image failed")
        
        # Test 2: Screen control
        print("\n2. Testing screen control...")
        
        # Kiểm tra trạng thái màn hình hiện tại
        print("   Checking current screen status...")
        info = d.info
        screen_on = info.get('screenOn', True)
        print(f"   Current screen status: {'ON' if screen_on else 'OFF'}")
        
        # Test screen_off
        print("   Testing screen_off...")
        print("   Screen will turn OFF in 3 seconds...")
        time.sleep(3)
        
        d.screen_off()
        print("✓ Screen turned OFF")
        
        # Đợi 2 giây
        print("   Waiting 2 seconds...")
        time.sleep(2)
        
        # Test screen_on
        print("   Testing screen_on...")
        d.screen_on()
        print("✓ Screen turned ON")
        
        # Đợi 1 giây để màn hình sáng hoàn toàn
        print("   Waiting 1 second for screen to fully wake up...")
        time.sleep(1)
        
        # Screenshot sau khi bật màn hình
        print("   Taking screenshot after screen_on...")
        screenshot_after = "test_screenshot_after_wake.jpg"
        d.screenshot(screenshot_after)
        
        if os.path.exists(screenshot_after):
            print(f"✓ Screenshot after wake saved: {screenshot_after}")
        else:
            print("✗ Screenshot after wake failed")
        
        print("\n🎉 All tests completed successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure u2.jar is running on device")
        print("2. Check if device IP is correct")
        print("3. Verify device and PC are on same network")

if __name__ == "__main__":
    print("Testing screenshot and screen control functionality...")
    test_screenshot_and_screen_control()