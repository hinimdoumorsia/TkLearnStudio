# =============================================================================
# preview.py — Zone de prévisualisation : exécution sécurisée du code
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import tkinter as tk
import tkinter.ttk as ttk
import traceback
import re

from src.utils.constants import (
    COLOR_BG_MEDIUM, COLOR_TEXT_LIGHT, COLOR_WHITE,
    COLOR_ACCENT_GREEN, FONT_TITLE, FONT_LABEL,
)
from src.utils.security import CodeValidator, build_safe_globals


def adapt_standard_tkinter(code: str) -> tuple:
    """
    Adapte automatiquement un code Tkinter "standard" pour TkLearn Studio.

    Transformations appliquées :
      1. Supprime les lignes  fenetre = tk.Tk() / root = tk.Tk() / window = Tk() ...
      2. Supprime fenetre.title(...) / fenetre.geometry(...)
      3. Remplace la variable fenetre par 'root' partout
      4. Supprime mainloop() et fenetre.mainloop()

    Retourne (code_adapte, liste_des_notes).
    """
    notes = []
    lines = code.split("\n")
    new_lines = []

    # Détecte le nom de la variable fenêtre : `fenetre = tk.Tk()` ou `root = Tk()`
    win_var = None
    tk_init_pattern = re.compile(
        r"^(\s*)(\w+)\s*=\s*(?:tk\.Tk|ttk\.Tk|Tk)\s*\(.*\)\s*$"
    )
    for line in lines:
        m = tk_init_pattern.match(line)
        if m:
            win_var = m.group(2)
            break

    for line in lines:
        stripped = line.strip()

        # 1. Supprime fenetre = tk.Tk()
        if tk_init_pattern.match(line):
            notes.append("'{}  = tk.Tk()' supprime -> 'root' est utilise".format(win_var))
            continue

        # 2. Supprime fenetre.title(...) / .geometry(...) etc.
        if win_var and re.match(
            r"^\s*" + re.escape(win_var) + r"\s*\.\s*(title|geometry|configure|config|resizable|iconbitmap)\s*\(.*\)\s*$",
            line
        ):
            notes.append("'{}' supprime (non applicable dans la previsualisation)".format(stripped))
            continue

        # 3. Supprime mainloop()
        mainloop_pat = r"^\s*mainloop\s*\(\s*\)\s*$"
        if win_var:
            mainloop_pat = r"^\s*(?:" + re.escape(win_var) + r"\s*\.\s*)?mainloop\s*\(\s*\)\s*$"
        if re.match(mainloop_pat, line):
            notes.append("'mainloop()' supprime -> gere par TkLearn Studio")
            continue

        # 4. Remplace win_var par 'root' dans le reste
        if win_var and win_var != "root":
            line = re.sub(r"\b" + re.escape(win_var) + r"\b", "root", line)

        new_lines.append(line)

    return "\n".join(new_lines), notes


class PreviewZone(tk.Frame):
    """
    Zone de prévisualisation qui :
    1. Adapte automatiquement le code Tkinter standard
    2. Valide le code (analyse statique)
    3. Efface les widgets précédents
    4. Exécute le code dans un namespace sécurisé
    5. Notifie la console via callbacks
    """

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLOR_BG_MEDIUM, **kwargs)
        self._error_callback   = None
        self._success_callback = None
        self._info_callback    = None
        self._validator = CodeValidator()
        self._build_ui()

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------
    def _build_ui(self):
        # En-tête
        header = tk.Frame(self, bg=COLOR_BG_MEDIUM, padx=10, pady=6)
        header.pack(fill="x")

        tk.Label(header, text="👁 ", bg=COLOR_BG_MEDIUM,
                 font=("Segoe UI", 12)).pack(side="left")
        tk.Label(header, text=" Prévisualisation",
                 bg=COLOR_BG_MEDIUM, fg=COLOR_TEXT_LIGHT,
                 font=FONT_TITLE).pack(side="left")

        self._lbl_status = tk.Label(header, text="",
                                     bg=COLOR_BG_MEDIUM,
                                     fg=COLOR_ACCENT_GREEN,
                                     font=FONT_LABEL)
        self._lbl_status.pack(side="right")

        # Zone de rendu blanche
        render_wrapper = tk.Frame(self, bg="#dee2e6", padx=1, pady=1)
        render_wrapper.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        self.render_area = tk.Frame(render_wrapper, bg=COLOR_WHITE)
        self.render_area.pack(fill="both", expand=True)

        # Message d'accueil
        self._show_welcome()

    def _show_welcome(self):
        """Affiche le message initial dans la zone de rendu."""
        self._clear_render()
        tk.Label(
            self.render_area,
            text="🖥  Bienvenue dans TkLearn Studio !\n\nÉcrivez du code Tkinter à gauche\npuis appuyez sur  ▶ Lancer (F5)",
            font=("Segoe UI", 12),
            bg=COLOR_WHITE,
            fg="#64748b",
            justify="center",
            pady=30,
        ).pack(expand=True)

    # ------------------------------------------------------------------
    # Exécution du code
    # ------------------------------------------------------------------
    def execute_code(self, code: str):
        """
        Point d'entrée principal.
        Adapte, valide, puis exécute le code dans un namespace sécurisé.
        """
        if not code.strip():
            self._notify_warning("L'editeur est vide.")
            return

        # 1. Adaptation automatique du code standard Tkinter
        adapted_code, adapt_notes = adapt_standard_tkinter(code)
        for note in adapt_notes:
            self._notify_info("Auto-adaptation : " + note)

        # 2. Validation sécurité
        ok, msg = self._validator.validate(adapted_code)
        if not ok:
            self._notify_error("Securite bloquee\n" + msg)
            return

        # 3. Effacement de la zone de rendu
        self._clear_render()
        self.render_area.update()

        # 4. Construction du namespace sécurisé
        exec_globals = build_safe_globals(self.render_area)

        # 5. Exécution directe sur le thread principal (requis par Tkinter)
        try:
            exec(compile(adapted_code, "<tklearn>", "exec"), exec_globals)  # noqa: S102
            self.render_area.update_idletasks()
            self._lbl_status.config(text="OK")
            self._notify_success()
        except RuntimeError as e:
            self._notify_error(str(e))
        except ImportError as e:
            self._notify_error(str(e))
        except Exception:
            err = traceback.format_exc()
            hint = self._get_hint(err)
            self._notify_error(err + hint)

    # ------------------------------------------------------------------
    # Utilitaires internes
    # ------------------------------------------------------------------
    def _get_hint(self, error: str) -> str:
        """Retourne un conseil pédagogique selon l'erreur détectée."""
        hints = {
            "mainloop":       "\n Conseil : N'utilisez pas mainloop(). La boucle est deja geree.",
            "tk.Tk":          "\n Conseil : N'utilisez pas tk.Tk(). Utilisez directement 'root'.",
            "Tk()":           "\n Conseil : N'utilisez pas Tk(). Utilisez directement 'root'.",
            "NameError":      "\n Conseil : Variable non definie. Verifiez l'orthographe.",
            "AttributeError": "\n Conseil : Attribut introuvable. Verifiez le nom du widget.",
            "TypeError":      "\n Conseil : Mauvais type ou nombre d'arguments.",
        }
        for key, hint in hints.items():
            if key in error:
                return hint
        return ""

    def _clear_render(self):
        """Détruit tous les widgets enfants de render_area."""
        for widget in self.render_area.winfo_children():
            widget.destroy()

    def _notify_success(self):
        if self._success_callback:
            self._success_callback()

    def _notify_error(self, message: str):
        self._lbl_status.config(text="Erreur")
        if self._error_callback:
            self._error_callback(message)

    def _notify_warning(self, message: str):
        if self._error_callback:
            self._error_callback(message)

    def _notify_info(self, message: str):
        if self._info_callback:
            self._info_callback(message)

    # ------------------------------------------------------------------
    # API publique — Callbacks
    # ------------------------------------------------------------------
    def set_error_callback(self, callback):
        self._error_callback = callback

    def set_success_callback(self, callback):
        self._success_callback = callback

    def set_info_callback(self, callback):
        self._info_callback = callback

    def clear_preview(self):
        self._lbl_status.config(text="")
        self._show_welcome()
