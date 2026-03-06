# =============================================================================
# menus.py — Barre de menus principale
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import tkinter as tk
from src.utils.constants import APP_TITLE, APP_VERSION, APP_AUTHOR


class MenuBar(tk.Menu):
    """
    Barre de menus : Fichier | Édition | Leçons | Aide
    Les commandes sont injectées par le contrôleur (main.py).
    """

    def __init__(self, parent):
        super().__init__(parent, tearoff=0)
        self._callbacks: dict = {}
        self._build_menus()

    def _build_menus(self):
        # ---- Fichier ----
        file_menu = tk.Menu(self, tearoff=0)
        file_menu.add_command(
            label="Nouveau         Ctrl+N",
            command=lambda: self._call("new")
        )
        file_menu.add_command(
            label="Ouvrir…         Ctrl+O",
            command=lambda: self._call("open")
        )
        file_menu.add_separator()
        file_menu.add_command(
            label="Sauvegarder     Ctrl+S",
            command=lambda: self._call("save")
        )
        file_menu.add_command(
            label="Sauvegarder sous…",
            command=lambda: self._call("save_as")
        )
        file_menu.add_separator()
        file_menu.add_command(
            label="Quitter          Ctrl+Q",
            command=lambda: self._call("quit")
        )
        self.add_cascade(label="Fichier", menu=file_menu)

        # ---- Édition ----
        edit_menu = tk.Menu(self, tearoff=0)
        edit_menu.add_command(
            label="Annuler          Ctrl+Z",
            command=lambda: self._call("undo")
        )
        edit_menu.add_command(
            label="Rétablir         Ctrl+Y",
            command=lambda: self._call("redo")
        )
        edit_menu.add_separator()
        edit_menu.add_command(
            label="Effacer l'éditeur   Ctrl+L",
            command=lambda: self._call("clear_editor")
        )
        edit_menu.add_command(
            label="Effacer la console",
            command=lambda: self._call("clear_console")
        )
        self.add_cascade(label="Édition", menu=edit_menu)

        # ---- Leçons ----
        lessons_menu = tk.Menu(self, tearoff=0)
        lessons_menu.add_command(
            label="Charger une leçon…   Ctrl+M",
            command=lambda: self._call("load_lesson")
        )
        self.add_cascade(label="Leçons", menu=lessons_menu)

        # ---- Aide ----
        help_menu = tk.Menu(self, tearoff=0)
        help_menu.add_command(
            label="Raccourcis clavier",
            command=lambda: self._call("shortcuts")
        )
        help_menu.add_separator()
        help_menu.add_command(
            label="À propos",
            command=lambda: self._call("about")
        )
        self.add_cascade(label="Aide", menu=help_menu)

    def register(self, action: str, callback):
        """Enregistre un callback pour une action donnée."""
        self._callbacks[action] = callback

    def _call(self, action: str):
        cb = self._callbacks.get(action)
        if cb:
            cb()
