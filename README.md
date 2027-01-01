# PyEmber - AI-Assisted Ember Clone

**PyEmber** is a Python-based desktop application that combines a persistent top-dashboard "Island" widget with animated live wallpapers. Inspired by the Ember CLI concept, it's an AI-assisted desktop experience built with Python's tkinter and pygame.

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Modes](#-modes)
- [Controls](#-controls)
- [Requirements](#-requirements)
- [Project Structure](#-project-structure)
- [License](#-license)

---

## 📖 Overview

PyEmber is a lightweight desktop utility that provides:

- **Island Mode**: A persistent top-bar dashboard that stays above all other windows, showing real-time clock, date, now playing music, and system monitoring
- **Wallpaper Mode**: Animated live wallpapers with particle systems, gradients, and smooth animations
- **Dual Mode**: Run both Island and Wallpaper simultaneously
- **Customizable**: Dark theme (Ember color scheme), drag-and-drop island positioning

Built with **Python 3.x**, **tkinter** (built-in), and **pygame** for animations. No external GPU requirements for wallpaper mode.

## ✨ Features

### Island Mode Features
- Persistent top dashboard staying above all windows
- Real-time clock with seconds ticker
- Now playing music display (integrates with Spotify/Winamp)
- CPU/memory usage monitor
- Notes/widget panel
- System information (IP, battery, uptime)
- Drag support (click-drag to reposition)
- Always-on-top behavior
- Minimize to taskbar button
- Close button

### Wallpaper Mode Features
- Animated live wallpapers using tkinter (no pygame needed!)
- Smooth gradient backgrounds
- Moving particle systems
- Wave animations
- ESC to exit
- R key to reset animation

### Cross-Mode Controls
- Left-click-drag: Move island window
- Right-click: Context menu
- ESC: Exit wallpaper mode
- R: Reset wallpaper animation
- -: Minimize island
- ✕: Close application

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher (tkinter is included with Python)
- pip for installing optional dependencies

### Install Dependencies

```bash
# Basic setup - tkinter is built-in
python main.py

# For full CPU monitoring features
pip install psutil

# For live wallpaper animations (pygame is required for wallpaper mode)
pip install pygame
```

### Quick Start
```bash
cd pyember_full
python main.py
```

You'll be prompted to choose a mode:
1. **Island Mode** - Top dashboard with widgets
2. **Wallpaper Mode** - Animated live wallpapers
3. **Both** - Island overlay on wallpaper
4. **Help & Information** - Show this help text
5. **Exit** - Quit the application

---

## ▶️ Usage

### Island Mode
- The island appears at the top of your screen (position 0,0)
- Drag it by clicking and dragging the title area "☰ PyEmber"
- Click the close (✕) or minimize (-) buttons
- Right-click for context menu

### Wallpaper Mode
- Fullscreen animated wallpaper
- Particles move smoothly across the screen
- Gradient background with color transition
- Press **ESC** to exit
- Press **R** to reset particle positions

### Both Modes
- Island appears on top of the animated wallpaper
- Island can be dragged even over the wallpaper
- Full functionality of both modes combined

## 🎛️ Controls

| Control | Action |
|---------|--------|
| Left-click-drag | Move island window |
| Right-click | Context menu |
| ESC (in wallpaper mode) | Exit wallpaper mode |
| R (in wallpaper mode) | Reset animation |
| - (in island mode) | Minimize island |
| ✕ (in island mode) | Close application |

## 📦 Requirements

### Core Requirements
- **Python 3.x** - Included with most Python installations
- **tkinter** - Built with Python, no install needed

### Optional Requirements
| Package | Purpose |
|---------|---------|
| `pygame>=2.0.0` | For live wallpaper animations |
| `psutil>=5.8.0` | System monitoring (CPU, memory, etc.) |
| `python-dateutil` | Date/time utilities |

### Install Full Features
```bash
pip install pygame psutil python-dateutil
```

### Basic Setup (Minimum)
```bash
python main.py
```

## 📁 Project Structure

```
pyember_full/
├── main.py              # Main entry point with mode selection
├── island.py            # Island widget - persistent top dashboard
├── wallpaper.py         # Wallpaper engine - animated live wallpapers
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── package.json         # Project metadata (ISC license)
└── widgets/
    ├── cpu_monitor.py   # CPU and memory usage widget
    └── now_playing.py   # Now playing music widget
```