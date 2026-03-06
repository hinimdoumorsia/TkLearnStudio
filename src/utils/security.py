# =============================================================================
# security.py — Sécurisation de l'exécution du code étudiant
# Auteur : Pr. Brahim BAKKAS
# =============================================================================

import ast
import re
from src.utils.constants import FORBIDDEN_MODULES, MAX_CODE_SIZE


class CodeSecurityError(Exception):
    """Levée quand le code contient des éléments dangereux."""
    pass


class CodeValidator:
    """
    Analyse statique du code avant exec().
    Vérifie l'AST et le texte brut pour bloquer
    toute tentative d'accès au système de fichiers,
    réseau, ou exécution de processus externes.
    """

    FORBIDDEN_AST_CALLS = frozenset([
        "eval", "exec", "compile",
        "__import__", "open", "input",
        "breakpoint", "exit", "quit",
        "globals", "locals", "vars",
        "getattr", "setattr", "delattr",
        "object.__subclasses__",
    ])

    FORBIDDEN_ATTRS = frozenset([
        "__class__", "__bases__", "__subclasses__",
        "__globals__", "__builtins__", "__code__",
        "__reduce__", "__reduce_ex__",
        "mro", "__mro__",
    ])

    FORBIDDEN_PATTERNS = [
        r"\bos\b",
        r"\bsys\b",
        r"\bsubprocess\b",
        r"\bshutil\b",
        r"\bsocket\b",
        r"\burllib\b",
        r"\bhttp\b",
        r"\bctypes\b",
        r"\bimportlib\b",
        r"__import__",
        r"__builtins__",
        r"__subclasses__",
        r"\bopen\s*\(",
        r"\beval\s*\(",
        r"\bexec\s*\(",
        r"\bcompile\s*\(",
        r"\bbreakpoint\s*\(",
    ]

    def validate(self, code: str) -> tuple[bool, str]:
        """
        Valide le code.
        Retourne (True, "") si OK, (False, message_erreur) sinon.
        """
        # 1. Taille maximale
        if len(code) > MAX_CODE_SIZE:
            return False, f"❌ Code trop long ({len(code)} > {MAX_CODE_SIZE} caractères)"

        # 2. Vérification des patterns interdits (regex rapide)
        for pattern in self.FORBIDDEN_PATTERNS:
            if re.search(pattern, code):
                match = re.search(pattern, code)
                return False, f"❌ Instruction interdite détectée : '{match.group()}'"

        # 3. Analyse AST (syntaxe Python)
        try:
            tree = ast.parse(code)
        except SyntaxError as e:
            return False, f"❌ Erreur de syntaxe : {e}"

        # 4. Parcours de l'AST
        for node in ast.walk(tree):
            # Imports interdits
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                result = self._check_import(node)
                if result:
                    return False, result

            # Appels de fonctions interdites
            if isinstance(node, ast.Call):
                result = self._check_call(node)
                if result:
                    return False, result

            # Accès aux attributs dangereux
            if isinstance(node, ast.Attribute):
                if node.attr in self.FORBIDDEN_ATTRS:
                    return False, f"❌ Accès à l'attribut interdit : '{node.attr}'"

        return True, ""

    def _check_import(self, node) -> str:
        """Vérifie les imports."""
        if isinstance(node, ast.Import):
            for alias in node.names:
                module_name = alias.name.split(".")[0]
                if module_name in FORBIDDEN_MODULES:
                    return f"❌ Import interdit : '{alias.name}'"
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                module_name = node.module.split(".")[0]
                if module_name in FORBIDDEN_MODULES:
                    return f"❌ Import interdit : 'from {node.module}'"
        return ""

    def _check_call(self, node) -> str:
        """Vérifie les appels de fonctions."""
        if isinstance(node.func, ast.Name):
            if node.func.id in self.FORBIDDEN_AST_CALLS:
                return f"❌ Appel interdit : '{node.func.id}()'"
        elif isinstance(node.func, ast.Attribute):
            if node.func.attr in self.FORBIDDEN_AST_CALLS:
                return f"❌ Appel interdit : '.{node.func.attr}()'"
        return ""


def build_safe_globals(render_frame) -> dict:
    """
    Construit le namespace sécurisé injecté dans exec().
    Seuls tkinter, ttk et quelques modules safe sont exposés.
    """
    import tkinter as _tk
    import tkinter.ttk as _ttk
    import math
    import random
    import string
    import re as re_module
    import datetime

    # Modules autorisés pour __import__ contrôlé
    _SAFE_IMPORT_MAP = {
        "tkinter":     _tk,
        "tk":          _tk,
        "tkinter.ttk": _ttk,
        "ttk":         _ttk,
        "math":        math,
        "random":      random,
        "string":      string,
        "re":          re_module,
        "datetime":    datetime,
    }

    def _safe_import(name, *args, **kwargs):
        """__import__ contrôlé : autorise uniquement les modules de la liste blanche."""
        base = name.split(".")[0]
        if name in _SAFE_IMPORT_MAP:
            return _SAFE_IMPORT_MAP[name]
        if base in _SAFE_IMPORT_MAP:
            return _SAFE_IMPORT_MAP[base]
        raise ImportError(
            f"Import '{name}' non autorisé dans TkLearn Studio.\n"
            f"Modules autorisés : tkinter, tkinter.ttk, math, random, string, re, datetime"
        )

    # Classe Tk factice qui redirige vers render_frame
    class _FakeTk:
        """Remplace tk.Tk() — redirige silencieusement vers root (render_area)."""
        def __new__(cls, *args, **kwargs):
            raise RuntimeError(
                "⚠️  Dans TkLearn Studio, 'root' est déjà fourni.\n"
                "Ne pas utiliser tk.Tk() ni mainloop().\n"
                "Utilisez directement 'root' comme fenêtre parente."
            )

    # Patch tk pour bloquer Tk() et mainloop()
    import types
    tk_safe = types.ModuleType("tkinter")
    tk_safe.__dict__.update(_tk.__dict__)
    tk_safe.Tk = _FakeTk
    tk_safe.mainloop = lambda *a, **k: None   # silencieux

    safe_builtins = {
        "__import__": _safe_import,
        "print":    print,
        "len":      len,   "range":      range,   "enumerate": enumerate,
        "zip":      zip,   "map":        map,      "filter":   filter,
        "list":     list,  "dict":       dict,     "tuple":    tuple,
        "set":      set,   "str":        str,      "int":      int,
        "float":    float, "bool":       bool,
        "abs":      abs,   "round":      round,    "min":      min,
        "max":      max,   "sum":        sum,      "sorted":   sorted,
        "reversed": reversed,
        "isinstance": isinstance, "issubclass": issubclass,
        "hasattr":  hasattr,      "type":       type,
        "True":     True,  "False": False, "None": None,
        "Exception":      Exception,
        "ValueError":     ValueError,
        "TypeError":      TypeError,
        "KeyError":       KeyError,
        "IndexError":     IndexError,
        "AttributeError": AttributeError,
        "StopIteration":  StopIteration,
        "NotImplementedError": NotImplementedError,
    }

    return {
        "__builtins__": safe_builtins,
        "tk":       tk_safe,
        "ttk":      _ttk,
        "tkinter":  tk_safe,
        "root":     render_frame,
        "math":     math,
        "random":   random,
        "string":   string,
        "re":       re_module,
        "datetime": datetime,
    }
