# =============================================================================
# file_manager.py — Ouverture et sauvegarde de fichiers Python
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import os
import tkinter as tk
from tkinter import filedialog, messagebox
from src.utils.constants import ALLOWED_EXT, MAX_CODE_SIZE


class FileManager:
    """Gère les dialogues d'ouverture/sauvegarde et la lecture/écriture."""

    def __init__(self):
        self._current_path: str | None = None

    @property
    def current_path(self) -> str | None:
        return self._current_path

    # ------------------------------------------------------------------
    # Ouverture
    # ------------------------------------------------------------------
    def open_file(self, parent_widget) -> str | None:
        """
        Ouvre un dialogue de sélection de fichier .py.
        Retourne le contenu du fichier, ou None si annulé/erreur.
        """
        path = filedialog.askopenfilename(
            parent=parent_widget,
            title="Ouvrir un fichier Python",
            filetypes=ALLOWED_EXT,
            defaultextension=".py"
        )
        if not path:
            return None

        return self._read_file(path, parent_widget)

    def _read_file(self, path: str, parent_widget) -> str | None:
        """Lit le fichier en sécurité."""
        try:
            # Vérification taille avant lecture
            size = os.path.getsize(path)
            if size > MAX_CODE_SIZE:
                messagebox.showerror(
                    "Fichier trop volumineux",
                    f"Le fichier dépasse la taille maximale autorisée ({MAX_CODE_SIZE} octets).",
                    parent=parent_widget
                )
                return None

            with open(path, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()

            self._current_path = path
            return content

        except PermissionError:
            messagebox.showerror(
                "Accès refusé",
                f"Impossible de lire le fichier :\n{path}",
                parent=parent_widget
            )
        except Exception as e:
            messagebox.showerror(
                "Erreur de lecture",
                f"Une erreur est survenue :\n{e}",
                parent=parent_widget
            )
        return None

    # ------------------------------------------------------------------
    # Sauvegarde
    # ------------------------------------------------------------------
    def save_file(self, content: str, parent_widget, force_dialog: bool = False) -> bool:
        """
        Sauvegarde le contenu.
        Si aucun chemin courant ou force_dialog=True, ouvre un dialogue.
        Retourne True si la sauvegarde a réussi.
        """
        if not self._current_path or force_dialog:
            path = filedialog.asksaveasfilename(
                parent=parent_widget,
                title="Sauvegarder le fichier",
                filetypes=ALLOWED_EXT,
                defaultextension=".py"
            )
            if not path:
                return False
            self._current_path = path

        return self._write_file(self._current_path, content, parent_widget)

    def save_as(self, content: str, parent_widget) -> bool:
        """Toujours ouvrir le dialogue Sauvegarder sous."""
        return self.save_file(content, parent_widget, force_dialog=True)

    def _write_file(self, path: str, content: str, parent_widget) -> bool:
        """Écrit le fichier en sécurité."""
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return True
        except PermissionError:
            messagebox.showerror(
                "Accès refusé",
                f"Impossible d'écrire dans :\n{path}",
                parent=parent_widget
            )
        except Exception as e:
            messagebox.showerror(
                "Erreur d'écriture",
                f"Une erreur est survenue :\n{e}",
                parent=parent_widget
            )
        return False

    def reset_path(self):
        """Réinitialise le chemin courant (Nouveau fichier)."""
        self._current_path = None

    def get_title_suffix(self) -> str:
        """Retourne le nom du fichier courant pour la barre de titre."""
        if self._current_path:
            return os.path.basename(self._current_path)
        return "Sans titre"
