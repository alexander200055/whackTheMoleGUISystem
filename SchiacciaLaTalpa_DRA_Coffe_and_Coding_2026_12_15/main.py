import tkinter as tk
from menu import avvia_schermata_gioco

class MenuGioco:
	def __init__(self, root):
		self.root = root
		self.root.title("Schiacia la Talpa")
		self.root.geometry("600x450")
		self.contenitore = tk.Frame(self.root, bg="#1e1e2e")
		self.contenitore.pack(fill="both", expand=True)
		self.mostra_menu()

	def pulisci(self):
		for w in self.contenitore.winfo_children():
			w.destroy()

	def mostra_menu(self):
		self.pulisci()
		tk.Button(
			self.contenitore, text="GIOCA", command=self.vai_al_gioco,
			font=("Courier", 16), bg="#313244", fg="#cdd6f4", bd=0, pady=10, padx=30
		).pack(pady=150)

	def vai_al_gioco(self):
		self.pulisci()

		avvia_schermata_gioco(self.contenitore, self.mostra_menu)

if __name__ == "__main__":
	root = tk.Tk()
	MenuGioco(root)
	root.mainloop()
