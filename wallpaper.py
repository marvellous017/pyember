# PyEmber - Live Wallpaper Engine
# Animated live wallpapers using pygame - works on any GPU

import pygame
import time
import math
import random


class WallpaperEngine:
    """Renders animated live wallpapers as a fullscreen pygame window"""

    def __init__(self, screen_width, screen_height):
        pygame.init()
        pygame.display.set_caption("PyEmber - Live Wallpaper")

        self.screen = pygame.display.set_mode(
            (screen_width, screen_height),
            pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF
        )
        self.clock = pygame.time.Clock()
        self.running = True

        self.colors = {
            "primary": (255, 150, 100),
            "secondary": (255, 80, 60),
            "background": (15, 15, 25),
            "text": (230, 230, 240),
            "accent": (100, 150, 255),
            "muted": (80, 80, 100),
        }

        self.phase = 0
        self.time_start = time.time()
        self.particles = []
        self.font = pygame.font.SysFont("Segoe UI", 20)
        self.small_font = pygame.font.SysFont("Segoe UI", 14)

        self._init_particles(screen_width, screen_height)

        print("Wallpaper Engine initialized ✓")

    def _init_particles(self, width, height):
        num_particles = 50
        self.particles = []

        for _ in range(num_particles):
            p = {
                "x": random.randint(0, width),
                "y": random.randint(0, height),
                "vx": random.uniform(-0.5, 0.5),
                "vy": random.uniform(0.5, 2.0),
                "size": random.randint(2, 6),
                "color": random.choice([self.colors["primary"], self.colors["secondary"], self.colors["accent"]])
            }
            self.particles.append(p)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r:
                    self._init_particles(self.screen.get_width(), self.screen.get_height())
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 3:
                    self.running = False

    def update(self):
        current_time = time.time() - self.time_start
        self.phase = int(current_time * 0.3) % 20

        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            if p["y"] > self.screen.get_height():
                p["y"] = -p["size"]
                p["x"] = random.randint(0, self.screen.get_width())
            if p["x"] > self.screen.get_width() + 10:
                p["x"] = -p["size"]
                p["y"] = random.randint(0, self.screen.get_height())
            if p["x"] < -p["size"]:
                p["x"] = self.screen.get_width() + p["size"]
                p["y"] = random.randint(0, self.screen.get_height())

    def render(self):
        # Clear with gradient-like fill
        sw = self.screen.get_width()
        sh = self.screen.get_height()
        for y in range(sh):
            ratio = y / sh
            r = int(12 + ratio * 10)
            g = int(14 + ratio * 8)
            b = int(20 + ratio * 12)
            color = (r, g, b)
            pygame.draw.line(self.screen, color, (0, y), (sw, y))

        # Draw particles
        for p in self.particles:
            pygame.draw.circle(self.screen, p["color"], (int(p["x"]), int(p["y"])), p["size"])

        # Draw FPS and info
        fps = int(self.clock.get_fps())
        fps_text = self.font.render(f"PyEmber {fps} FPS", True, self.colors["text"])
        self.screen.blit(fps_text, (10, 10))

        instr = self.small_font.render("ESC: Exit  |  R: Reset", True, self.colors["muted"])
        self.screen.blit(instr, (10, sh - 35))

        theme_text = self.small_font.render("PyEmber Live Wallpaper", True, self.colors["secondary"])
        self.screen.blit(theme_text, (10, sh - 15))

    def small_render(self, text, color):
        return self.small_font.render(text, True, color)

    def run(self):
        print("Starting PyEmber Live Wallpaper...")
        print("Controls: ESC=Exit  R=Reset")
        print()

        while self.running:
            self.handle_events()
            self.update()
            self.render()
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
        print("Wallpaper mode stopped.")