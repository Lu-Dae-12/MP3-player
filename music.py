import tkinter as tk
import pygame
window = tk.Tk()
window.title("Sign Up")
window.configure(bg="#e8eef7")
window.geometry("320x260")
pygame.mixer.init(frequency=16000)
playing=False
paused = False
# --- pack() is used for the window's own widgets ---
title = tk.Label(
    window, text="Music",
    font=("Times New Roman", 18, "italic"), fg="#cc75dd", bg="#ffffff",
)
title.pack(pady=(15, 5))

card = tk.Frame(window, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")

def egg(): 
    global playing
    global paused
    if playing == False:
        pygame.mixer.music.load("all.mp3")
        pygame.mixer.music.play()
        playing = True
    elif paused == False:
        pygame.mixer.music.pause()
        paused = True
    else:
        pygame.mixer.music.unpause()
        paused = False



submit = tk.Button(
    window, text="play",
    font=("Comfortaa", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,)

command=egg(playing)

pause = tk.Button(
    window, text="pause",
    font=("Comfortaa", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white", command=""
    cursor="hand2", padx=20, pady=4,)


submit.pack(pady=10)
pause.pack(pady=10)

window.mainloop()
