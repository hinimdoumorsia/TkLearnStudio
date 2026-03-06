# =============================================================================
# constants.py — Configuration globale TkLearn Studio
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

APP_TITLE   = "TkLearn Studio"
APP_VERSION = "1.0"
APP_AUTHOR  = "Pr. Brahim BAKKAS"

# Dimensions de la fenêtre principale
WINDOW_WIDTH  = 1200
WINDOW_HEIGHT = 720
WINDOW_MIN_W  = 900
WINDOW_MIN_H  = 550

# Polices
FONT_EDITOR  = ("Courier New", 11)
FONT_CONSOLE = ("Courier New", 10)
FONT_TITLE   = ("Segoe UI", 10, "bold")
FONT_BUTTON  = ("Segoe UI", 10, "bold")
FONT_LABEL   = ("Segoe UI", 9)

# Couleurs — thème principal
COLOR_BG_DARK    = "#1e2a3a"
COLOR_BG_MEDIUM  = "#253447"
COLOR_BG_LIGHT   = "#f0f4f8"
COLOR_ACCENT_BLUE   = "#2563eb"
COLOR_ACCENT_GREEN  = "#16a34a"
COLOR_ACCENT_ORANGE = "#ea580c"
COLOR_ACCENT_PURPLE = "#7c3aed"
COLOR_WHITE      = "#ffffff"
COLOR_TEXT_LIGHT = "#e2e8f0"
COLOR_TEXT_DARK  = "#1e293b"
COLOR_BORDER     = "#334155"

# Couleurs éditeur
EDITOR_BG      = "#0f1923"
EDITOR_FG      = "#e2e8f0"
EDITOR_SELECT  = "#2563eb"
EDITOR_CURSOR  = "#f8fafc"
EDITOR_LINE_BG = "#162032"

# Coloration syntaxique
SYN_KEYWORD   = "#60a5fa"   # bleu
SYN_STRING    = "#86efac"   # vert
SYN_COMMENT   = "#64748b"   # gris
SYN_FUNCTION  = "#fbbf24"   # jaune
SYN_NUMBER    = "#f472b6"   # rose
SYN_IMPORT    = "#a78bfa"   # violet
SYN_SELF      = "#fb923c"   # orange
SYN_TKINTER   = "#38bdf8"   # bleu clair
SYN_BUILTIN   = "#34d399"   # vert menthe

# Couleurs console
CONSOLE_BG      = "#0a0f14"
CONSOLE_INFO    = "#60a5fa"
CONSOLE_SUCCESS = "#4ade80"
CONSOLE_ERROR   = "#f87171"
CONSOLE_WARNING = "#fbbf24"
CONSOLE_DEFAULT = "#94a3b8"

# Sécurité — modules autorisés dans exec()
ALLOWED_MODULES = frozenset([
    "tkinter", "tk", "ttk",
    "math", "random", "string", "re",
    "datetime", "time", "collections",
    "functools", "itertools",
])

# Modules interdits (liste noire explicite)
FORBIDDEN_MODULES = frozenset([
    "os", "sys", "subprocess", "shutil", "pathlib",
    "socket", "urllib", "http", "ftplib", "smtplib",
    "importlib", "builtins", "eval", "exec",
    "open", "file", "compile", "__import__",
    "pickle", "shelve", "marshal",
    "ctypes", "cffi", "threading", "multiprocessing",
])

# Raccourcis clavier
SHORTCUT_RUN    = "<F5>"
SHORTCUT_SAVE   = "<Control-s>"
SHORTCUT_NEW    = "<Control-n>"
SHORTCUT_OPEN   = "<Control-o>"
SHORTCUT_QUIT   = "<Control-q>"
SHORTCUT_CLEAR  = "<Control-l>"
SHORTCUT_LESSON = "<Control-m>"

# Timeout d'exécution (secondes)
EXEC_TIMEOUT = 5

# Extensions de fichiers autorisées
ALLOWED_EXT = [("Fichiers Python", "*.py"), ("Tous les fichiers", "*.*")]

# Taille max du code (en caractères)
MAX_CODE_SIZE = 50_000
