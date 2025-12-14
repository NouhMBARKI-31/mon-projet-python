import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Controle d'acces - Restaurant scolaire")
    root.geometry("900x600")

    label = tk.Label(root, text="Base IHM OK. Prochaine etape: afficher la camera.")
    label.pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    main()
