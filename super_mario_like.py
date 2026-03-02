import tkinter as tk
from dataclasses import dataclass


WIDTH = 960
HEIGHT = 540
GROUND_Y = 490
GRAVITY = 0.9
MOVE_SPEED = 6
JUMP_VELOCITY = -16


@dataclass
class RectEntity:
    x: float
    y: float
    w: float
    h: float

    @property
    def left(self):
        return self.x

    @property
    def right(self):
        return self.x + self.w

    @property
    def top(self):
        return self.y

    @property
    def bottom(self):
        return self.y + self.h

    def intersects(self, other: "RectEntity") -> bool:
        return not (
            self.right <= other.left
            or self.left >= other.right
            or self.bottom <= other.top
            or self.top >= other.bottom
        )


class PlatformerGame:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Super Python Bros")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#8dd8ff", highlightthickness=0)
        self.canvas.pack()

        self.keys = set()
        self.running = True

        self.world_width = 3200
        self.camera_x = 0

        self.player = RectEntity(100, GROUND_Y - 46, 34, 46)
        self.vx = 0
        self.vy = 0
        self.on_ground = False

        self.lives = 3
        self.score = 0

        self.platforms = [
            RectEntity(0, GROUND_Y, self.world_width, HEIGHT - GROUND_Y),
            RectEntity(260, 410, 180, 24),
            RectEntity(560, 350, 200, 24),
            RectEntity(890, 300, 130, 24),
            RectEntity(1170, 380, 220, 24),
            RectEntity(1500, 340, 160, 24),
            RectEntity(1770, 280, 190, 24),
            RectEntity(2080, 370, 180, 24),
            RectEntity(2360, 320, 140, 24),
            RectEntity(2570, 270, 170, 24),
        ]

        self.coins = [
            RectEntity(300, 370, 18, 18),
            RectEntity(350, 370, 18, 18),
            RectEntity(620, 310, 18, 18),
            RectEntity(930, 260, 18, 18),
            RectEntity(1240, 340, 18, 18),
            RectEntity(1545, 300, 18, 18),
            RectEntity(1840, 240, 18, 18),
            RectEntity(2140, 330, 18, 18),
            RectEntity(2410, 280, 18, 18),
            RectEntity(2640, 230, 18, 18),
        ]

        self.enemies = [
            {"rect": RectEntity(700, GROUND_Y - 30, 30, 30), "vx": 2, "min_x": 650, "max_x": 820},
            {"rect": RectEntity(1320, GROUND_Y - 30, 30, 30), "vx": 2, "min_x": 1240, "max_x": 1450},
            {"rect": RectEntity(2200, GROUND_Y - 30, 30, 30), "vx": 2.4, "min_x": 2140, "max_x": 2330},
        ]

        self.goal = RectEntity(self.world_width - 80, GROUND_Y - 140, 26, 140)
        self.start_pos = (100, GROUND_Y - 46)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)

        self.game_loop()

    def on_key_press(self, event):
        self.keys.add(event.keysym.lower())

    def on_key_release(self, event):
        self.keys.discard(event.keysym.lower())

    def respawn(self):
        self.player.x, self.player.y = self.start_pos
        self.vx = 0
        self.vy = 0
        self.camera_x = max(0, self.player.x - WIDTH * 0.35)

    def update_player(self):
        self.vx = 0
        if "left" in self.keys or "a" in self.keys:
            self.vx = -MOVE_SPEED
        if "right" in self.keys or "d" in self.keys:
            self.vx = MOVE_SPEED

        if ("space" in self.keys or "up" in self.keys or "w" in self.keys) and self.on_ground:
            self.vy = JUMP_VELOCITY
            self.on_ground = False

        self.player.x += self.vx
        self.player.x = max(0, min(self.player.x, self.world_width - self.player.w))

        self.vy += GRAVITY
        self.player.y += self.vy

        self.on_ground = False

        for plat in self.platforms:
            if self.player.intersects(plat):
                prev_bottom = self.player.bottom - self.vy
                prev_top = self.player.top - self.vy

                if self.vy > 0 and prev_bottom <= plat.top + 4:
                    self.player.y = plat.top - self.player.h
                    self.vy = 0
                    self.on_ground = True
                elif self.vy < 0 and prev_top >= plat.bottom - 4:
                    self.player.y = plat.bottom
                    self.vy = 0

        if self.player.y > HEIGHT + 200:
            self.lives -= 1
            self.respawn()

    def update_enemies(self):
        for enemy in self.enemies:
            rect = enemy["rect"]
            rect.x += enemy["vx"]
            if rect.x <= enemy["min_x"] or rect.x >= enemy["max_x"]:
                enemy["vx"] *= -1

            if self.player.intersects(rect):
                if self.vy > 2 and self.player.bottom - rect.top < 20:
                    self.vy = JUMP_VELOCITY * 0.6
                    self.score += 100
                    rect.x = -1000
                    rect.y = -1000
                else:
                    self.lives -= 1
                    self.respawn()
                    break

    def collect_coins(self):
        kept = []
        for coin in self.coins:
            if self.player.intersects(coin):
                self.score += 10
            else:
                kept.append(coin)
        self.coins = kept

    def update_camera(self):
        target = self.player.x - WIDTH * 0.35
        self.camera_x = max(0, min(target, self.world_width - WIDTH))

    def draw_background(self):
        self.canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#8dd8ff", outline="")
        self.canvas.create_oval(700, 60, 790, 150, fill="#fff9bf", outline="")
        for i in range(6):
            x = (i * 300) - (self.camera_x * 0.25 % 300)
            self.canvas.create_oval(x + 30, 90, x + 120, 150, fill="white", outline="")
            self.canvas.create_oval(x + 80, 60, x + 170, 145, fill="white", outline="")
            self.canvas.create_oval(x + 130, 90, x + 220, 150, fill="white", outline="")

    def draw_world(self):
        for plat in self.platforms:
            x1 = plat.x - self.camera_x
            x2 = x1 + plat.w
            color = "#5cb85c" if plat.y == GROUND_Y else "#7a4b27"
            self.canvas.create_rectangle(x1, plat.y, x2, plat.y + plat.h, fill=color, outline="#4d2e17")

        for coin in self.coins:
            x1 = coin.x - self.camera_x
            self.canvas.create_oval(x1, coin.y, x1 + coin.w, coin.y + coin.h, fill="#ffd23f", outline="#e6a700", width=2)

        for enemy in self.enemies:
            rect = enemy["rect"]
            x1 = rect.x - self.camera_x
            self.canvas.create_rectangle(x1, rect.y, x1 + rect.w, rect.y + rect.h, fill="#c0392b", outline="#6c1e17")
            self.canvas.create_oval(x1 + 4, rect.y + 8, x1 + 11, rect.y + 15, fill="white", outline="")
            self.canvas.create_oval(x1 + 19, rect.y + 8, x1 + 26, rect.y + 15, fill="white", outline="")

        gx = self.goal.x - self.camera_x
        self.canvas.create_rectangle(gx, self.goal.y, gx + self.goal.w, self.goal.y + self.goal.h, fill="#f5f5f5", outline="#444")
        self.canvas.create_polygon(gx + self.goal.w, self.goal.y, gx + self.goal.w + 60, self.goal.y + 20, gx + self.goal.w, self.goal.y + 40, fill="#2ecc71", outline="#1d7c45")

        px = self.player.x - self.camera_x
        self.canvas.create_rectangle(px, self.player.y, px + self.player.w, self.player.y + self.player.h, fill="#2d63ff", outline="#16378f")
        self.canvas.create_rectangle(px + 6, self.player.y + 6, px + 28, self.player.y + 20, fill="#f9d29d", outline="")

    def draw_hud(self):
        text = f"Score: {self.score}   Lives: {self.lives}   Coins left: {len(self.coins)}"
        self.canvas.create_text(20, 20, text=text, fill="#1a1a1a", anchor="w", font=("Helvetica", 16, "bold"))

    def draw_message(self, msg):
        self.canvas.create_rectangle(180, 180, WIDTH - 180, HEIGHT - 180, fill="#000000", stipple="gray50", outline="")
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2 - 30, text=msg, fill="white", font=("Helvetica", 30, "bold"))
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2 + 20, text="Press R to restart or Q to quit", fill="white", font=("Helvetica", 16))

    def restart(self):
        self.__init__(self.root)

    def game_loop(self):
        if not self.running:
            return

        if "q" in self.keys:
            self.root.destroy()
            return

        self.canvas.delete("all")

        if self.lives <= 0:
            self.draw_background()
            self.draw_world()
            self.draw_hud()
            self.draw_message("Game Over")
            if "r" in self.keys:
                self.restart()
                return
            self.root.after(16, self.game_loop)
            return

        if self.player.intersects(self.goal):
            self.draw_background()
            self.draw_world()
            self.draw_hud()
            self.draw_message("You Win!")
            if "r" in self.keys:
                self.restart()
                return
            self.root.after(16, self.game_loop)
            return

        self.update_player()
        self.update_enemies()
        self.collect_coins()
        self.update_camera()

        self.draw_background()
        self.draw_world()
        self.draw_hud()

        self.root.after(16, self.game_loop)


def main():
    root = tk.Tk()
    PlatformerGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
