# =============================================================================
# editor.py — Zone d'édition de code avec coloration syntaxique
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import tkinter as tk
import tkinter.ttk as ttk
import re
from src.utils.constants import (
    FONT_EDITOR, FONT_TITLE, FONT_LABEL,
    EDITOR_BG, EDITOR_FG, EDITOR_SELECT, EDITOR_CURSOR, EDITOR_LINE_BG,
    COLOR_ACCENT_BLUE, COLOR_BG_MEDIUM, COLOR_TEXT_LIGHT, COLOR_BORDER,
    SYN_KEYWORD, SYN_STRING, SYN_COMMENT, SYN_FUNCTION,
    SYN_NUMBER, SYN_IMPORT, SYN_SELF, SYN_TKINTER, SYN_BUILTIN,
    COLOR_WHITE,
)

# Mots-clés Python
PY_KEYWORDS = (
    r"\b(False|None|True|and|as|assert|async|await|break|class|continue"
    r"|def|del|elif|else|except|finally|for|from|global|if|import|in"
    r"|is|lambda|nonlocal|not|or|pass|raise|return|try|while|with|yield)\b"
)

PY_BUILTINS = (
    r"\b(abs|all|any|bin|bool|bytes|callable|chr|dict|dir|divmod"
    r"|enumerate|eval|filter|float|format|frozenset|getattr|globals"
    r"|hasattr|hash|help|hex|id|input|int|isinstance|issubclass|iter"
    r"|len|list|locals|map|max|min|next|object|oct|open|ord|pow|print"
    r"|property|range|repr|reversed|round|set|setattr|slice|sorted"
    r"|staticmethod|str|sum|super|tuple|type|vars|zip)\b"
)

TK_WIDGETS = (
    r"\b(tk|ttk|tkinter|Tk|Frame|Label|Button|Entry|Text|Canvas|Menu"
    r"|Scrollbar|Listbox|Toplevel|LabelFrame|PanedWindow|OptionMenu"
    r"|Checkbutton|Radiobutton|Scale|Spinbox|Combobox|Notebook|Treeview"
    r"|Progressbar|Separator|Sizegrip|StringVar|IntVar|BooleanVar|DoubleVar"
    r"|END|BOTH|LEFT|RIGHT|TOP|BOTTOM|X|Y|HORIZONTAL|VERTICAL|NONE|WORD"
    r"|CHAR|DISABLED|NORMAL|ACTIVE|FLAT|GROOVE|RAISED|RIDGE|SOLID|SUNKEN"
    r"|NW|NE|SW|SE|N|S|E|W|CENTER|ANCHOR)\b"
)


class EditorZone(tk.Frame):
    """
    Zone d'édition avec :
    - Numérotation des lignes
    - Coloration syntaxique
    - Scrollbars horizontale + verticale
    - Undo/Redo natif
    """

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLOR_BG_MEDIUM, **kwargs)
        self._build_header()
        self._build_editor()
        self._setup_syntax_tags()
        self._bind_events()

    # ------------------------------------------------------------------
    # Construction de l'interface
    # ------------------------------------------------------------------
    def _build_header(self):
        header = tk.Frame(self, bg=COLOR_BG_MEDIUM, padx=10, pady=6)
        header.pack(fill="x")

        icon_lbl = tk.Label(header, text="📝", bg=COLOR_BG_MEDIUM,
                            font=("Segoe UI", 12))
        icon_lbl.pack(side="left")

        tk.Label(header, text=" Éditeur de code",
                 bg=COLOR_BG_MEDIUM, fg=COLOR_TEXT_LIGHT,
                 font=FONT_TITLE).pack(side="left")

        self._lbl_pos = tk.Label(header, text="Ln 1, Col 1",
                                  bg=COLOR_BG_MEDIUM, fg="#64748b",
                                  font=FONT_LABEL)
        self._lbl_pos.pack(side="right")

    def _build_editor(self):
        """Crée le widget Text avec numérotation et scrollbars."""
        editor_outer = tk.Frame(self, bg=EDITOR_BG)
        editor_outer.pack(fill="both", expand=True)

        # Numérotation des lignes
        self._line_numbers = tk.Text(
            editor_outer,
            width=4,
            bg="#0d1520",
            fg="#4a5568",
            font=FONT_EDITOR,
            state="disabled",
            bd=0,
            padx=4,
            pady=4,
            cursor="arrow",
            relief="flat",
            selectbackground="#0d1520",
        )
        self._line_numbers.pack(side="left", fill="y")

        # Séparateur vertical
        tk.Frame(editor_outer, bg=COLOR_BORDER, width=1).pack(side="left", fill="y")

        # Zone de texte principale
        text_frame = tk.Frame(editor_outer, bg=EDITOR_BG)
        text_frame.pack(side="left", fill="both", expand=True)

        self.text_widget = tk.Text(
            text_frame,
            wrap=tk.NONE,
            font=FONT_EDITOR,
            bg=EDITOR_BG,
            fg=EDITOR_FG,
            insertbackground=EDITOR_CURSOR,
            selectbackground=EDITOR_SELECT,
            selectforeground=COLOR_WHITE,
            undo=True,
            maxundo=100,
            bd=0,
            padx=8,
            pady=4,
            relief="flat",
            spacing1=1,
            spacing3=1,
            tabs="4c",
        )
        self.text_widget.pack(side="left", fill="both", expand=True)

        # Scrollbars
        v_scroll = ttk.Scrollbar(text_frame, orient="vertical",
                                  command=self._on_vscroll)
        v_scroll.pack(side="right", fill="y")
        self.text_widget.configure(yscrollcommand=v_scroll.set)

        h_scroll = ttk.Scrollbar(self, orient="horizontal",
                                  command=self.text_widget.xview)
        h_scroll.pack(fill="x")
        self.text_widget.configure(xscrollcommand=h_scroll.set)

    def _on_vscroll(self, *args):
        self.text_widget.yview(*args)
        self._update_line_numbers()

    # ------------------------------------------------------------------
    # Tags de coloration syntaxique
    # ------------------------------------------------------------------
    def _setup_syntax_tags(self):
        tw = self.text_widget
        tw.tag_configure("keyword",   foreground=SYN_KEYWORD,   font=(FONT_EDITOR[0], FONT_EDITOR[1], "bold"))
        tw.tag_configure("string",    foreground=SYN_STRING)
        tw.tag_configure("comment",   foreground=SYN_COMMENT,   font=(FONT_EDITOR[0], FONT_EDITOR[1], "italic"))
        tw.tag_configure("function",  foreground=SYN_FUNCTION)
        tw.tag_configure("number",    foreground=SYN_NUMBER)
        tw.tag_configure("import",    foreground=SYN_IMPORT,    font=(FONT_EDITOR[0], FONT_EDITOR[1], "bold"))
        tw.tag_configure("self_kw",   foreground=SYN_SELF)
        tw.tag_configure("tkwidget",  foreground=SYN_TKINTER)
        tw.tag_configure("builtin",   foreground=SYN_BUILTIN)

    # ------------------------------------------------------------------
    # Événements
    # ------------------------------------------------------------------
    def _bind_events(self):
        self.text_widget.bind("<<Modified>>", self._on_modified)
        self.text_widget.bind("<KeyRelease>", self._on_key_release)
        self.text_widget.bind("<ButtonRelease>", self._update_cursor_pos)
        # Tab → 4 espaces
        self.text_widget.bind("<Tab>", self._on_tab)
        # Auto-indentation
        self.text_widget.bind("<Return>", self._on_return)

    def _on_modified(self, event=None):
        if self.text_widget.edit_modified():
            self._highlight()
            self._update_line_numbers()
            self._update_cursor_pos()
            self.text_widget.edit_modified(False)

    def _on_key_release(self, event=None):
        self._update_cursor_pos()

    def _on_tab(self, event):
        self.text_widget.insert(tk.INSERT, "    ")
        return "break"

    def _on_return(self, event):
        """Auto-indentation : maintient l'indentation de la ligne courante."""
        line = self.text_widget.get("insert linestart", "insert")
        indent = len(line) - len(line.lstrip())
        # Ajoute un niveau si la ligne se termine par ':'
        if line.rstrip().endswith(":"):
            indent += 4
        self.text_widget.insert(tk.INSERT, "\n" + " " * indent)
        return "break"

    # ------------------------------------------------------------------
    # Numérotation des lignes
    # ------------------------------------------------------------------
    def _update_line_numbers(self):
        content = self.text_widget.get("1.0", tk.END)
        line_count = content.count("\n")
        numbers = "\n".join(str(i) for i in range(1, line_count + 1))

        self._line_numbers.configure(state="normal")
        self._line_numbers.delete("1.0", tk.END)
        self._line_numbers.insert("1.0", numbers)
        # Synchronise la vue
        first, _ = self.text_widget.yview()
        self._line_numbers.yview_moveto(first)
        self._line_numbers.configure(state="disabled")

    # ------------------------------------------------------------------
    # Coloration syntaxique
    # ------------------------------------------------------------------
    def _highlight(self):
        tw = self.text_widget
        code = tw.get("1.0", tk.END)

        # Supprime tous les tags existants
        for tag in ("keyword", "string", "comment", "function",
                    "number", "import", "self_kw", "tkwidget", "builtin"):
            tw.tag_remove(tag, "1.0", tk.END)

        self._apply_tag(code, r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"[^"\n]*"|\'[^\'\n]*\')', "string")
        self._apply_tag(code, r"#[^\n]*", "comment")
        self._apply_tag(code, r"\b(import|from|as)\b", "import")
        self._apply_tag(code, r"\bself\b", "self_kw")
        self._apply_tag(code, PY_KEYWORDS, "keyword")
        self._apply_tag(code, PY_BUILTINS, "builtin")
        self._apply_tag(code, TK_WIDGETS, "tkwidget")
        self._apply_tag(code, r"\bdef\s+(\w+)", "function", group=1)
        self._apply_tag(code, r"\b\d+\.?\d*\b", "number")

    def _apply_tag(self, text: str, pattern: str, tag: str, group: int = 0):
        tw = self.text_widget
        for match in re.finditer(pattern, text, re.MULTILINE):
            start_idx = match.start(group)
            end_idx   = match.end(group)
            start = f"1.0 + {start_idx} chars"
            end   = f"1.0 + {end_idx} chars"
            tw.tag_add(tag, start, end)

    # ------------------------------------------------------------------
    # Position curseur
    # ------------------------------------------------------------------
    def _update_cursor_pos(self, event=None):
        pos = self.text_widget.index(tk.INSERT)
        line, col = pos.split(".")
        self._lbl_pos.config(text=f"Ln {line}, Col {int(col)+1}")

    # ------------------------------------------------------------------
    # API publique
    # ------------------------------------------------------------------
    def get_code(self) -> str:
        """Retourne le code de l'éditeur (sans le '\n' final de tk.Text)."""
        return self.text_widget.get("1.0", tk.END).rstrip("\n")

    def set_code(self, code: str):
        """Remplace le contenu de l'éditeur."""
        self.text_widget.delete("1.0", tk.END)
        self.text_widget.insert("1.0", code)
        self.text_widget.edit_modified(True)
        self.text_widget.edit_reset()

    def clear(self):
        self.set_code("")

    def focus(self):
        self.text_widget.focus_set()
