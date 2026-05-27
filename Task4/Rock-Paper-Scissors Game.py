import tkinter as tk
import random

# --- Game Logic & Data ---
user_score = 0
comp_score = 0
choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    """Handles game logic and calculates the winner."""
    global user_score, comp_score
    
    comp_choice = random.choice(choices)
    
    # Determine the winner and set dynamic colors
    if user_choice == comp_choice:
        result = "It's a Tie! 🤝"
        result_color = "#FFD700"  # Vibrant Gold
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result = "You Win! 🎉"
        result_color = "#39FF14"  # Neon Green
        user_score += 1
    else:
        result = "You Lose! 😢"
        result_color = "#FF3131"  # Neon Red
        comp_score += 1
        
    update_ui(user_choice, comp_choice, result, result_color)

def update_ui(user, comp, result, color):
    """Updates the labels with the results and bright colors."""
    result_label.config(
        text=f"You chose {user}.\nComputer chose {comp}.\n\n{result}",
        fg=color,
        bg="#1E1E2E" # Matches the dark background
    )
    score_label.config(text=f"User: {user_score}   |   Computer: {comp_score}")

def reset_game():
    """Resets scores to zero and resets the display text."""
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    result_label.config(text="Make your move to start!", fg="#F5E0DC", bg="#1E1E2E")
    score_label.config(text=f"User: {user_score}   |   Computer: {comp_score}")

# --- User Interface Setup ---
root = tk.Tk()
root.title("Rock Paper Scissors - Colorful Edition")
root.geometry("450x450")
# Deep dark violet/navy background for maximum contrast
root.config(bg="#1E1E2E") 
root.resizable(False, False)

# Title Label (Light Blue)
title_label = tk.Label(root, text="Rock Paper Scissors", font=("Helvetica", 22, "bold"), fg="#89B4FA", bg="#1E1E2E", pady=15)
title_label.pack()

# Score Tracking Label (Warm Yellow)
score_label = tk.Label(root, text="User: 0   |   Computer: 0", font=("Helvetica", 16, "bold"), fg="#F9E2AF", bg="#1E1E2E")
score_label.pack(pady=10)

# Result/Feedback Display (Off-white by default)
result_label = tk.Label(root, text="Make your move to start!", font=("Helvetica", 14, "bold"), fg="#F5E0DC", bg="#1E1E2E", height=4)
result_label.pack(pady=15)

# Buttons Frame
button_frame = tk.Frame(root, bg="#1E1E2E")
button_frame.pack(pady=15)

# User Choices with vibrant custom colors
rock_btn = tk.Button(button_frame, text="✊ Rock", font=("Helvetica", 12, "bold"), width=9, cursor="hand2", 
                     bg="#F38BA8", fg="#11111B", activebackground="#F5C2E7", command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=8)

paper_btn = tk.Button(button_frame, text="✋ Paper", font=("Helvetica", 12, "bold"), width=9, cursor="hand2", 
                      bg="#89DCEB", fg="#11111B", activebackground="#B4BEFE", command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=8)

scissors_btn = tk.Button(button_frame, text="✌️ Scissors", font=("Helvetica", 12, "bold"), width=9, cursor="hand2", 
                         bg="#A6E3A1", fg="#11111B", activebackground="#94E2D5", command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=8)

# Play Again / Reset Button (Bright Purple)
reset_btn = tk.Button(root, text="Reset Game", font=("Helvetica", 12, "bold"), 
                      bg="#CBA6F7", fg="#11111B", activebackground="#F5C2E7", cursor="hand2", command=reset_game)
reset_btn.pack(pady=20)

# Run the application
root.mainloop()