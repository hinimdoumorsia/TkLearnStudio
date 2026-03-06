#!/usr/bin/env python3
# =============================================================================
# main.py — Contrôleur principal TkLearn Studio
# Auteur : Pr. Brahim BAKKAS
# Architecture : MVC
# =============================================================================

import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox

# Modèle
from src.core.lesson_loader import LessonLoader
from src.core.file_manager  import FileManager

# Vue
from src.ui.editor  import EditorZone
from src.ui.preview import PreviewZone
from src.ui.console import ConsoleZone
from src.ui.menus   import MenuBar

# Configuration
from src.utils.constants import (
    APP_TITLE, APP_VERSION, APP_AUTHOR,
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_MIN_W, WINDOW_MIN_H,
    COLOR_BG_DARK, COLOR_BG_MEDIUM, COLOR_TEXT_LIGHT,
    COLOR_ACCENT_BLUE, COLOR_ACCENT_GREEN, COLOR_ACCENT_ORANGE,
    COLOR_WHITE, COLOR_BORDER,
    FONT_BUTTON, FONT_TITLE,
    SHORTCUT_RUN, SHORTCUT_SAVE, SHORTCUT_NEW,
    SHORTCUT_OPEN, SHORTCUT_QUIT, SHORTCUT_CLEAR, SHORTCUT_LESSON,
)

# Code de démarrage affiché dans l'éditeur
STARTER_CODE = '''\
# Bienvenue dans TkLearn Studio !
# Chargez une leçon via la barre d'outils
# ou écrivez votre propre code Tkinter.
#
# 'root' est déjà fourni — n'utilisez PAS tk.Tk() ni mainloop().
# Exemple :

label = tk.Label(root,
    text="Hello, TkLearn !",
    font=("Helvetica", 18, "bold"),
    fg="#1e40af",
    bg="#dbeafe",
    padx=20, pady=10,
    relief="groove"
)
label.pack(pady=30)

btn = tk.Button(root,
    text="Cliquez-moi !",
    bg="#16a34a", fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat", padx=14, pady=8,
    cursor="hand2",
    command=lambda: label.config(text="Bravo ! 🎉")
)
btn.pack()
'''


class TkLearnStudio:
    """
    Contrôleur principal MVC.
    Orchestre les modules Modèle, Vue et gère tous les événements.
    """

    def __init__(self):
        # --- Fenêtre principale ---
        self.root = tk.Tk()
        self.root.title(f"{APP_TITLE} v{APP_VERSION}")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_MIN_W, WINDOW_MIN_H)
        self.root.configure(bg=COLOR_BG_DARK)
        self._set_icon()

        # --- Modèle ---
        self.lesson_loader = LessonLoader()
        self.file_manager  = FileManager()

        # --- Thème ttk ---
        self._apply_theme()

        # --- Vue ---
        self._build_ui()

        # --- Callbacks ---
        self._setup_callbacks()

        # --- Raccourcis clavier ---
        self._setup_shortcuts()

        # --- Code initial ---
        self.editor.set_code(STARTER_CODE)

        # --- Protocole fermeture ---
        self.root.protocol("WM_DELETE_WINDOW", self._on_quit)

    # ------------------------------------------------------------------
    # Construction de l'interface
    # ------------------------------------------------------------------
    def _set_icon(self):
        try:
            self.root.iconbitmap(default="")
        except Exception:
            pass

    def _apply_theme(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure("TFrame",       background=COLOR_BG_DARK)
        style.configure("Dark.TFrame",  background=COLOR_BG_MEDIUM)
        style.configure("TPanedwindow", background=COLOR_BG_DARK)
        style.configure("TScrollbar",
                         background=COLOR_BG_MEDIUM,
                         troughcolor=COLOR_BG_DARK,
                         arrowcolor=COLOR_TEXT_LIGHT)

    def _build_ui(self):
        # ---- Menu bar ----
        self.menubar = MenuBar(self.root)
        self.root.config(menu=self.menubar)

        # ---- Toolbar ----
        self._build_toolbar()

        # ---- PanedWindow vertical : haut (éditeur+preview) / bas (console) ----
        self.v_paned = ttk.PanedWindow(self.root, orient=tk.VERTICAL)
        self.v_paned.pack(fill="both", expand=True, padx=4, pady=(0, 4))

        # --- Zone haute ---
        top_frame = tk.Frame(self.v_paned, bg=COLOR_BG_DARK)
        self.v_paned.add(top_frame, weight=3)

        # ---- PanedWindow horizontal : éditeur / prévisualisation ----
        self.main_paned = ttk.PanedWindow(top_frame, orient=tk.HORIZONTAL)
        self.main_paned.pack(fill="both", expand=True)

        # Colonne gauche
        left_frame = tk.Frame(self.main_paned, bg=COLOR_BG_MEDIUM)
        self.main_paned.add(left_frame, weight=1)

        # Colonne droite
        right_frame = tk.Frame(self.main_paned, bg=COLOR_BG_MEDIUM)
        self.main_paned.add(right_frame, weight=1)

        # ---- Éditeur (gauche) ----
        self.editor = EditorZone(left_frame)
        self.editor.pack(fill="both", expand=True, padx=(4, 2), pady=4)

        # ---- Prévisualisation (droite) ----
        self.preview = PreviewZone(right_frame)
        self.preview.pack(fill="both", expand=True, padx=(2, 4), pady=4)

        # --- Zone basse (console redimensionnable) ---
        bottom_frame = tk.Frame(self.v_paned, bg=COLOR_BG_DARK)
        self.v_paned.add(bottom_frame, weight=1)

        # ---- Console (bas) ----
        self.console = ConsoleZone(bottom_frame)
        self.console.pack(fill="both", expand=True, padx=4, pady=(0, 4))

    def _build_toolbar(self):
        """Construit la barre d'outils avec les boutons principaux."""
        toolbar = tk.Frame(self.root, bg=COLOR_BG_DARK, pady=6, padx=6)
        toolbar.pack(fill="x")

        buttons = [
            ("▶  Lancer (F5)",  self._run,          COLOR_ACCENT_BLUE,    "#1d4ed8"),
            ("🗑  Effacer",      self._clear_editor, "#475569",            "#334155"),
            ("💾  Sauvegarder",  self._save,         "#0f766e",            "#0d5c55"),
            ("📂  Charger leçon",self._load_lesson,  COLOR_ACCENT_ORANGE,  "#c2410c"),
        ]

        for text, cmd, bg, active_bg in buttons:
            btn = tk.Button(
                toolbar,
                text=text,
                command=cmd,
                bg=bg, fg=COLOR_WHITE,
                font=FONT_BUTTON,
                relief="flat",
                padx=16, pady=6,
                cursor="hand2",
                activebackground=active_bg,
                activeforeground=COLOR_WHITE,
                bd=0,
            )
            btn.pack(side="left", padx=4)

    # ------------------------------------------------------------------
    # Callbacks — liaison entre vue, modèle et contrôleur
    # ------------------------------------------------------------------
    def _setup_callbacks(self):
        # Menu → Contrôleur
        actions = {
            "new":           self._new_file,
            "open":          self._open,
            "save":          self._save,
            "save_as":       self._save_as,
            "quit":          self._on_quit,
            "undo":          self._undo,
            "redo":          self._redo,
            "clear_editor":  self._clear_editor,
            "clear_console": self.console.clear,
            "load_lesson":   self._load_lesson,
            "shortcuts":     self._show_shortcuts,
            "about":         self._show_about,
        }
        for action, cb in actions.items():
            self.menubar.register(action, cb)

        # Prévisualisation → Console
        self.preview.set_error_callback(self.console.show_error)
        self.preview.set_success_callback(self.console.show_success)
        self.preview.set_info_callback(self.console.show_info)

    def _setup_shortcuts(self):
        self.root.bind(SHORTCUT_RUN,    lambda e: self._run())
        self.root.bind(SHORTCUT_SAVE,   lambda e: self._save())
        self.root.bind(SHORTCUT_NEW,    lambda e: self._new_file())
        self.root.bind(SHORTCUT_OPEN,   lambda e: self._open())
        self.root.bind(SHORTCUT_QUIT,   lambda e: self._on_quit())
        self.root.bind(SHORTCUT_CLEAR,  lambda e: self._clear_editor())
        self.root.bind(SHORTCUT_LESSON, lambda e: self._load_lesson())

    # ------------------------------------------------------------------
    # Actions Fichier
    # ------------------------------------------------------------------
    def _new_file(self):
        if not self._confirm_discard():
            return
        self.editor.clear()
        self.file_manager.reset_path()
        self._update_title()
        self.console.show_info("Nouveau fichier créé.")

    def _open(self):
        if not self._confirm_discard():
            return
        content = self.file_manager.open_file(self.root)
        if content is not None:
            self.editor.set_code(content)
            self._update_title()
            self.console.show_info(
                f"Fichier ouvert : {self.file_manager.get_title_suffix()}"
            )

    def _save(self):
        code = self.editor.get_code()
        ok = self.file_manager.save_file(code, self.root)
        if ok:
            self._update_title()
            self.console.show_success(
                f"Fichier sauvegardé : {self.file_manager.get_title_suffix()}"
            )

    def _save_as(self):
        code = self.editor.get_code()
        ok = self.file_manager.save_as(code, self.root)
        if ok:
            self._update_title()
            self.console.show_success(
                f"Sauvegardé sous : {self.file_manager.get_title_suffix()}"
            )

    def _confirm_discard(self) -> bool:
        """Demande confirmation avant d'écraser le code courant."""
        code = self.editor.get_code().strip()
        if not code:
            return True
        return messagebox.askyesno(
            "Confirmation",
            "Le code actuel sera perdu.\nContinuer ?",
            parent=self.root,
        )

    def _update_title(self):
        suffix = self.file_manager.get_title_suffix()
        self.root.title(f"{APP_TITLE} v{APP_VERSION} — {suffix}")

    # ------------------------------------------------------------------
    # Actions Édition
    # ------------------------------------------------------------------
    def _run(self):
        code = self.editor.get_code()
        self.console.show_info("Lancement du code…")
        self.preview.execute_code(code)

    def _clear_editor(self):
        if messagebox.askyesno("Effacer", "Effacer tout le code ?", parent=self.root):
            self.editor.clear()
            self.preview.clear_preview()
            self.console.show_info("Éditeur effacé.")

    def _undo(self):
        try:
            self.editor.text_widget.edit_undo()
        except tk.TclError:
            pass

    def _redo(self):
        try:
            self.editor.text_widget.edit_redo()
        except tk.TclError:
            pass

    # ------------------------------------------------------------------
    # Leçons
    # ------------------------------------------------------------------
    def _load_lesson(self):
        """Ouvre la fenêtre de sélection de leçon."""
        lessons = self.lesson_loader.get_lessons()
        win = tk.Toplevel(self.root)
        win.title("Charger une leçon")
        win.geometry("400x420")
        win.configure(bg=COLOR_BG_DARK)
        win.resizable(False, False)
        win.grab_set()
        win.transient(self.root)

        tk.Label(win, text="📚  Sélectionnez une leçon",
                 bg=COLOR_BG_DARK, fg=COLOR_TEXT_LIGHT,
                 font=FONT_TITLE).pack(pady=(16, 8))

        list_frame = tk.Frame(win, bg=COLOR_BG_DARK)
        list_frame.pack(fill="both", expand=True, padx=20)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            bg="#0f1923",
            fg=COLOR_TEXT_LIGHT,
            font=("Segoe UI", 10),
            selectbackground=COLOR_ACCENT_BLUE,
            selectforeground=COLOR_WHITE,
            relief="flat",
            bd=0,
            height=12,
            activestyle="none",
        )
        listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=listbox.yview)

        for lesson in lessons:
            listbox.insert(tk.END, f"  {lesson['name']}")

        btn_frame = tk.Frame(win, bg=COLOR_BG_DARK)
        btn_frame.pack(pady=12)

        def _load():
            sel = listbox.curselection()
            if not sel:
                messagebox.showwarning("Sélection", "Choisissez une leçon.", parent=win)
                return
            idx = sel[0]
            lesson = lessons[idx]
            content = self.lesson_loader.load_lesson(lesson["file"])
            if content:
                if not self._confirm_discard():
                    win.destroy()
                    return
                self.editor.set_code(content)
                self.file_manager.reset_path()
                self._update_title()
                self.console.show_info(f"Leçon chargée : {lesson['name']}")
            else:
                messagebox.showerror("Erreur", "Leçon introuvable.", parent=win)
            win.destroy()

        tk.Button(btn_frame, text="✅ Charger",
            command=_load,
            bg=COLOR_ACCENT_GREEN, fg=COLOR_WHITE,
            font=FONT_BUTTON, relief="flat",
            padx=14, pady=6, cursor="hand2"
        ).pack(side="left", padx=6)

        tk.Button(btn_frame, text="Annuler",
            command=win.destroy,
            bg="#475569", fg=COLOR_WHITE,
            font=FONT_BUTTON, relief="flat",
            padx=14, pady=6, cursor="hand2"
        ).pack(side="left", padx=6)

        listbox.bind("<Double-Button-1>", lambda e: _load())

    # ------------------------------------------------------------------
    # Aide
    # ------------------------------------------------------------------
    def _show_shortcuts(self):
        shortcuts = (
            "F5           →  Lancer le code\n"
            "Ctrl + S     →  Sauvegarder\n"
            "Ctrl + N     →  Nouveau fichier\n"
            "Ctrl + O     →  Ouvrir un fichier\n"
            "Ctrl + L     →  Effacer l'éditeur\n"
            "Ctrl + M     →  Charger une leçon\n"
            "Ctrl + Z     →  Annuler\n"
            "Ctrl + Y     →  Rétablir\n"
            "Ctrl + Q     →  Quitter\n"
            "Tab          →  Indenter (4 espaces)\n"
            "Entrée       →  Auto-indentation"
        )
        messagebox.showinfo("Raccourcis clavier", shortcuts, parent=self.root)

    def _show_about(self):
        messagebox.showinfo(
            f"À propos — {APP_TITLE}",
            f"{APP_TITLE} v{APP_VERSION}\n\n"
            f"Environnement interactif d'apprentissage Tkinter\n\n"
            f"Auteur : {APP_AUTHOR}\n"
            "Interface Graphique Desktop — Mars 2026\n\n"
            "Technologies : Python 3.x · Tkinter/ttk · MVC",
            parent=self.root,
        )

    # ------------------------------------------------------------------
    # Fermeture
    # ------------------------------------------------------------------
    def _on_quit(self):
        if messagebox.askyesno("Quitter", "Voulez-vous vraiment quitter ?", parent=self.root):
            self.root.destroy()

    # ------------------------------------------------------------------
    # Boucle principale
    # ------------------------------------------------------------------
    def run(self):
        self.root.mainloop()


# =============================================================================
# Point d'entrée
# =============================================================================
if __name__ == "__main__":
    app = TkLearnStudio()
    app.run()
