import tkinter as tk
from tkinter import messagebox, simpledialog

import os
import shutil
import pickle
import numpy as np
import cv2
from PIL import Image, ImageTk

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

FACE_SAMPLES_DIR = "face_samples"
SAMPLE_TARGET = 30
RECO_MODEL_FILE = "face_recognizer.yml"
NAMES_FILE = "names.pkl"

CONFIDENCE_THRESHOLD = 70


class RecognitionSystemApp:
    # Point d'entrée de notre application
    def __init__(self):
        self.known_names = []
        self.trained = False

        self.video = None
        self.camera_running = False

        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

        self.face_recognizer = None
        try:
            self.face_recognizer = cv2.face.LBPHFaceRecognizer_create()
        except AttributeError:
            self.face_recognizer = None

        self.current_mode = "detection"
        self.capture_samples = []
        self.capture_name = ""

        self._last_info_text = ""
        self.last_recognized_name = None

        self.load_data()

        self.setup_gui()
        self.refresh_names_list()

        if self.face_recognizer is None:
            messagebox.showwarning(
                "Librairie manquante",
                "cv2.face n'est pas disponible.\nInstalle opencv-contrib-python pour activer l'entraînement/reconnaissance."
            )

        self.start_camera()

    # Construction de la fenêtre principale
    def setup_gui(self):
        self.root = tk.Tk()
        self.root.title("Contrôle d'accès - Restaurant scolaire")
        self.root.geometry("1100x650")
        self.root.configure(bg=BG_ROOT)

        # Conteneur principal
        main = tk.Frame(self.root, bg=BG_ROOT)
        main.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Panneau gauche (zone caméra)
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

        title_cam = tk.Label(left, text="Caméra", font=FONT_TITLE, bg=BG_LEFT, fg=COLOR_PRIMARY)
        title_cam.pack(pady=(8, 4))

        self.video_label = tk.Label(left, bg="black")
        self.video_label.pack(padx=12, pady=12, fill=tk.BOTH, expand=True)

        self.info_label = tk.Label(
            left,
            text="Caméra en cours de démarrage...",
            font=FONT_TEXT,
            bg=BG_LEFT,
            fg=COLOR_MUTED
        )
        self.info_label.pack(pady=(4, 8))

        # Panneau droit (contrôle)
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
            text="Panneau de contrôle",
            font=FONT_TITLE,
            bg=BG_RIGHT,
            fg=COLOR_TEXT,
        )
        title_panel.pack(pady=(10, 4))

        tk.Label(
            right,
            text="1) Ajouter un visage\n2) Regarder la caméra\n3) Reconnaissance en direct",
            font=FONT_TEXT,
            bg=BG_RIGHT,
            fg=COLOR_MUTED,
            justify=tk.LEFT,
        ).pack(pady=(0, 8), padx=16, anchor="w")

        tk.Frame(right, bg=COLOR_BORDER, height=1).pack(fill=tk.X, padx=16, pady=8)

        self.last_label = tk.Label(
            right,
            text="Dernière personne reconnue : -",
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
            text="Supprimer le visage sélectionné",
            font=FONT_TEXT,
            bg=COLOR_DANGER,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.delete_user,
        ).pack(fill=tk.X, pady=4)

        tk.Label(
            right,
            text="Personnes enregistrées :",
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

    # Caméra
    def start_camera(self):
        if self.face_cascade.empty():
            self.set_info("Erreur : modèle Haar Cascade introuvable.", COLOR_DANGER)

        self.video = cv2.VideoCapture(0)
        if not self.video.isOpened():
            self.set_info("Erreur : caméra introuvable (index 0).", COLOR_DANGER)
            return

        self.camera_running = True
        self.set_info("Caméra démarrée.", COLOR_PRIMARY)
        self.update_camera()

    def update_camera(self):
        if not self.camera_running or self.video is None:
            return

        ret, frame = self.video.read()
        if not ret:
            self.set_info("Erreur : impossible de lire la caméra.", COLOR_DANGER)
            self.root.after(200, self.update_camera)
            return

        frame = self.process_frame(frame)
        self.show_frame(frame)
        self.root.after(20, self.update_camera)

    def process_frame(self, frame):
        if self.current_mode == "capture":
            return self.process_capture(frame)
        return self.process_detection(frame)

    def process_detection(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            self.set_info("Aucun visage détecté.", COLOR_MUTED)
            return frame

        if not self.trained or not self.known_names or self.face_recognizer is None:
            self.set_info(f"{len(faces)} visage(s) détecté(s). Modèle non entraîné.", COLOR_MUTED)
        else:
            self.set_info(f"{len(faces)} visage(s) détecté(s).", COLOR_PRIMARY)

        recognized_any = False
        best_name = None
        best_conf = 999

        for (x, y, w, h) in faces:
            face_roi = gray[y:y + h, x:x + w]
            if face_roi.size == 0:
                continue

            face_roi = cv2.resize(face_roi, (200, 200))

            text = "Inconnu"
            color = (239, 68, 68)
            conf_value = None

            if self.trained and self.face_recognizer is not None and self.known_names:
                try:
                    label, confidence = self.face_recognizer.predict(face_roi)
                    conf_value = int(confidence)

                    if confidence < CONFIDENCE_THRESHOLD and 0 <= label < len(self.known_names):
                        name = self.known_names[label]
                        text = name
                        color = (34, 197, 94)
                        recognized_any = True

                        if confidence < best_conf:
                            best_conf = confidence
                            best_name = name
                    else:
                        text = f"Inconnu ({conf_value})"
                except Exception:
                    text = "Inconnu"
                    conf_value = None

            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

            top = max(0, y - 28)
            cv2.rectangle(frame, (x, top), (x + w, y), color, -1)
            cv2.putText(
                frame,
                text,
                (x + 6, max(18, y - 8)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

        if recognized_any and best_name:
            if best_name != self.last_recognized_name:
                self.last_recognized_name = best_name
                self.last_label.config(text=f"Dernière personne reconnue : {best_name}")
            self.set_info(f"Reconnu : {best_name} (confiance {int(best_conf)})", COLOR_PRIMARY)

        return frame

    def process_capture(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            self.set_info(f"Capture de {self.capture_name} : aucun visage détecté.", COLOR_MUTED)
            return frame

        (x, y, w, h) = faces[0]
        face_sample = gray[y:y + h, x:x + w]
        face_sample = cv2.resize(face_sample, (200, 200))
        self.capture_samples.append(face_sample)

        cv2.rectangle(frame, (x, y), (x + w, y + h), (34, 197, 94), 2)
        cv2.putText(
            frame,
            f"{len(self.capture_samples)}/{SAMPLE_TARGET}",
            (x, max(20, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (34, 197, 94),
            2
        )

        self.set_info(
            f"Capture de {self.capture_name} : {len(self.capture_samples)}/{SAMPLE_TARGET}",
            COLOR_PRIMARY
        )

        if len(self.capture_samples) >= SAMPLE_TARGET:
            self.finish_capture()

        return frame

    def show_frame(self, frame):
        frame = cv2.resize(frame, FRAME_SIZE)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)

        self.video_label.imgtk = imgtk
        self.video_label.configure(image=imgtk)

    # Gestion des personnes
    def add_user(self):
        if self.current_mode == "capture":
            messagebox.showwarning("Capture en cours", "Une capture est déjà en cours.")
            return

        name = simpledialog.askstring("Nouvelle personne", "Nom de la personne :")
        if not name:
            return

        if name in self.known_names:
            messagebox.showerror("Erreur", f"{name} existe déjà.")
            return

        self.capture_name = name
        self.capture_samples = []
        self.current_mode = "capture"
        self.set_info(f"Capture de {name} en cours...", COLOR_PRIMARY)

    def finish_capture(self):
        name = self.capture_name
        if not name:
            return

        self.save_face_samples(name, self.capture_samples[:SAMPLE_TARGET])
        self.known_names.append(name)

        self.train_recognizer()
        self.save_data()

        self.refresh_names_list()

        self.current_mode = "detection"
        self.capture_name = ""
        self.capture_samples = []

        if self.trained:
            messagebox.showinfo("Succès", f"{name} a été ajouté et le modèle a été entraîné.")
            self.set_info("Capture terminée et modèle entraîné.", COLOR_PRIMARY)
        else:
            messagebox.showinfo("Succès", f"{name} a été ajouté (images enregistrées).")
            self.set_info("Capture terminée. Modèle non entraîné.", COLOR_DANGER)

    def save_face_samples(self, name, samples):
        os.makedirs(FACE_SAMPLES_DIR, exist_ok=True)
        person_dir = os.path.join(FACE_SAMPLES_DIR, name)
        os.makedirs(person_dir, exist_ok=True)

        for i, img in enumerate(samples):
            path = os.path.join(person_dir, f"sample_{i}.jpg")
            cv2.imwrite(path, img)

    def delete_user(self):
        if self.current_mode == "capture":
            messagebox.showwarning("Capture en cours", "Termine d'abord la capture avant de supprimer.")
            return

        if not self.known_names:
            messagebox.showwarning("Aucun visage", "Aucune personne enregistrée.")
            return

        selection = self.names_list.curselection()
        if not selection:
            messagebox.showwarning("Sélection vide", "Sélectionne une personne dans la liste.")
            return

        index = selection[0]
        name = self.known_names[index]

        confirm = messagebox.askyesno(
            "Confirmation",
            f"Supprimer définitivement {name} et ses images ?"
        )
        if not confirm:
            return

        person_dir = os.path.join(FACE_SAMPLES_DIR, name)
        if os.path.isdir(person_dir):
            try:
                shutil.rmtree(person_dir)
            except Exception:
                messagebox.showerror("Erreur", "Impossible de supprimer le dossier des images.")
                return

        self.known_names.pop(index)

        self.train_recognizer()
        self.save_data()

        self.refresh_names_list()
        self.set_info(f"{name} supprimé (modèle mis à jour).", COLOR_DANGER)

    def refresh_names_list(self):
        self.names_list.delete(0, tk.END)
        for name in self.known_names:
            self.names_list.insert(tk.END, name)

    def set_info(self, text, color):
        if text == self._last_info_text:
            return
        self._last_info_text = text
        self.info_label.config(text=text, fg=color)

    # Modèle
    def train_recognizer(self):
        if self.face_recognizer is None:
            self.trained = False
            return

        os.makedirs(FACE_SAMPLES_DIR, exist_ok=True)

        faces = []
        labels = []

        for user_id, name in enumerate(self.known_names):
            person_dir = os.path.join(FACE_SAMPLES_DIR, name)
            if not os.path.isdir(person_dir):
                continue

            for filename in os.listdir(person_dir):
                if not filename.lower().endswith(".jpg"):
                    continue

                img_path = os.path.join(person_dir, filename)
                img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
                if img is None:
                    continue

                faces.append(img)
                labels.append(user_id)

        if faces:
            self.face_recognizer.train(faces, np.array(labels))
            self.trained = True
        else:
            self.trained = False

    def save_data(self):
        if self.face_recognizer is not None and self.trained:
            self.face_recognizer.write(RECO_MODEL_FILE)

        with open(NAMES_FILE, "wb") as f:
            pickle.dump(self.known_names, f)

    def load_data(self):
        if os.path.exists(NAMES_FILE):
            try:
                with open(NAMES_FILE, "rb") as f:
                    self.known_names = pickle.load(f)
            except Exception:
                self.known_names = []

        if self.face_recognizer is not None and os.path.exists(RECO_MODEL_FILE):
            try:
                self.face_recognizer.read(RECO_MODEL_FILE)
                self.trained = True
            except Exception:
                self.trained = False

    # Fermeture propre
    def quit_app(self):
        self.camera_running = False
        if self.video is not None:
            self.video.release()
        self.root.quit()
        self.root.destroy()

    # Lance l'application
    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)
        self.root.mainloop()


if __name__ == "__main__":
    app = RecognitionSystemApp()
    app.run()
