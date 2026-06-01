import random
import tkinter as tk


CELL_SIZE = 24
GRID_WIDTH = 24
GRID_HEIGHT = 20
BOARD_WIDTH = CELL_SIZE * GRID_WIDTH
BOARD_HEIGHT = CELL_SIZE * GRID_HEIGHT
TICK_MS = 115

BG = "#ecf8f2"
GRID = "#d9ebe4"
SNAKE = "#2f9f83"
SNAKE_HEAD = "#1f7e6b"
FOOD = "#f28b74"
TEXT = "#20323f"


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("贪吃蛇小游戏")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.score_var = tk.StringVar()
        self.status_var = tk.StringVar()

        header = tk.Frame(root, bg=BG, padx=18, pady=14)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="贪吃蛇小游戏",
            font=("Microsoft YaHei", 18, "bold"),
            fg=TEXT,
            bg=BG,
        )
        title.pack(side="left")

        score = tk.Label(
            header,
            textvariable=self.score_var,
            font=("Microsoft YaHei", 12, "bold"),
            fg=SNAKE_HEAD,
            bg=BG,
        )
        score.pack(side="right")

        self.canvas = tk.Canvas(
            root,
            width=BOARD_WIDTH,
            height=BOARD_HEIGHT,
            bg="#fbfffd",
            highlightthickness=1,
            highlightbackground="#cfe3dc",
        )
        self.canvas.pack(padx=18, pady=(0, 10))

        footer = tk.Frame(root, bg=BG, padx=18)
        footer.pack(fill="x", pady=(0, 16))

        status = tk.Label(
            footer,
            textvariable=self.status_var,
            font=("Microsoft YaHei", 10),
            fg="#5f7180",
            bg=BG,
        )
        status.pack(side="left")

        restart = tk.Button(
            footer,
            text="重新开始",
            command=self.reset,
            relief="flat",
            bg="#dff6ef",
            fg=SNAKE_HEAD,
            activebackground="#c8ecdf",
            activeforeground=SNAKE_HEAD,
            padx=14,
            pady=6,
        )
        restart.pack(side="right")

        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.snake = []
        self.food = None
        self.score = 0
        self.running = False
        self.game_over = False
        self.after_id = None

        self.root.bind("<KeyPress>", self.on_key_press)
        self.reset()

    def reset(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        mid_x = GRID_WIDTH // 2
        mid_y = GRID_HEIGHT // 2
        self.snake = [(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0
        self.running = False
        self.game_over = False
        self.food = self.create_food()
        self.update_labels()
        self.draw()

    def update_labels(self):
        self.score_var.set(f"得分：{self.score}")
        if self.game_over:
            self.status_var.set("游戏结束，按 R 重新开始")
        elif self.running:
            self.status_var.set("空格暂停，方向键或 WASD 控制")
        else:
            self.status_var.set("按空格开始，方向键或 WASD 控制")

    def on_key_press(self, event):
        key = event.keysym.lower()
        directions = {
            "up": (0, -1),
            "w": (0, -1),
            "down": (0, 1),
            "s": (0, 1),
            "left": (-1, 0),
            "a": (-1, 0),
            "right": (1, 0),
            "d": (1, 0),
        }

        if key == "space":
            self.toggle_pause()
            return

        if key == "r":
            self.reset()
            return

        if key in directions and not self.game_over:
            new_direction = directions[key]
            if not self.is_reverse(new_direction):
                self.next_direction = new_direction
            if not self.running:
                self.toggle_pause()

    def toggle_pause(self):
        if self.game_over:
            return

        self.running = not self.running
        self.update_labels()
        if self.running and self.after_id is None:
            self.schedule_next_tick()

    def is_reverse(self, new_direction):
        return (
            new_direction[0] + self.direction[0] == 0
            and new_direction[1] + self.direction[1] == 0
        )

    def schedule_next_tick(self):
        self.after_id = self.root.after(TICK_MS, self.tick)

    def tick(self):
        self.after_id = None
        if not self.running or self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        if self.hit_wall(new_head) or self.hit_self(new_head):
            self.game_over = True
            self.running = False
            self.update_labels()
            self.draw()
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            self.food = self.create_food()
        else:
            self.snake.pop()

        self.update_labels()
        self.draw()
        self.schedule_next_tick()

    def hit_wall(self, point):
        x, y = point
        return x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT

    def hit_self(self, point):
        return point in self.snake

    def create_food(self):
        empty_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in self.snake
        ]
        return random.choice(empty_cells)

    def draw(self):
        self.canvas.delete("all")
        self.draw_grid()

        food_x, food_y = self.food
        self.draw_cell(food_x, food_y, FOOD, inset=5)

        for index, (x, y) in enumerate(self.snake):
            color = SNAKE_HEAD if index == 0 else SNAKE
            self.draw_cell(x, y, color, inset=3)

        if self.game_over:
            self.draw_game_over()

    def draw_grid(self):
        for x in range(0, BOARD_WIDTH + 1, CELL_SIZE):
            self.canvas.create_line(x, 0, x, BOARD_HEIGHT, fill=GRID)
        for y in range(0, BOARD_HEIGHT + 1, CELL_SIZE):
            self.canvas.create_line(0, y, BOARD_WIDTH, y, fill=GRID)

    def draw_cell(self, x, y, color, inset):
        left = x * CELL_SIZE + inset
        top = y * CELL_SIZE + inset
        right = (x + 1) * CELL_SIZE - inset
        bottom = (y + 1) * CELL_SIZE - inset
        self.canvas.create_oval(left, top, right, bottom, fill=color, outline="")

    def draw_game_over(self):
        self.canvas.create_rectangle(
            0,
            0,
            BOARD_WIDTH,
            BOARD_HEIGHT,
            fill="#fbfffd",
            stipple="gray50",
            outline="",
        )
        self.canvas.create_text(
            BOARD_WIDTH // 2,
            BOARD_HEIGHT // 2 - 18,
            text="游戏结束",
            fill=TEXT,
            font=("Microsoft YaHei", 28, "bold"),
        )
        self.canvas.create_text(
            BOARD_WIDTH // 2,
            BOARD_HEIGHT // 2 + 24,
            text=f"最终得分：{self.score}    按 R 重新开始",
            fill=SNAKE_HEAD,
            font=("Microsoft YaHei", 13, "bold"),
        )


if __name__ == "__main__":
    app = tk.Tk()
    SnakeGame(app)
    app.mainloop()
