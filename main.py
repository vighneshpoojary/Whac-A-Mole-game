
import tkinter as tk
import random

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("Whac-A-Mole")
root.geometry("1200x750")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=1200,
    height=750,
    bg="#79B94A",
    highlightthickness=0
)
canvas.pack()

WIDTH = 1200
HEIGHT = 750

holes = [
    (250, 280),
    (600, 280),
    (950, 280),
    (250, 530),
    (600, 530),
    (950, 530)
]

# ---------------- GAME VARIABLES ----------------

score = 0
lives = 3
time_left = 55
misses = 0

mole_position = None
bomb_position = None

game_running = False
game_over = False
game_started = False

# ---------------- BACKGROUND ----------------

def draw_background():
    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT,
        fill="#79B94A",
        outline=""
    )

    canvas.create_rectangle(
        0, 0, WIDTH, 110,
        fill="#6E4328",
        outline=""
    )

    canvas.create_text(
        600, 48,
        text="WHAC-A-MOLE",
        font=("Arial", 34, "bold"),
        fill="white"
    )

    canvas.create_text(
        180, 145,
        text=f"SCORE: {score}",
        font=("Arial", 23, "bold"),
        fill="white"
    )

    canvas.create_text(
        600, 145,
        text=f"TIME: {time_left}",
        font=("Arial", 23, "bold"),
        fill="white"
    )

    canvas.create_text(
        1000, 145,
        text=f"LIVES: {'❤️ ' * lives}",
        font=("Arial", 23, "bold"),
        fill="white"
    )

    canvas.create_text(
        600, 185,
        text=f"MISSES: {misses}/3",
        font=("Arial", 19, "bold"),
        fill="white"
    )

# ---------------- HOLES ----------------

def draw_holes():
    for x, y in holes:
        canvas.create_oval(
            x - 130, y - 65,
            x + 130, y + 65,
            fill="#9B5A2A",
            outline="#603719",
            width=8
        )

        canvas.create_oval(
            x - 105, y - 48,
            x + 105, y + 48,
            fill="#382016",
            outline="#25130D",
            width=5
        )

# ---------------- MOLE ----------------

def draw_mole(x, y):
    canvas.create_oval(
        x - 75, y - 90,
        x + 75, y + 65,
        fill="#929292",
        outline="#444444",
        width=5
    )

    canvas.create_oval(
        x - 68, y - 105,
        x - 25, y - 62,
        fill="#777777",
        outline="#444444",
        width=3
    )

    canvas.create_oval(
        x + 25, y - 105,
        x + 68, y - 62,
        fill="#777777",
        outline="#444444",
        width=3
    )

    canvas.create_oval(
        x - 40, y - 40,
        x - 20, y - 20,
        fill="white"
    )

    canvas.create_oval(
        x + 20, y - 40,
        x + 40, y - 20,
        fill="white"
    )

    canvas.create_oval(
        x - 33, y - 34,
        x - 25, y - 26,
        fill="black"
    )

    canvas.create_oval(
        x + 25, y - 34,
        x + 33, y - 26,
        fill="black"
    )

    canvas.create_oval(
        x - 15, y - 10,
        x + 15, y + 10,
        fill="#F28B9C",
        outline="#773B48",
        width=2
    )

    canvas.create_arc(
        x - 20, y - 2,
        x + 20, y + 30,
        start=200,
        extent=140,
        style=tk.ARC,
        outline="black",
        width=3
    )

    canvas.create_oval(
        x - 65, y + 35,
        x - 15, y + 75,
        fill="#AAAAAA",
        outline="#444444",
        width=3
    )

    canvas.create_oval(
        x + 15, y + 35,
        x + 65, y + 75,
        fill="#AAAAAA",
        outline="#444444",
        width=3
    )

# ---------------- BOMB ----------------

def draw_bomb(x, y):
    canvas.create_line(
        x, y - 65,
        x + 25, y - 95,
        fill="#D6A04B",
        width=8
    )

    canvas.create_text(
        x + 30, y - 105,
        text="✦",
        font=("Arial", 30, "bold"),
        fill="#FFCC00"
    )

    canvas.create_oval(
        x - 65, y - 65,
        x + 65, y + 65,
        fill="#202020",
        outline="#000000",
        width=5
    )

    canvas.create_oval(
        x - 35, y - 40,
        x - 10, y - 15,
        fill="#777777",
        outline=""
    )

    canvas.create_text(
        x, y + 5,
        text="!",
        font=("Arial", 55, "bold"),
        fill="#FF3333"
    )

# ---------------- DRAW GAME ----------------

def draw_game():
    canvas.delete("all")

    draw_background()
    draw_holes()

    if mole_position is not None:
        draw_mole(*mole_position)

    if bomb_position is not None:
        draw_bomb(*bomb_position)

    canvas.create_text(
        600, 700,
        text="HIT THE MOLE! AVOID THE BOMB!",
        font=("Arial", 20, "bold"),
        fill="white"
    )

# ---------------- WELCOME SCREEN ----------------

def welcome_screen():
    canvas.delete("all")

    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT,
        fill="#79B94A",
        outline=""
    )

    canvas.create_rectangle(
        0, 0, WIDTH, 110,
        fill="#6E4328",
        outline=""
    )

    canvas.create_text(
        600, 55,
        text="WHAC-A-MOLE",
        font=("Arial", 42, "bold"),
        fill="white"
    )

    canvas.create_text(
        600, 220,
        text="READY TO PLAY?",
        font=("Arial", 38, "bold"),
        fill="white"
    )

    canvas.create_text(
        600, 300,
        text="Hit the mole and avoid the bomb!",
        font=("Arial", 24),
        fill="white"
    )

    canvas.create_text(
        600, 350,
        text="You have 3 lives and 55 seconds.",
        font=("Arial", 22),
        fill="white"
    )

    canvas.create_text(
        600, 390,
        text="Miss 3 moles and the game ends!",
        font=("Arial", 22, "bold"),
        fill="#FFF176"
    )

    canvas.create_rectangle(
        400, 460, 800, 560,
        fill="#239B45",
        outline="white",
        width=5,
        tags="start_button"
    )

    canvas.create_text(
        600, 510,
        text="PRESS TO START",
        font=("Arial", 30, "bold"),
        fill="white",
        tags="start_button"
    )

# ---------------- GAME OVER ----------------

def end_game(message):
    global game_running, game_over

    game_running = False
    game_over = True

    canvas.delete("all")

    canvas.create_rectangle(
        0, 0, WIDTH, HEIGHT,
        fill="#6E4328",
        outline=""
    )

    canvas.create_text(
        600, 220,
        text=message,
        font=("Arial", 40, "bold"),
        fill="white"
    )

    canvas.create_text(
        600, 310,
        text=f"FINAL SCORE: {score}",
        font=("Arial", 32, "bold"),
        fill="#FFD700"
    )

    canvas.create_text(
        600, 365,
        text=f"MOLES MISSED: {misses}/3",
        font=("Arial", 23, "bold"),
        fill="white"
    )

    canvas.create_rectangle(
        450, 430, 750, 510,
        fill="#239B45",
        outline="white",
        width=4
    )

    canvas.create_text(
        600, 470,
        text="PLAY AGAIN",
        font=("Arial", 28, "bold"),
        fill="white"
    )

# ---------------- SPAWN OBJECTS ----------------

def show_objects():
    global mole_position, bomb_position, misses

    if not game_running:
        return

    # If the previous mole was not hit, count a miss
    if mole_position is not None:
        misses += 1

        if misses >= 3:
            end_game("YOU MISSED 3 MOLES!")
            return

    selected = random.sample(holes, 2)

    mole_position = selected[0]
    bomb_position = selected[1]

    draw_game()

    root.after(1200, show_objects)

# ---------------- TIMER ----------------

def update_timer():
    global time_left

    if not game_running:
        return

    time_left -= 1
    draw_game()

    if time_left <= 0:
        end_game("TIME UP!")
    else:
        root.after(1000, update_timer)

# ---------------- START GAME ----------------

def start_game():
    global score, lives, time_left, misses
    global mole_position, bomb_position
    global game_running, game_over, game_started

    score = 0
    lives = 3
    time_left = 55
    misses = 0

    mole_position = None
    bomb_position = None

    game_over = False
    game_running = True
    game_started = True

    show_objects()
    update_timer()

# ---------------- MOUSE CLICK ----------------

def handle_click(event):
    global score, lives
    global mole_position, bomb_position

    x = event.x
    y = event.y

    # Welcome screen start button
    if not game_started:
        if 400 <= x <= 800 and 460 <= y <= 560:
            start_game()
        return

    # Game over restart button
    if game_over:
        if 450 <= x <= 750 and 430 <= y <= 510:
            start_game()
        return

    if not game_running:
        return

    # Mole click
    if mole_position is not None:
        mx, my = mole_position

        if (x - mx) ** 2 + (y - my) ** 2 <= 100 ** 2:
            score += 1
            mole_position = None
            bomb_position = None
            draw_game()
            return

    # Bomb click
    if bomb_position is not None:
        bx, by = bomb_position

        if (x - bx) ** 2 + (y - by) ** 2 <= 85 ** 2:
            lives -= 1
            mole_position = None
            bomb_position = None

            if lives <= 0:
                end_game("GAME OVER!")
            else:
                draw_game()
            return

    # Empty hole click
    for hx, hy in holes:
        inside_hole = (
            ((x - hx) / 130) ** 2 +
            ((y - hy) / 65) ** 2
        ) <= 1

        if inside_hole:
            lives -= 1

            if lives <= 0:
                end_game("GAME OVER!")
            else:
                draw_game()
            return

# ---------------- MOUSE BINDING ----------------

canvas.bind("<Button-1>", handle_click)

# ---------------- SHOW WELCOME SCREEN ----------------

welcome_screen()

root.mainloop()
