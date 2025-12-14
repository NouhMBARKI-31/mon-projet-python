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
        self.known_names = []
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

        # Texte d'information sous la video
        self.info_label = tk.Label(
            left,
            text="Interface prete. Prochaine etape: camera OpenCV.",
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
        title_panel.pack(pady=(10, 4))

        tk.Label(
            right,
            text="1) Ajouter un visage\n2) Regarder la camera\n3) Le nom s'affiche si reconnu",
            font=FONT_TEXT,
            bg=BG_RIGHT,
            fg=COLOR_MUTED,
            justify=tk.LEFT,
        ).pack(pady=(0, 8), padx=16, anchor="w")

        tk.Frame(right, bg=COLOR_BORDER, height=1).pack(fill=tk.X, padx=16, pady=8)

        self.last_label = tk.Label(
            right,
            text="Derniere personne reconnue : -",
            font=FONT_SECTION,
            bg=BG_RIGHT,
            fg=COLOR_TEXT,
            justify=tk.LEFT,
            wraplength=260,
        )
        self.last_label.pack(pady=(4, 8), padx=16, anchor="w")

        tk.Frame(right, bg=COLOR_BORDER, height=1).pack(fill=tk.X, padx=16, pady=8)

        btn_frame = tk.Frame(right, bg=BG_RIGHT)
        btn_frame.pack(fill=tk.X, padx=20, pady=(4, 8))

        tk.Button(
            btn_frame,
            text="Ajouter un visage",
            font=FONT_TEXT,
            bg=COLOR_PRIMARY,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.add_user,
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            btn_frame,
            text="Supprimer le visage selectionne",
            font=FONT_TEXT,
            bg=COLOR_DANGER,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.delete_user,
        ).pack(fill=tk.X, pady=4)

        tk.Label(
            right,
            text="Personnes enregistrees :",
            font=FONT_SECTION,
            bg=BG_RIGHT,
            fg=COLOR_TEXT,
        ).pack(pady=(10, 4), padx=16, anchor="w")

        list_frame = tk.Frame(right, bg="white", bd=1, relief=tk.SOLID)
        list_frame.pack(fill=tk.BOTH, padx=16, pady=(0, 10), expand=True)

        self.names_list = tk.Listbox(
            list_frame,
            font=FONT_MONO,
            bg="white",
            fg=COLOR_TEXT,
            highlightthickness=0,
            selectbackground=COLOR_PRIMARY,
        )
        self.names_list.pack(fill=tk.BOTH, expand=True, padx=4, pady=4)

        self.refresh_names_list()

        tk.Button(
            right,
            text="Quitter",
            font=FONT_TEXT,
            bg=COLOR_MUTED,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.quit_app,
        ).pack(fill=tk.X, padx=20, pady=(4, 10))

    # Ajouter une personne (mode demo: on ajoute juste le nom)
    def add_user(self):
        name = simpledialog.askstring("Nouvelle personne", "Nom de la personne :")
        if not name:
            return
        self.known_names.append(name)
        self.refresh_names_list()
        self.set_info(f"{name} ajoute (mode demo).", COLOR_PRIMARY)

    # Supprimer la personne selectionnee
    def delete_user(self):
        if not self.known_names:
            messagebox.showwarning("Aucun visage", "Aucune personne enregistree.")
            return

        selection = self.names_list.curselection()
        if not selection:
            messagebox.showwarning("Selection vide", "Selectionne une personne dans la liste.")
            return

        index = selection[0]
        name = self.known_names[index]
        self.known_names.pop(index)
        self.refresh_names_list()
        self.set_info(f"{name} supprime (mode demo).", COLOR_DANGER)

    # Met a jour l'affichage de la liste
    def refresh_names_list(self):
        self.names_list.delete(0, tk.END)
        for name in self.known_names:
            self.names_list.insert(tk.END, name)

    # Met a jour le texte d'information
    def set_info(self, text, color):
        self.info_label.config(text=text, fg=color)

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
