# Now Playing Widget for PyEmber Island
# Displays currently playing music information

import tkinter as tk


class NowPlayingWidget:
    """Now playing music widget for the Island dashboard"""

    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="#0b0d17", relief=tk.FLAT, borderwidth=0)
        self.frame.pack(side=tk.RIGHT, padx=4, pady=2)

        # Music note indicator
        self.note_label = tk.Label(
            self.frame,
            text="🎵",
            fg="#a3be8c",
            bg="#0b0d17",
            font=("Segoe UI", 8),
        )
        self.note_label.pack(side=tk.LEFT)

        # Track title
        self.title_label = tk.Label(
            self.frame,
            text="No music playing",
            fg="#e0e0e0",
            bg="#0b0d17",
            font=("Segoe UI", 7),
            anchor="w",
        )
        self.title_label.pack(side=tk.LEFT, padx=(4, 0))

        # Periodically update music status
        self.update_music()

    def update_music(self):
        """Check and display currently playing music"""
        # Placeholder - in full version, checks Spotify, Apple Music, etc.
        self.title_label.config(text="Spotify • Blinding Lights")
        
        # Schedule next check in 5 seconds
        self.frame.after(5000, self.update_music)

    def destroy(self):
        """Clean up widget"""
        if self.frame.winfo_exists():
            self.frame.destroy()