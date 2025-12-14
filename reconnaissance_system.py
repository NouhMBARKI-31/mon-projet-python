import tkinter as tk
from tkinter import messagebox, simpledialog

# Couleurs et polices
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

        # Conteneur principal
        main = tk.Frame(self.root, bg=BG_ROOT)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Panneau gauche (zone camera)
        left = tk.Frame(
            main,
            bg=BG_LEFT,
            bd=1,
            relief=tk.SOLID,
            highlightbackground=COLOR_BORDER,
            highlightcolor=COLOR_BORDER,
            highlightthickness=1,
        )
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 6))

        title_cam = tk.Label(left, text="Camera", font=FONT_TITLE, bg=BG_LEFT, fg=COLOR_PRIMARY)
        title_cam.pack(pady=(8, 4))

        # Zone video (pour l'instant vide)
        self.video_label = tk.Label(left, bg="black")
        self.video_label.pack(padx=12, pady=12, fill=tk.BOTH, expand=True)

        # Petit texte temporaire pour voir que ca fonctionne
        self.info_label = tk.Label(
            left,
            text="Bloc 1.2 OK. Prochaine etape: ajouter boutons + liste.",
            font=FONT_TEXT,
            bg=BG_LEFT,
            fg=COLOR_MUTED
        )
        self.info_label.pack(pady=(4, 8))

        # Panneau droit (controle)
        right = tk.Frame(
            main,
            bg=BG_RIGHT,
            bd=1,
            relief=tk.SOLID,
            highlightbackground=COLOR_BORDER,
            highlightcolor=COLOR_BORDER,
            highlightthickness=1,
            width=320,
        )
        right.pack(side=tk.RIGHT, fill=tk.Y, padx=(6, 0))
        right.pack_propagate(False)

        title_panel = tk.Label(
            right,
            text="Panneau de controle",
            font=FONT_TITLE,
            bg=BG_RIGHT,
            fg=COLOR_TEXT,
        )
        title_panel.pack(pady=(10, 6))

        tk.Button(
            right,
            text="Quitter",
            font=FONT_TEXT,
            bg=COLOR_MUTED,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.quit_app,
        ).pack(fill=tk.X, padx=20, pady=(20, 10))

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
