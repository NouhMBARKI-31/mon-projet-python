import tkinter as tk
from tkinter import messagebox, simpledialog

# Couleurs et polices (on garde les memes noms que ton code final)
BG_ROOT = "#f3f4f6"
BG_LEFT = "#ffffff"
BG_RIGHT = "#e5e7eb"
COLOR_BORDER = "#d1d5db"
COLOR_PRIMARY = "#2563eb"
COLOR_DANGER = "#ef4444"
COLOR_MUTED = "#6b7280"
COLOR_TEXT = "#111827"

FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_SECTION = ("Segoe UI", 12, "bold")
FONT_TEXT = ("Segoe UI", 10)
FONT_MONO = ("Consolas", 10)

FRAME_SIZE = (780, 520)


class RecognitionSystemApp:
    # Point d'entree de notre application
    def __init__(self):
        self.setup_gui()

    # Construction de la fenetre principale
    def setup_gui(self):
        self.root = tk.Tk()
        self.root.title("Controle d'acces - Restaurant scolaire")
        self.root.geometry("1100x650")
        self.root.configure(bg=BG_ROOT)

        # Petit texte temporaire pour voir que ca fonctionne
        label = tk.Label(
            self.root,
            text="Bloc 1.1 OK. Prochaine etape: ajouter les panneaux.",
            font=FONT_TEXT,
            bg=BG_ROOT,
            fg=COLOR_TEXT
        )
        label.pack(pady=20)

    # Fermeture propre
    def quit_app(self):
        self.root.quit()
        self.root.destroy()

    # Lance l'application
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.root.mainloop()


if __name__ == "__main__":
    app = RecognitionSystemApp()
    app.run()
