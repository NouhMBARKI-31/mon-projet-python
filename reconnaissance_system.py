# Tkinter = bibliothèque standard Python pour faire une interface graphique (fenêtre, boutons, etc.)
import tkinter as tk

# messagebox = petites boîtes de dialogue (alerte, info, erreur)
# simpledialog = boîte de dialogue pour demander une saisie (ex: entrer un nom)
# (On les import maintenant, on les utilisera dans les prochains blocs)
from tkinter import messagebox, simpledialog


# Couleurs (pour l'interface)
BG_ROOT = "#f3f4f6"     # fond général
BG_LEFT = "#ffffff"     # panneau gauche (camera)
BG_RIGHT = "#e5e7eb"    # panneau droit (boutons, liste, infos)

COLOR_BORDER = "#d1d5db"
COLOR_PRIMARY = "#2563eb"
COLOR_DANGER = "#ef4444"
COLOR_MUTED = "#6b7280"
COLOR_TEXT = "#111827"

# Polices
FONT_TITLE = ("Segoe UI", 16, "bold")
FONT_SECTION = ("Segoe UI", 12, "bold")
FONT_TEXT = ("Segoe UI", 10)
FONT_MONO = ("Consolas", 10)

# Taille cible de l'affichage vidéo (on l'utilisera plus tard)
FRAME_SIZE = (780, 520)


class RecognitionSystemApp:
    # Constructeur: appelé quand on crée l'objet (app = RecognitionSystemApp())
    def __init__(self):
        self.setup_gui()

    # Ici on prépare la fenêtre principale
    def setup_gui(self):
        self.root = tk.Tk()  # création de la fenêtre
        self.root.title("Controle d'acces - Restaurant scolaire")
        self.root.geometry("1100x650")  # largeur x hauteur
        self.root.configure(bg=BG_ROOT)  # couleur de fond

    # Fonction propre pour fermer l'application
    def quit_app(self):
        self.root.quit()
        self.root.destroy()

    # Lance la boucle de l'interface (obligatoire en Tkinter)
    def run(self):
        # Si l'utilisateur clique sur la croix, on ferme proprement
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.root.mainloop()


# Point d'entrée du programme
if __name__ == "__main__":
    app = RecognitionSystemApp()
    app.run()
