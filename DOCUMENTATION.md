# Documentation - Contrôle d'accès par reconnaissance faciale (Python)

## 1. Présentation
Application Python avec interface Tkinter permettant d'utiliser une webcam pour détecter un visage et reconnaître une personne enregistrée. Le but est de simuler un contrôle d'accès (autorisé si reconnu, refusé si inconnu).

## 2. Dépendances
- opencv-contrib-python
- numpy
- Pillow

Installation:
pip install -r requirements.txt

Lancement:
python reconnaissance_system.py

## 3. Données (pas de base de données)
Le projet ne contient pas de base de données. Les données sont stockées dans:
- face_samples/ : images capturées par personne
- names.pkl : liste des personnes
- face_recognizer.yml : modèle entraîné


### S1 - Démarrage
Avant: rien
Après: fenêtre affichée + caméra visible
Impact: aucun fichier modifié
Capture: docs/screens/s1_apres.png

### S2 - Ajouter une personne
Avant: personne absente de la liste
Après: personne ajoutée + images enregistrées
Impact:
- création de face_samples/NOM/
- mise à jour de names.pkl
- mise à jour de face_recognizer.yml


### S3 - Reconnaissance
Avant: inconnu ou modèle non prêt
Après: nom affiché si reconnu sinon Inconnu
Impact: aucun fichier modifié


### S4 - Suppression
Avant: personne présente + dossier existant
Après: personne supprimée + dossier supprimé
Impact:
- suppression de face_samples/NOM/
- mise à jour de names.pkl
- mise à jour de face_recognizer.yml


## 5. Ce qui est fonctionnel
- interface Tkinter
- webcam
- détection de visage
- ajout (capture 30 images)
- entraînement LBPH
- reconnaissance en direct
- suppression d'une personne
- sauvegarde et rechargement

## 6. Ce qui n'est pas fait / limites
- pas d'authentification admin
- pas de gestion de solde
- reconnaissance sensible à la lumière, angle, distance
- si opencv-contrib-python n'est pas installé, pas de LBPH

## 7. Technologies
- Tkinter: interface
- OpenCV: détection + LBPH
- Pillow: affichage Tkinter
- numpy: entraînement
- pickle: sauvegarde

## 8. Bilan
Difficultés: installation des librairies, seuil de confiance, qualité de capture.
Améliorations: admin, solde, historique des passages.
