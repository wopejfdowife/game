import tkinter as tk
import random

class CatchTheSquare:
    def __init__(self, root):
        self.root = root
        self.root.title("Поймай квадрат 🎯")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.score = 0
        self.time_left = 30
        self.timer_id = None
        self.running = False


        top_frame = tk.Frame(root, bg="#1e1e2e")
        top_frame.pack(pady=10, fill="x")

        self.score_label = tk.Label(
            top_frame, text="Очки: 0",
            font=("Arial", 16, "bold"), fg="#a6e3a1", bg="#1e1e2e"
        )
        self.score_label.pack(side="left", padx=20)

        self.time_label = tk.Label(
            top_frame, text="Время: 30",
            font=("Arial", 16, "bold"), fg="#f38ba8", bg="#1e1e2e"
        )
        self.time_label.pack(side="right", padx=20)

        
        self.canvas = tk.Canvas(
            root, width=560, height=380, bg="#313244", highlightthickness=0
        )
        self.canvas.pack(pady=10)

        
        self.start_button = tk.Button(
            root, text="▶ Начать игру", font=("Arial", 14, "bold"),
            bg="#89b4fa", fg="#1e1e2e", activebackground="#74c7ec",
            relief="flat", padx=20, pady=8, command=self.start_game
        )
        self.start_button.pack(pady=10)

        self.square = None
        self.show_start_screen()

    def show_start_screen(self):
        self.canvas.delete("all")
        self.canvas.create_text(
            280, 150, text="Поймай квадрат!",
            font=("Arial", 28, "bold"), fill="#cdd6f4"
        )
        self.canvas.create_text(
            280, 210, text="Кликай по красному квадрату как можно быстрее",
            font=("Arial", 13), fill="#bac2de"
        )
        self.canvas.create_text(
            280, 240, text="У тебя 30 секунд ⏱",
            font=("Arial", 13), fill="#bac2de"
        )

    def start_game(self):
        self.score = 0
        self.time_left = 30
        self.running = True
        self.score_label.config(text="Очки: 0")
        self.time_label.config(text="Время: 30")
        self.start_button.config(state="disabled", text="Игра идёт...")

        self.canvas.delete("all")
        self.spawn_square()
        self.countdown()

    def spawn_square(self):
        self.canvas.delete("square")
        if not self.running:
            return

        # Случайный размер и позиция
        size = random.randint(40, 70)
        x = random.randint(10, 560 - size - 10)
        y = random.randint(10, 380 - size - 10)

        self.square = self.canvas.create_rectangle(
            x, y, x + size, y + size,
            fill="#f38ba8", outline="#f5e0dc", width=2, tags="square"
        )
        self.canvas.tag_bind("square", "<Button-1>", self.on_hit)

    def on_hit(self, event):
        if not self.running:
            return
        self.score += 1
        self.score_label.config(text=f"Очки: {self.score}")
        self.spawn_square()

    def countdown(self):
        if not self.running:
            return
        if self.time_left <= 0:
            self.end_game()
            return
        self.time_label.config(text=f"Время: {self.time_left}")
        self.time_left -= 1
        self.timer_id = self.root.after(1000, self.countdown)

    def end_game(self):
        self.running = False
        self.canvas.delete("all")
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        self.canvas.create_text(
            280, 120, text="⏰ Время вышло!",
            font=("Arial", 26, "bold"), fill="#f9e2af"
        )
        self.canvas.create_text(
            280, 190, text=f"Твой результат: {self.score}",
            font=("Arial", 22, "bold"), fill="#a6e3a1"
        )

        # Похвала в зависимости от очков
        if self.score >= 20:
            msg = "Ого, да ты снайпер!"
        elif self.score >= 12:
            msg = "Отличный результат! "
        elif self.score >= 6:
            msg = "Хорошо! Попробуй ещё "
        else:
            msg = "Есть куда расти"

        self.canvas.create_text(
            280, 240, text=msg,
            font=("Arial", 14), fill="#cdd6f4"
        )

        self.start_button.config(state="normal", text="🔄 Играть снова")


if __name__ == "__main__":
    root = tk.Tk()
    game = CatchTheSquare(root)
    root.mainloop()