#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Test swipe app Cài đặt từ trái sang phải
"""

import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import uiautomator2 as u2
import time

def test_swipe_app():
    """Test swipe app Cài đặt từ trái sang phải"""
    
    device_ip = "10.21.1.144"  # Thay bằng IP của bạn
    device_port = 9008
    
    print(f"Testing swipe app on {device_ip}:{device_port}")
    
    try:
        # Kết nối trực tiếp
        d = u2.connect_direct(device_ip, device_port)
        print("✓ Connected successfully")
        
        # Lấy kích thước màn hình
        w, h = d.window_size()
        print(f"Screen size: {w}x{h}")
        
        # Giả sử app "Cài đặt" ở giữa màn hình
        app_x = w // 2  # Giữa màn hình theo chiều ngang
        app_y = h // 2  # Giữa màn hình theo chiều dọc
        
        print(f"App position: ({app_x}, {app_y})")
        
        # Tọa độ swipe
        start_x = app_x - 200  # 200px bên trái app
        end_x = app_x + 200    # 200px bên phải app
        y = app_y
        
        print(f"Swipe from ({start_x}, {y}) to ({end_x}, {y})")
        
        # Thực hiện swipe
        # 1. Touch down tại điểm bắt đầu
        d.touch.down(start_x, y)
        print("✓ Touch down")
        
        # 2. Chờ một chút
        d.touch.sleep(0.1)
        
        # 3. Di chuyển đến điểm kết thúc
        d.touch.move(end_x, y)
        print("✓ Touch move")
        
        # 4. Chờ một chút
        d.touch.sleep(0.1)
        
        # 5. Touch up tại điểm kết thúc
        d.touch.up(end_x, y)
        print("✓ Touch up")
        
        print("✓ Swipe completed!")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    print("Testing swipe app...")
    test_swipe_app() 