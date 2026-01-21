import tkinter as tk
import random

def play(choice):
    comp = random.choice(["Rock","Paper","Scissors"])
    if choice == comp:
        result["text"] = "Tie!"
    elif (choice=="Rock" and comp=="Scissors") or (choice=="Paper" and comp=="Rock") or (choice=="Scissors" and comp=="Paper"):
        result["text"] = "You Win!"
    else:
        result["text"] = "Computer Wins!"

win = tk.Tk()
win.title("Rock Paper Scissors")
win.geometry("400x300")   # makes the screen bigger

tk.Button(win, text="Rock", command=lambda: play("Rock")).pack(pady=10)
tk.Button(win, text="Paper", command=lambda: play("Paper")).pack(pady=10)
tk.Button(win, text="Scissors", command=lambda: play("Scissors")).pack(pady=10)

result = tk.Label(win, text="", font=("Arial", 16))
result.pack(pady=20)

win.mainloop()