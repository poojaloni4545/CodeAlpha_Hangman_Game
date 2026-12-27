
import tkinter as tk
import random

# ============== GAME DATA ==============

CATEGORIES = {
    "FRUITS": ["apple", "banana", "mango", "orange", "grapes"],
    "ANIMALS": ["tiger", "lion", "rabbit", "monkey", "giraffe"],
    "TECH": ["python", "computer", "keyboard", "internet", "software"],
    "SPORTS": ["cricket", "football", "hockey", "tennis", "badminton"]
}

BG = "#10101F"
CARD = "#1B1B30"
CARD2 = "#252540"
PURPLE = "#925CFF"
PINK = "#EC4899"
WHITE = "#F8FAFC"
GREY = "#A5A5BD"
GREEN = "#22C55E"
RED = "#F43F5E"
CYAN = "#38BDF8"


class HangmanGame:

    def __init__(self, root):
        self.root = root
        self.root.title("Hangman | Word Challenge")
        self.root.geometry("950x720")
        self.root.minsize(820, 650)
        self.root.configure(bg=BG)

        self.wins = 0
        self.losses = 0
        self.secret_word = ""
        self.guessed = []
        self.attempts = 6
        self.game_over = False

        self.home_screen()

    # ============== UTILITIES ==============

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def label(self, parent, text, size=12, color=WHITE,
              bold=False, bg=None):
        return tk.Label(
            parent,
            text=text,
            font=("Segoe UI", size, "bold" if bold else "normal"),
            fg=color,
            bg=bg or CARD
        )

    def button(self, parent, text, command,
               bg=PURPLE, width=18):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 11, "bold"),
            bg=bg,
            fg=WHITE,
            activebackground="#7040D0",
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            width=width,
            pady=11
        )

    def header(self, subtitle):
        self.label(
            self.root, "✦  HANGMAN", 25, PURPLE, True, BG
        ).pack(pady=(22, 3))

        self.label(
            self.root, subtitle, 10, GREY, False, BG
        ).pack(pady=(0, 15))

    # ============== HOME SCREEN ==============

    def home_screen(self):
        self.clear()
        self.header("THE ULTIMATE WORD GUESSING CHALLENGE")

        card = tk.Frame(self.root, bg=CARD, padx=45, pady=35)
        card.pack(pady=35)

        self.label(
            card, "READY TO PLAY?", 30, WHITE, True
        ).pack(pady=15)

        self.label(
            card, "Guess the hidden word before your attempts run out.",
            11, GREY
        ).pack(pady=8)

        self.label(
            card, "✦  THINK  •  GUESS  •  WIN  ✦",
            12, CYAN, True
        ).pack(pady=22)

        self.button(
            card, "▶  PLAY GAME", self.category_screen,
            PURPLE, 23
        ).pack(pady=10)

        self.button(
            card, "✕  EXIT", self.root.destroy,
            "#39344D", 23
        ).pack(pady=8)

        stats = tk.Frame(self.root, bg=BG)
        stats.pack(pady=15)

        self.stat_card(stats, "TOTAL WINS", self.wins, GREEN)
        self.stat_card(stats, "TOTAL LOSSES", self.losses, RED)

        self.label(
            self.root, "MADE WITH PYTHON  •  TKINTER",
            9, GREY, False, BG
        ).pack(side="bottom", pady=15)

    def stat_card(self, parent, title, value, color):
        frame = tk.Frame(parent, bg=CARD, padx=35, pady=15)
        frame.pack(side="left", padx=12)

        self.label(frame, title, 9, GREY, True).pack()
        self.label(frame, str(value), 23, color, True).pack()

    # ============== CATEGORY SCREEN ==============

    def category_screen(self):
        self.clear()
        self.header("CHOOSE YOUR WORD CATEGORY")

        self.label(
            self.root, "SELECT A CHALLENGE", 20, WHITE, True, BG
        ).pack(pady=15)

        grid = tk.Frame(self.root, bg=BG)
        grid.pack(pady=20)

        category_data = [
            ("🍎", "FRUITS", "Sweet and juicy words"),
            ("🐯", "ANIMALS", "Wildlife and creatures"),
            ("💻", "TECH", "Technology and computers"),
            ("⚽", "SPORTS", "Games and activities")
        ]

        for i, (emoji, name, description) in enumerate(category_data):

            card = tk.Frame(
                grid, bg=CARD, width=270, height=145
            )
            card.grid(
                row=i // 2,
                column=i % 2,
                padx=12,
                pady=12
            )
            card.pack_propagate(False)

            self.label(
                card, emoji + "  " + name, 17, PURPLE, True
            ).pack(pady=(18, 5))

            self.label(
                card, description, 10, GREY
            ).pack(pady=4)

            self.button(
                card, "PLAY NOW  →",
                lambda c=name: self.start_game(c),
                CARD2, 16
            ).pack(pady=10)

        self.button(
            self.root, "← BACK TO HOME",
            self.home_screen, "#39344D", 20
        ).pack(pady=20)

    # ============== START GAME ==============

    def start_game(self, category):
        self.secret_word = random.choice(CATEGORIES[category].copy())
        self.guessed = []
        self.attempts = 6
        self.game_over = False

        self.game_screen(category)
        self.update_game()

    # ============== GAME SCREEN ==============

    def game_screen(self, category):
        self.clear()
        self.header("WORD CHALLENGE  /  " + category)

        main = tk.Frame(self.root, bg=CARD, padx=20, pady=15)
        main.pack(padx=25, pady=5, fill="both", expand=True)

        # Status information

        top = tk.Frame(main, bg=CARD)
        top.pack(fill="x")

        self.life_label = self.label(
            top, "♥  6 LIVES", 12, GREEN, True
        )
        self.life_label.pack(side="left")

        self.score_label = self.label(
            top, f"WINS {self.wins}  |  LOSSES {self.losses}",
            11, CYAN, True
        )
        self.score_label.pack(side="right")

        # Hangman canvas

        self.canvas = tk.Canvas(
            main,
            width=300,
            height=205,
            bg=CARD2,
            highlightthickness=0
        )
        self.canvas.pack(pady=13)

        # Hidden word

        self.word_label = self.label(
            main, "", 27, WHITE, True
        )
        self.word_label.pack(pady=10)

        self.message = self.label(
            main, "Choose a letter to begin!", 11, CYAN
        )
        self.message.pack(pady=5)

        # Keyboard

        keyboard = tk.Frame(main, bg=CARD)
        keyboard.pack(pady=12)

        self.letter_buttons = {}

        for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):

            btn = tk.Button(
                keyboard,
                text=letter,
                width=3,
                height=1,
                font=("Segoe UI", 10, "bold"),
                bg=CARD2,
                fg=WHITE,
                activebackground=PURPLE,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda l=letter.lower(): self.guess(l)
            )

            btn.grid(
                row=i // 9,
                column=i % 9,
                padx=3,
                pady=4
            )

            self.letter_buttons[letter.lower()] = btn

        # Bottom controls

        bottom = tk.Frame(main, bg=CARD)
        bottom.pack(pady=10)

        self.button(
            bottom, "↻  NEW GAME",
            self.category_screen, PURPLE, 15
        ).pack(side="left", padx=8)

        self.button(
            bottom, "⌂  HOME",
            self.home_screen, "#39344D", 15
        ).pack(side="left", padx=8)

    # ============== DRAWING ==============

    def draw_hangman(self):

        c = self.canvas
        c.delete("all")

        c.create_line(
            40, 180, 150, 180,
            fill=CYAN, width=5
        )
        c.create_line(
            65, 180, 65, 20,
            fill=CYAN, width=5
        )
        c.create_line(
            65, 20, 190, 20,
            fill=CYAN, width=5
        )
        c.create_line(
            190, 20, 190, 42,
            fill=CYAN, width=5
        )

        wrong = 6 - self.attempts

        if wrong >= 1:
            c.create_oval(
                170, 42, 210, 82,
                outline=PINK, width=4
            )

        if wrong >= 2:
            c.create_line(
                190, 82, 190, 130,
                fill=PINK, width=4
            )

        if wrong >= 3:
            c.create_line(
                190, 95, 155, 115,
                fill=PINK, width=4
            )

        if wrong >= 4:
            c.create_line(
                190, 95, 225, 115,
                fill=PINK, width=4
            )

        if wrong >= 5:
            c.create_line(
                190, 130, 160, 165,
                fill=PINK, width=4
            )

        if wrong >= 6:
            c.create_line(
                190, 130, 220, 165,
                fill=PINK, width=4
            )

    # ============== UPDATE ==============

    def update_game(self):

        display = "   ".join(
            letter.upper() if letter in self.guessed else "_"
            for letter in self.secret_word
        )

        self.word_label.config(text=display)

        self.life_label.config(
            text=f"♥  {self.attempts} LIVES LEFT",
            fg=GREEN if self.attempts > 2 else RED
        )

        self.score_label.config(
            text=f"WINS {self.wins}  |  LOSSES {self.losses}"
        )

        self.draw_hangman()

        if all(letter in self.guessed for letter in self.secret_word):
            self.game_over = True
            self.wins += 1
            self.message.config(
                text="✦  AMAZING! YOU WON!  ✦",
                fg=GREEN
            )
            self.finish_game()
            return

        if self.attempts == 0:
            self.game_over = True
            self.losses += 1
            self.message.config(
                text=f"GAME OVER! WORD: {self.secret_word.upper()}",
                fg=RED
            )
            self.finish_game()

    # ============== GUESS ==============

    def guess(self, letter):

        if self.game_over or letter in self.guessed:
            return

        self.guessed.append(letter)

        self.letter_buttons[letter].config(
            state="disabled",
            bg="#3C3855",
            fg=GREY
        )

        if letter in self.secret_word:
            self.message.config(
                text="✓  CORRECT GUESS!",
                fg=GREEN
            )
        else:
            self.attempts -= 1
            self.message.config(
                text="✗  WRONG GUESS! TRY AGAIN.",
                fg=RED
            )

        self.update_game()

    # ============== RESULT ==============

    def finish_game(self):

        for btn in self.letter_buttons.values():
            btn.config(state="disabled")

        self.update_game_stats()

    def update_game_stats(self):
        self.score_label.config(
            text=f"WINS {self.wins}  |  LOSSES {self.losses}"
        )


# ============== RUN GAME ==============

if __name__ == "__main__":

    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
