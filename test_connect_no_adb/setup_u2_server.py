#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Setup u2.jar server on Android device
"""

import os
import subprocess
import time
import socket

# ADB path - thay đổi theo đường dẫn của bạn
ADB_PATH = r"C:\Users\Admin\AppData\Local\Android\Sdk\platform-tools\adb.exe"

def check_adb():
    """Check if ADB is available"""
    try:
        result = subprocess.run([ADB_PATH, 'version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def get_devices():
    """Get list of connected devices"""
    try:
        result = subprocess.run([ADB_PATH, 'devices'], capture_output=True, text=True)
        devices = []
        for line in result.stdout.strip().split('\n')[1:]:  # Skip header
            if line.strip() and 'device' in line:
                device_id = line.split('\t')[0]
                devices.append(device_id)
        return devices
    except Exception as e:
        print(f"✗ Error getting devices: {e}")
        return []

def get_device_ip(device_id):
    """Get IP address of device"""
    try:
        # Try to get IP from network device
        if ':' in device_id:
            return device_id.split(':')[0]
        
        # For USB device, get IP via shell command
        result = subprocess.run([ADB_PATH, '-s', device_id, 'shell', 'ip addr show wlan0 | grep inet'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            # Parse IP from output like "inet 192.168.1.100/24"
            for line in result.stdout.split('\n'):
                if 'inet ' in line and not 'inet6' in line:
                    ip = line.split()[1].split('/')[0]
                    return ip
        
        # Fallback: try other network interfaces
        result = subprocess.run([ADB_PATH, '-s', device_id, 'shell', 'ip addr show'], 
                              capture_output=True, text=True)
        for line in result.stdout.split('\n'):
            if 'inet ' in line and not 'inet6' in line and '127.0.0.1' not in line:
                ip = line.split()[1].split('/')[0]
                if ip.startswith('10.') or ip.startswith('192.168.'):
                    return ip
        
        return None
    except Exception as e:
        print(f"✗ Error getting device IP: {e}")
        return None

def select_device(devices):
    """Let user select a device"""
    if len(devices) == 1:
        return devices[0]
    
    print("\nMultiple devices found:")
    for i, device in enumerate(devices, 1):
        device_ip = get_device_ip(device)
        if device_ip:
            print(f"{i}. {device} (IP: {device_ip})")
        else:
            print(f"{i}. {device}")
    
    while True:
        try:
            choice = input(f"\nSelect device (1-{len(devices)}): ")
            idx = int(choice) - 1
            if 0 <= idx < len(devices):
                return devices[idx]
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Please enter a number.")

def setup_u2_server():
    """Setup u2.jar server on device"""
    
    print("Setting up u2.jar server on device...")
    
    # Check if ADB is available
    if not check_adb():
        print(f"✗ ADB not found at {ADB_PATH}")
        print("Please update ADB_PATH in this script")
        return False
    
    # Get connected devices
    print("1. Checking device connection...")
    devices = get_devices()
    if not devices:
        print("✗ No devices connected")
        print("Make sure:")
        print("- Device is connected via USB")
        print("- USB debugging is enabled")
        print("- Device is authorized")
        return False
    
    # Select device
    selected_device = select_device(devices)
    print(f"✓ Selected device: {selected_device}")
    
    # Get device IP
    device_ip = get_device_ip(selected_device)
    if device_ip:
        print(f"✓ Device IP: {device_ip}")
    else:
        print("⚠ Warning: Could not detect device IP")
        device_ip = input("Please enter device IP manually: ").strip()
    
    # Push u2.jar to device
    print("2. Pushing u2.jar to device...")
    jar_path = os.path.join(os.path.dirname(__file__), '..','uiautomator2', 'assets', 'u2.jar')
    if not os.path.exists(jar_path):
        print(f"✗ u2.jar not found at {jar_path}")
        return False
    
    try:
        result = subprocess.run([ADB_PATH, '-s', selected_device, 'push', jar_path, '/data/local/tmp/u2.jar'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ u2.jar pushed successfully")
        else:
            print(f"✗ Failed to push u2.jar: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Push error: {e}")
        return False
    
    # Start u2.jar server
    print("3. Starting u2.jar server...")
    try:
        # Start server in background
        cmd = "CLASSPATH=/data/local/tmp/u2.jar app_process / com.wetest.uia2.Main"
        process = subprocess.Popen([ADB_PATH, '-s', selected_device, 'shell', cmd], 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE)
        
        # Wait a bit for server to start
        time.sleep(3)
        
        # Check if server is running
        if process.poll() is None:
            print("✓ u2.jar server started successfully")
            print(f"  Process ID: {process.pid}")
            return device_ip
        else:
            stdout, stderr = process.communicate()
            print(f"✗ Server failed to start: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"✗ Start server error: {e}")
        return False

def test_server_connection(device_ip, port=9008):
    """Test if u2.jar server is accessible"""
    print(f"\n4. Testing server connection at {device_ip}:{port}...")
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex((device_ip, port))
        sock.close()
        
        if result == 0:
            print("✓ Server is accessible!")
            return True
        else:
            print("✗ Cannot connect to server")
            print("  Make sure device and PC are on same network")
            return False
    except Exception as e:
        print(f"✗ Connection test failed: {e}")
        return False

if __name__ == "__main__":
    print("=== u2.jar Server Setup ===")
    print(f"Using ADB at: {ADB_PATH}")
    
    device_ip = setup_u2_server()
    if device_ip:
        test_server_connection(device_ip)
        print(f"\n🎉 Setup completed!")
        print(f"Update test_direct_connection.py with IP: {device_ip}")
    else:
        print("\n❌ Setup failed. Please check the errors above.") 