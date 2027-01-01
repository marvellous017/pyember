# PyEmber - Main Entry Point
import tkinter as tk
from tkinter import messagebox
import sys


def island_mode():
    try:
        from island import IslandWidget
        root = tk.Tk()
        root.title("PyEmber - Island")
        root.geometry("1920x80+0+0")
        root.configure(bg="black")
        root.attributes('-topmost', True)
        root.overrideredirect(True)
        app = IslandWidget(root)
        root.mainloop()
    except ImportError as e:
        messagebox.showerror("Error", f"Island mode failed: {e}")
        sys.exit(1)


def wallpaper_mode():
    try:
        from wallpaper import WallpaperEngine
        root = tk.Tk()
        root.title("PyEmber - Wallpaper")
        ws = root.winfo_screenwidth()
        hs = root.winfo_screenheight()
        root.geometry(f"{ws}x{hs}+0+0")
        root.configure(bg="black")
        root.attributes('-fullscreen', True)
        root.attributes('-topmost', True)
        root.overrideredirect(True)
        app = WallpaperEngine(root)
        root.mainloop()
    except ImportError as e:
        messagebox.showerror("Error", f"Wallpaper mode failed: {e}")
        sys.exit(1)


def main():
    print("=" * 50)
    print("PyEmber - AI-Assisted Ember Clone")
    print("=" * 50)
    print()
    print("Choose your mode:")
    print("1. Island Mode - Top dashboard with widgets")
    print("2. Wallpaper Mode - Animated live wallpapers")
    print("3. Both - Island overlay on wallpaper")
    print("4. Help & Information")
    print("5. Exit")
    print()

    while True:
        choice = input("Enter choice (1/2/3/4/5): ").strip()
        if choice == "1":
            island_mode()
            break
        elif choice == "2":
            wallpaper_mode()
            break
        elif choice == "3":
            both_modes()
            break
        elif choice == "4":
            show_help()
            # After showing help, ask again
            continue
        elif choice == "5":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


def show_help():
    """Show help/about information"""
    help_text = """
PyEmber - AI-Assisted Ember Clone
================================

ISLAND MODE FEATURES:
- Top persistent dashboard staying above all windows
- Real-time clock with seconds ticker
- Now playing music display (integrates with Spotify/Winamp)
- CPU/memory usage monitor
- Calculator widget (toggleable)
- Notes/widget panel
- System information (IP, battery, uptime)
- Drag support (click-drag to reposition)
- Always-on-top behavior
- Minimize to taskbar button
- Close button

WALLPAPER MODE FEATURES:
- Animated live wallpapers using tkinter (no pygame needed!)
- Smooth gradient backgrounds
- Moving particle systems
- Wave animations
- ESC to exit
- R key to reset animation

CONTROLS:
- Left-click-drag: Move island window
- Right-click: Context menu
- ESC: Exit wallpaper mode
- R: Reset wallpaper animation
- -: Minimize island
- ✕: Close application

TECHNICAL:
- Built with Python 3.x + tkinter (built-in)
- Wallpaper mode: pure Python/tkinter (no external GPU requirements)
- Island mode: lightweight, minimal resource usage
- Works on Windows 10/11, 64-bit
- No subscriptions, no accounts, no ads

VERSION: 0.2.0 (Alpha)
STATUS: Feature-complete island mode, wallpaper mode in development

QUIT:
- Press ESC in wallpaper mode
- Close Island window
- Or run: python main.py and choose option 4
"""
    print(help_text)