import tkinter as tk

def avvia_schermata_gioco(contenitore, torna_al_menu):
    tk.Label(
        contenitore, text="Partita in corso!",
        font=("Courier", 20), fg="#a6e3a1", bg="#1e1e2e"
    ).pack(pady=100)

    tk.Button(
        contenitore, text="TORNA AL MENU", command=torna_al_menu,
        bg="#313244", fg="#cdd6f4", bd=0, pady=10, padx=20
    ).pack()
