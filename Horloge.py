import time
import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Yohan")
fenetre.configure(bg="#111111")

label_heure = tk.Label(
    fenetre,
    font=("Helvetica", 48, "bold"),
    fg="#a5a5a5",
    bg="#111111",
    padx=30,
    pady=20,
)
label_heure.pack()


def mettre_a_jour():
    label_heure.config(text=time.strftime("%H:%M:%S"))
    fenetre.after(1000, mettre_a_jour)


mettre_a_jour()
fenetre.mainloop()
