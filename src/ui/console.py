# =============================================================================
# console.py — Console de logs multi-niveaux
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import tkinter as tk
import tkinter.ttk as ttk
from datetime import datetime

from src.utils.constants import (
    FONT_CONSOLE, FONT_TITLE, FONT_LABEL,
    CONSOLE_BG, CONSOLE_INFO, CONSOLE_SUCCESS,
    CONSOLE_ERROR, CONSOLE_WARNING, CONSOLE_DEFAULT,
    COLOR_BG_MEDIUM, COLOR_TEXT_LIGHT, COLOR_BORDER,
)


class ConsoleZone(tk.Frame):
    """
    Console de logs avec :
    - Niveaux : info, success, error, warning
    - Horodatage
    - Auto-scroll
    - Bouton effacer
    """

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLOR_BG_MEDIUM, **kwargs)
        self._build_ui()

    def _build_ui(self):
        # En-tête avec bouton effacer
        header = tk.Frame(self, bg="#0a0f14", padx=8, pady=4)
        header.pack(fill="x")

        tk.Label(header, text=">_  Console",
                 bg="#0a0f14", fg=CONSOLE_INFO,
                 font=FONT_TITLE).pack(side="left")

        btn_clear = tk.Button(
            header, text="Effacer",
            command=self.clear,
            bg="#1e293b", fg=CONSOLE_WARNING,
            font=("Segoe UI", 8), relief="flat",
            padx=8, pady=1, cursor="hand2",
            activebackground="#334155",
            activeforeground=COLOR_TEXT_LIGHT,
        )
        btn_clear.pack(side="right", padx=4)

        # Zone de texte
        text_frame = tk.Frame(self, bg=CONSOLE_BG)
        text_frame.pack(fill="both", expand=True)

        self._text = tk.Text(
            text_frame,
            state="disabled",
            bg=CONSOLE_BG,
            fg=CONSOLE_DEFAULT,
            font=FONT_CONSOLE,
            bd=0,
            padx=10,
            pady=6,
            wrap=tk.WORD,
            relief="flat",
            cursor="arrow",
            height=7,
        )
        self._text.pack(side="left", fill="both", expand=True)

        v_scroll = ttk.Scrollbar(text_frame, orient="vertical",
                                  command=self._text.yview)
        v_scroll.pack(side="right", fill="y")
        self._text.configure(yscrollcommand=v_scroll.set)

        # Tags de couleur
        self._text.tag_configure("info",    foreground=CONSOLE_INFO)
        self._text.tag_configure("success", foreground=CONSOLE_SUCCESS,
                                  font=(FONT_CONSOLE[0], FONT_CONSOLE[1], "bold"))
        self._text.tag_configure("error",   foreground=CONSOLE_ERROR,
                                  font=(FONT_CONSOLE[0], FONT_CONSOLE[1], "bold"))
        self._text.tag_configure("warning", foreground=CONSOLE_WARNING)
        self._text.tag_configure("default", foreground=CONSOLE_DEFAULT)
        self._text.tag_configure("time",    foreground="#334155")
        self._text.tag_configure("traceback", foreground="#fca5a5")

        # Message initial
        self.show_info("Console TkLearn Studio initialisée.")
        self.show_info("Appuyez sur F5 pour exécuter votre code.")

    # ------------------------------------------------------------------
    # API publique
    # ------------------------------------------------------------------
    def show_info(self, message: str):
        self._write("[INFO]    ", "info", message)

    def show_success(self, message: str = "Exécution terminée avec succès !"):
        self._write("[OK]      ", "success", f"✔ {message}")

    def show_error(self, message: str):
        lines = message.strip().split("\n")
        # Première ligne en rouge gras
        self._write("[ERREUR]  ", "error", lines[0])
        # Traceback en rouge clair
        if len(lines) > 1:
            self._write_raw("\n".join(lines[1:]), "traceback")

    def show_warning(self, message: str):
        self._write("[AVERT]   ", "warning", f"⚠ {message}")

    def clear(self):
        self._text.configure(state="normal")
        self._text.delete("1.0", tk.END)
        self._text.configure(state="disabled")
        self.show_info("Console effacée.")

    # ------------------------------------------------------------------
    # Méthodes internes
    # ------------------------------------------------------------------
    def _write(self, prefix: str, tag: str, message: str):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._text.configure(state="normal")
        self._text.insert(tk.END, f"[{timestamp}] ", "time")
        self._text.insert(tk.END, prefix, tag)
        self._text.insert(tk.END, message + "\n", "default")
        self._text.see(tk.END)
        self._text.configure(state="disabled")

    def _write_raw(self, text: str, tag: str):
        self._text.configure(state="normal")
        self._text.insert(tk.END, text + "\n", tag)
        self._text.see(tk.END)
        self._text.configure(state="disabled")
