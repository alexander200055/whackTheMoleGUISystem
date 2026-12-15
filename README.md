# 🔨 Whac-A-Mole (Schiaccia la Talpa)

A simple desktop game built with Python and **Tkinter**. This repository currently contains the core window management and navigation structure between the main menu and the game screen.

---

## 📂 Project Structure

```text
├── main.py # Entry point, window setup, and main menu logic
└── menu.py # Active gameplay screen and back-to-menu navigation
```

---

## 🔍 Code Breakdown

### 1. `main.py` (Window & Main Menu)
This file initializes the application window, manages screen transitions, and renders the main menu.

* **Imports & Setup:**
  * `import tkinter as tk`: Imports Python's standard GUI library.
  * `from menu import avvia_schermata_gioco`: Imports the gameplay screen function from `menu.py`.
* **`MenuGioco` Class:**
  * `__init__(self, root)`: Configures the main window (`600x450` px), sets the window title, creates a dark-themed container (`#1e1e2e`), and loads the initial menu.
  * `pulisci(self)`: Loops through all active widgets inside the container (`winfo_children()`) and destroys them to clear the screen before switching views.
  * `mostra_menu(self)`: Clears the screen and renders the styled **GIOCA** (Play) button.
  * `vai_al_gioco(self)`: Clears the menu and calls `avvia_schermata_gioco()`, passing both the main container and the `mostra_menu` callback so the player can return later.
* **Execution Loop:**
  * `if __name__ == "__main__":`: Instantiates the Tkinter root window, initializes `MenuGioco`, and starts `root.mainloop()` to keep the app running and listening for events.

---

### 2. `menu.py` (Game Screen)
This module handles the active game view.

* **`avvia_schermata_gioco(contenitore, torna_al_menu)`:**
  * Takes the active `contenitore` frame and the `torna_al_menu` callback function as arguments.
  * Displays a status label (`"Partita in corso!"`) styled in light green (`#a6e3a1`).
  * Renders a **TORNA AL MENU** (Back to Menu) button wired to `torna_al_menu`, allowing seamless navigation back to `main.py`'s menu view.

---

## 🚀 How to Run

1. Make sure you have **Python 3** installed (Tkinter comes pre-installed with standard Python distributions).
2. Clone this repository and navigate to the project folder:
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```
3. Run the main script:
   ```bash
   python main.py
   ```
