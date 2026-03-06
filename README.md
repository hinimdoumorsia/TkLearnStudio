# 🖥 TkLearn Studio v1.0

> **Environnement interactif d'apprentissage Tkinter**  
> Auteur : **Pr. Brahim BAKKAS** · Interface Graphique Desktop · Mars 2026

---

## 📋 Table des Matières

1. [Présentation du Projet](#1-présentation-du-projet)
2. [Architecture MVC](#2-architecture-mvc)
3. [Structure des Fichiers](#3-structure-des-fichiers)
4. [Modules & Responsabilités](#4-modules--responsabilités)
5. [Widgets Tkinter Utilisés](#5-widgets-tkinter-utilisés)
6. [Sécurité & Sandbox](#6-sécurité--sandbox)
7. [Catalogue des Leçons](#7-catalogue-des-leçons)
8. [Flux d'Exécution — F5](#8-flux-dexécution--f5)
9. [Raccourcis Clavier](#9-raccourcis-clavier)
10. [Installation & Lancement](#10-installation--lancement)
11. [Feuille de Route](#11-feuille-de-route)

---

## 1. Présentation du Projet

**TkLearn Studio** est un environnement interactif d'apprentissage Tkinter développé en Python 3.x. Il permet aux étudiants d'écrire, tester et visualiser du code d'interface graphique en temps réel, sans configuration préalable.

L'interface est divisée en trois zones principales :

- **Zone gauche** — Éditeur de code avec coloration syntaxique et numérotation des lignes
- **Zone droite** — Prévisualisation en direct du rendu graphique
- **Zone basse** — Console de logs horodatée multi-niveaux

### Objectifs pédagogiques

| Objectif | Description |
|---|---|
| ✍️ Écrire du code | Saisir et éditer du code Python Tkinter dans un éditeur avec coloration syntaxique |
| 👁 Voir en direct | Visualiser immédiatement le rendu graphique dans la zone de prévisualisation intégrée |
| 🐞 Comprendre les erreurs | Lire les messages d'erreur horodatés et la console pour corriger et progresser |
| 📚 Suivre des leçons | Charger 10 leçons progressives : Label, Bouton, Entry, formulaires, Canvas, ttk |
| 🔒 Sécurité sandbox | Le code est validé et exécuté dans un namespace contrôlé sans accès système |

### Technologies utilisées

| Technologie | Version | Rôle |
|---|---|---|
| Python | 3.10+ | Langage principal |
| Tkinter / ttk | 8.6 | Framework GUI natif, inclus avec Python |
| `ast` (stdlib) | 3.x | Analyse statique du code étudiant avant exec() |
| `re` (stdlib) | 3.x | Adaptateur code standard Tkinter → TkLearn |
| `datetime` (stdlib) | 3.x | Horodatage des logs dans la console |

> ✅ **Zéro dépendance externe** — Le projet fonctionne uniquement avec la bibliothèque standard Python.

---

## 2. Architecture MVC

Le projet respecte le **principe de responsabilité unique (SRP)** : chaque module a un rôle bien défini. Le contrôleur orchestre les échanges entre le modèle et la vue sans couplage fort.

```
┌─────────────────────────────────────────────────────────────────┐
│                        CONTRÔLEUR                               │
│                    main.py — TkLearnStudio                      │
│         setup_callbacks() · raccourcis · PanedWindow            │
└────────────────┬───────────────────────────┬────────────────────┘
                 │                           │
     ┌───────────▼──────────┐   ┌────────────▼──────────────┐
     │        MODÈLE        │   │           VUE              │
     │    src/core/         │   │         src/ui/            │
     │                      │   │                            │
     │  lesson_loader.py    │   │  editor.py                 │
     │  → 10 leçons         │   │  → Éditeur + syntaxe       │
     │    embarquées        │   │                            │
     │                      │   │  preview.py                │
     │  file_manager.py     │   │  → Rendu + exec()          │
     │  → Ouverture /       │   │                            │
     │    Sauvegarde .py    │   │  console.py                │
     │                      │   │  → Logs colorés            │
     │  src/utils/          │   │                            │
     │  constants.py        │   │  menus.py                  │
     │  security.py         │   │  → MenuBar                 │
     └──────────────────────┘   └────────────────────────────┘
```

### Tableau des responsabilités MVC

| Couche | Fichier | Responsabilité |
|---|---|---|
| **MODÈLE** | `lesson_loader.py` | Catalogue de 10 leçons embarquées, getter de contenus |
| **MODÈLE** | `file_manager.py` | Dialogues d'ouverture/sauvegarde fichiers `.py` sécurisés |
| **VUE** | `editor.py` | Widget Text + scrollbars + coloration syntaxique + numéros de lignes |
| **VUE** | `preview.py` | Zone de rendu : validation, adaptation automatique, `exec()` contrôlé |
| **VUE** | `console.py` | Logs horodatés 4 niveaux : info / succès / erreur / warning |
| **VUE** | `menus.py` | `MenuBar` héritant `tk.Menu` — callbacks injectés par le contrôleur |
| **CONTRÔLEUR** | `main.py` | Orchestre tout : instancie MVC, `setup_callbacks()`, raccourcis clavier |
| **CONFIG** | `constants.py` | Toutes les constantes globales (couleurs, polices, sécurité, dimensions) |
| **SÉCURITÉ** | `security.py` | `CodeValidator` AST + `build_safe_globals()` + `__import__` contrôlé |

---

## 3. Structure des Fichiers

```
TkLearnStudio/
├── main.py                    ← Point d'entrée & contrôleur MVC
├── README.md
├── lessons/                   ← Répertoire réservé aux leçons externes (v2)
└── src/
    ├── __init__.py
    ├── ui/                    ← VUE — Interface graphique Tkinter
    │   ├── __init__.py
    │   ├── editor.py          ← Éditeur code + coloration syntaxique + numéros
    │   ├── preview.py         ← Zone de rendu (exec sécurisé + adaptateur)
    │   ├── console.py         ← Console de logs multi-niveaux horodatée
    │   └── menus.py           ← Barre de menus (Fichier / Édition / Leçons / Aide)
    ├── core/                  ← MODÈLE — Données & logique métier
    │   ├── __init__.py
    │   ├── lesson_loader.py   ← Catalogue de 10 leçons embarquées
    │   └── file_manager.py    ← Ouverture / Sauvegarde fichiers .py
    └── utils/                 ← Utilitaires transversaux
        ├── __init__.py
        ├── constants.py       ← Configuration globale (couleurs, polices, sécurité)
        └── security.py        ← Validation AST + namespace sécurisé
```

### Description des fichiers

| Fichier | Taille estimée | Rôle principal |
|---|---|---|
| `main.py` | ~250 lignes | Contrôleur principal, boucle `mainloop()` |
| `editor.py` | ~180 lignes | Widget Text, scrollbars, coloration par tags regex |
| `preview.py` | ~200 lignes | Adaptateur code + `exec()` + gestion d'erreurs pédagogique |
| `console.py` | ~120 lignes | Zone de logs multi-niveaux avec tags colorés |
| `menus.py` | ~80 lignes | `MenuBar` héritant `tk.Menu`, callbacks injectés |
| `lesson_loader.py` | ~400 lignes | 10 leçons complètes embarquées dans des chaînes Python |
| `file_manager.py` | ~100 lignes | Dialogues `filedialog`, lecture/écriture sécurisée |
| `constants.py` | ~100 lignes | Couleurs, polices, modules autorisés/interdits |
| `security.py` | ~180 lignes | `CodeValidator`, `build_safe_globals`, `_FakeTk` |

---

## 4. Modules & Responsabilités

### `main.py` — Contrôleur Principal

| Méthode | Description |
|---|---|
| `TkLearnStudio.__init__()` | Initialise `root`, thème ttk, instancie tous les modules MVC |
| `_build_ui()` | Crée `PanedWindow` vertical + horizontal, toolbar, zones éditeur/preview/console |
| `_build_toolbar()` | Crée les 4 boutons (Lancer, Effacer, Sauvegarder, Charger leçon) |
| `_setup_callbacks()` | Lie `menubar`, `preview` et `console` via callbacks croisés |
| `_setup_shortcuts()` | Bind F5, Ctrl+S/N/O/Q/L/M sur la fenêtre `root` |
| `_run()` | Récupère `editor.get_code()` et appelle `preview.execute_code()` |
| `_load_lesson()` | Ouvre une fenêtre `Toplevel` modale avec `Listbox` des leçons |
| `_new_file()` | Vide l'éditeur + reset `file_manager` + met à jour le titre |
| `_save()` / `_save_as()` | Sauvegarde via `file_manager`, met à jour la barre de titre |
| `_show_shortcuts()` | Affiche `messagebox` avec tous les raccourcis |
| `_show_about()` | Affiche les informations de l'application |

### `editor.py` — Zone d'Édition

| Composant | Widget Tkinter | Fonctionnalité |
|---|---|---|
| Zone de texte | `tk.Text` | Police Courier New 11pt, `undo=True`, `maxundo=100`, `wrap=NONE` |
| Numéros de lignes | `tk.Text` (sync) | Colonne gauche lecture seule, synchronisée au défilement vertical |
| Scrollbar verticale | `ttk.Scrollbar` | Défilement synchronisé avec la numérotation des lignes |
| Scrollbar horizontale | `ttk.Scrollbar` | Défilement horizontal (`wrap=NONE` obligatoire) |
| Label position | `tk.Label` | Affiche `Ln X, Col Y` en temps réel dans l'en-tête |
| Coloration syntaxique | Tags `tk.Text` | 9 catégories : `keyword`, `string`, `comment`, `function`, `number`... |

**Tags de coloration syntaxique :**

| Tag | Couleur | Exemples de tokens |
|---|---|---|
| `keyword` | `#60a5fa` (bleu) | `if`, `for`, `def`, `class`, `import`, `return`... |
| `string` | `#86efac` (vert) | `"texte"`, `'texte'`, `"""docstring"""` |
| `comment` | `#64748b` (gris italique) | `# commentaire` |
| `function` | `#fbbf24` (jaune) | Nom après `def` |
| `number` | `#f472b6` (rose) | `42`, `3.14`, `0xFF` |
| `import` | `#a78bfa` (violet gras) | `import`, `from`, `as` |
| `self_kw` | `#fb923c` (orange) | `self` |
| `tkwidget` | `#38bdf8` (bleu clair) | `tk`, `ttk`, `Label`, `Button`, `root`, `END`... |
| `builtin` | `#34d399` (vert menthe) | `len`, `range`, `print`, `str`, `int`... |

### `preview.py` — Zone de Prévisualisation

| Méthode | Description |
|---|---|
| `adapt_standard_tkinter(code)` | Transforme `tk.Tk()`, `mainloop()`, `fenetre.title()` → compatible `root` |
| `execute_code(code)` | Pipeline complet : adapter → valider → effacer → exec → notifier |
| `_clear_render()` | Détruit tous les widgets enfants de `render_area` |
| `_get_hint(error)` | Retourne un conseil pédagogique 💡 selon le type d'erreur détectée |
| `set_error_callback(cb)` | Injecte la fonction `console.show_error` depuis le contrôleur |
| `set_success_callback(cb)` | Injecte la fonction `console.show_success` depuis le contrôleur |
| `set_info_callback(cb)` | Injecte la fonction `console.show_info` pour les messages d'adaptation |

### `security.py` — Module de Sécurité

| Composant | Rôle |
|---|---|
| `CodeValidator.validate()` | Point d'entrée : taille, regex patterns, analyse AST |
| `_check_import()` | Bloque `os`, `sys`, `subprocess`, `socket`, `ctypes`, `importlib`... |
| `_check_call()` | Bloque `eval()`, `exec()`, `open()`, `compile()`, `breakpoint()`... |
| `FORBIDDEN_ATTRS` | Bloque `__subclasses__`, `__globals__`, `__builtins__`, `__code__`... |
| `build_safe_globals()` | Construit le namespace : `tk`, `ttk`, `math`, `random`, `re`, `datetime` |
| `_safe_import()` | Remplace `__import__` : autorise seulement la liste blanche |
| `_FakeTk` (classe) | Intercepte `tk.Tk()` et lève `RuntimeError` avec message pédagogique |

---

## 5. Widgets Tkinter Utilisés

| Widget | Module | Fichier | Rôle dans l'application |
|---|---|---|---|
| `tk.Tk` | `tkinter` | `main.py` | Fenêtre principale de l'application |
| `ttk.PanedWindow` | `tkinter.ttk` | `main.py` | Séparateurs redimensionnables horizontal et vertical |
| `ttk.Frame` | `tkinter.ttk` | `main.py` | Conteneurs gauche, droite et bas |
| `tk.Button` | `tkinter` | `main.py` | Boutons de la barre d'outils (Lancer, Effacer, Sauvegarder...) |
| `tk.Text` | `tkinter` | `editor.py` | Zone d'édition du code avec tags de coloration syntaxique |
| `tk.Text` | `tkinter` | `editor.py` | Numérotation des lignes (`state=disabled`) |
| `ttk.Scrollbar` | `tkinter.ttk` | `editor.py` | Défilement vertical et horizontal de l'éditeur |
| `tk.Frame` | `tkinter` | `preview.py` | `render_area` : conteneur blanc de rendu du code étudiant |
| `tk.Text` | `tkinter` | `console.py` | Console de logs (`state=disabled`, tags colorés horodatés) |
| `tk.Menu` | `tkinter` | `menus.py` | Barre de menus Fichier / Édition / Leçons / Aide |
| `tk.Toplevel` | `tkinter` | `main.py` | Fenêtre modale de sélection des leçons |
| `tk.Listbox` | `tkinter` | `main.py` | Liste des leçons disponibles dans le Toplevel |
| `ttk.Label` | `tkinter.ttk` | `editor/preview` | Titres des zones et indicateur de position curseur |

---

## 6. Sécurité & Sandbox

TkLearn Studio implémente un **système de sandbox à 3 niveaux** pour protéger la machine hôte lors de l'exécution du code étudiant.

### Niveau 1 — Analyse Statique par Regex (pré-filtrage rapide)

| Pattern bloqué | Exemple de code dangereux intercepté |
|---|---|
| `\bos\b` | `import os ; os.remove('/etc/passwd')` |
| `\bsys\b` | `import sys ; sys.exit()` |
| `\bsubprocess\b` | `subprocess.run(['rm', '-rf', '/'])` |
| `open\s*\(` | `open('passwords.txt', 'r').read()` |
| `eval\s*\(` | `eval(input('Enter code: '))` |
| `__import__` | `__import__('os').system('whoami')` |
| `__subclasses__` | `object.__subclasses__()[59]()._module.__builtins__` |

### Niveau 2 — Analyse AST (arbre syntaxique abstrait)

L'AST Python est parcouru nœud par nœud **avant toute exécution**. Les vérifications portent sur :

| Nœud AST | Vérification |
|---|---|
| `ast.Import` / `ast.ImportFrom` | Vérifie chaque module contre la liste noire `FORBIDDEN_MODULES` |
| `ast.Call` | Détecte les appels à `eval()`, `exec()`, `compile()`, `open()`, `breakpoint()`... |
| `ast.Attribute` | Bloque l'accès à `__subclasses__`, `__globals__`, `__code__`, `__builtins__`... |

**Modules interdits (liste noire complète) :**

```
os · sys · subprocess · shutil · pathlib · socket · urllib · http
ftplib · smtplib · importlib · pickle · shelve · marshal
ctypes · cffi · threading · multiprocessing
```

### Niveau 3 — Namespace Restreint (exécution)

```python
exec_globals = {
    "__builtins__"  : safe_builtins,      # dict liste-blanche (30 fonctions seulement)
    "__import__"    : _safe_import,        # imports contrôlés — liste blanche uniquement
    "tk"            : tk_safe,             # Tkinter patché — tk.Tk() bloqué
    "ttk"           : ttk,                 # ttk complet disponible
    "root"          : render_area,         # La "fenêtre" = zone de prévisualisation
    "math"          : math,
    "random"        : random,
    "re"            : re,
    "datetime"      : datetime,
}
```

| Clé dans `exec_globals` | Valeur injectée | Raison |
|---|---|---|
| `__builtins__` | dict liste-blanche (30 fonctions) | Remplace les builtins complets — bloque `file`, `network`... |
| `__import__` | `_safe_import()` personnalisé | Autorise seulement `tkinter`, `math`, `random`, `re`, `datetime` |
| `tk` | Module tkinter patché (`_FakeTk`) | `tk.Tk()` lève `RuntimeError`, `mainloop()` silencieux |
| `ttk` | Module `tkinter.ttk` original | Accès complet aux widgets ttk modernes |
| `root` | `render_area` (`tk.Frame` blanc) | La "fenêtre" de l'étudiant = zone de prévisualisation |
| `math` / `random` | Modules stdlib originaux | Utilitaires mathématiques et génération aléatoire |
| `re` / `datetime` | Modules stdlib originaux | Expressions régulières et manipulation de dates |

### Adaptateur de code automatique

TkLearn Studio inclut un **adaptateur automatique** qui convertit le code Tkinter standard avant validation :

| Code original (style standard) | Transformation appliquée |
|---|---|
| `fenetre = tk.Tk()` | ❌ Supprimé — `root` est déjà fourni |
| `fenetre.title("Mon App")` | ❌ Supprimé — non applicable dans la prévisualisation |
| `fenetre.geometry("300x200")` | ❌ Supprimé — non applicable dans la prévisualisation |
| `fenetre.mainloop()` | ❌ Supprimé — géré par TkLearn Studio |
| `tk.Label(fenetre, ...)` | ✅ Remplacé par `tk.Label(root, ...)` |
| `tk.Button(fenetre, ...)` | ✅ Remplacé par `tk.Button(root, ...)` |

> 💡 Les étudiants peuvent coller n'importe quel code Tkinter standard — TkLearn Studio l'adapte automatiquement.

---

## 7. Catalogue des Leçons

10 leçons progressives sont embarquées directement dans `lesson_loader.py` — aucun fichier externe requis.

| N° | Titre | Widgets abordés | Concepts clés |
|---|---|---|---|
| 01 | Label simple | `tk.Label` | `text`, `font`, `fg`, `bg`, `padx`, `pady`, `relief` |
| 02 | Bouton & commande | `tk.Button`, `tk.Label` | `command`, `lambda`, mutation via liste |
| 03 | Entry & saisie | `tk.Entry`, `tk.Button`, `tk.Label` | `StringVar`, `get()`, `strip()`, `focus()` |
| 04 | Formulaire complet | `tk.Entry` ×4, `tk.Button`, `tk.Label` | `grid()`, `columnspan`, `sticky`, `anchor` |
| 05 | Layouts pack/grid | `tk.Label` ×12 | `pack(fill, side)`, `grid(row, column)` |
| 06 | Frames & conteneurs | `tk.Frame`, `tk.LabelFrame` | `side`, `fill`, `expand`, `padx`, sections |
| 07 | Checkbutton & Radio | `tk.Checkbutton`, `tk.Radiobutton` | `BooleanVar`, `StringVar`, `curselection` |
| 08 | Listbox & Scrollbar | `tk.Listbox`, `tk.Scrollbar` | `yscrollcommand`, `<<ListboxSelect>>` |
| 09 | Canvas & dessins | `tk.Canvas` | `create_rectangle`, `create_oval`, `create_polygon`, `create_line`, `create_text` |
| 10 | ttk Widgets modernes | `ttk.Notebook`, `ttk.Combobox`, `ttk.Treeview`, `ttk.Progressbar` | `theme_use()`, onglets, `insert()` |

---

## 8. Flux d'Exécution — F5

Voici le pipeline complet déclenché par l'appui sur **F5** :

```
Étudiant appuie F5
        │
        ▼
[ Contrôleur — main.py ]
  _run() → editor.get_code()
        │
        ▼
[ Adaptateur — preview.py ]
  adapt_standard_tkinter()
  → Supprime tk.Tk(), mainloop(), fenetre.title()...
  → Remplace fenetre → root
  → Notifie la console (show_info)
        │
        ▼
[ Validateur — security.py ]
  CodeValidator.validate()
  → Vérifie taille (< 50 000 chars)
  → Analyse regex (patterns dangereux)
  → Analyse AST (imports, calls, attrs)
        │
     ┌──┴──┐
   ÉCHEC   OK
     │      │
     ▼      ▼
 console  _clear_render()
 .show_   → Détruit tous les widgets
 error()  → render_area.update()
          │
          ▼
     [ build_safe_globals(render_area) ]
     → Namespace sécurisé construit
          │
          ▼
     exec(compile(code, "<tklearn>", "exec"), exec_globals)
          │
       ┌──┴──┐
     ERREUR  OK
       │      │
       ▼      ▼
  show_error() show_success()
  + traceback  + "✔ OK"
  + conseil 💡
```

### Détail des transformations de l'adaptateur

```python
# Code étudiant saisi :
import tkinter as tk
fenetre = tk.Tk()
fenetre.title("Mon App")
fenetre.geometry("300x200")
label = tk.Label(fenetre, text="Bonjour")
label.pack()
fenetre.mainloop()

# Après adapt_standard_tkinter() :
import tkinter as tk
label = tk.Label(root, text="Bonjour")
label.pack()
```

---

## 9. Raccourcis Clavier

| Raccourci | Action | Méthode appelée |
|---|---|---|
| `F5` | Lancer l'exécution du code | `_run()` |
| `Ctrl + S` | Sauvegarder le fichier courant | `_save()` |
| `Ctrl + N` | Nouveau fichier vierge | `_new_file()` |
| `Ctrl + O` | Ouvrir un fichier `.py` | `_open()` |
| `Ctrl + L` | Effacer l'éditeur | `_clear_editor()` |
| `Ctrl + M` | Ouvrir le sélecteur de leçons | `_load_lesson()` |
| `Ctrl + Z` | Annuler (undo natif Tkinter) | `_undo()` |
| `Ctrl + Y` | Rétablir (redo natif Tkinter) | `_redo()` |
| `Ctrl + Q` | Quitter l'application | `_on_quit()` |
| `Tab` | Indenter de 4 espaces | `_on_tab()` → retourne `"break"` |
| `Entrée` | Auto-indentation intelligente | `_on_return()` → détecte `:` en fin de ligne |

---

## 10. Installation & Lancement

### Prérequis

| Élément | Version minimale | Vérification | Remarque |
|---|---|---|---|
| Python | 3.10+ | `python --version` | Python 3.13.x recommandé |
| Tkinter | 8.6 | `python -c "import tkinter; print(tkinter.TkVersion)"` | Inclus avec Python sur Windows/macOS |
| pip | — | — | **Aucun `pip install` nécessaire** |
| Réseau | — | — | **Aucune connexion requise** |

### Installation de Tkinter par OS

| Système d'exploitation | Commande |
|---|---|
| **Windows 10 / 11** | Cocher *"tcl/tk and IDLE"* lors de l'installation Python depuis [python.org](https://python.org) |
| **Ubuntu / Debian** | `sudo apt install python3-tk` |
| **Fedora / RHEL** | `sudo dnf install python3-tkinter` |
| **macOS (Homebrew)** | `brew install python-tk@3.13` |
| **macOS (python.org)** | Inclus automatiquement — aucune action requise |

### Lancement

```bash
# 1. Décompresser l'archive
unzip TkLearnStudio.zip

# 2. Se placer dans le répertoire
cd TkLearnStudio

# 3. Lancer l'application
python main.py

# Sur Linux/macOS si 'python' pointe vers Python 2 :
python3 main.py
```

### Validation de la syntaxe (optionnel)

```bash
# Vérifier tous les modules avant lancement
python -m py_compile src/utils/constants.py
python -m py_compile src/utils/security.py
python -m py_compile src/core/lesson_loader.py
python -m py_compile src/core/file_manager.py
python -m py_compile src/ui/editor.py
python -m py_compile src/ui/preview.py
python -m py_compile src/ui/console.py
python -m py_compile src/ui/menus.py
python -m py_compile main.py
```

---

## 11. Feuille de Route

### Améliorations planifiées

| Priorité | Fonctionnalité | Description technique |
|---|---|---|
| 🔴 Haute | Thème sombre / clair | Switcher dynamique via `ttk.Style` + `constants.py` |
| 🔴 Haute | Leçons externes (`.py`) | Lecture des fichiers dans `lessons/` via `os.listdir()` |
| 🟡 Moyenne | Auto-complétion Tkinter | Dictionnaire de widgets/options + popup `tk.Listbox` |
| 🟡 Moyenne | Coloration avancée (pygments) | Remplacement du moteur regex par `pygments` + tags |
| 🟡 Moyenne | Numérotation cliquable | Sélection de ligne via clic sur la colonne de numérotation |
| 🟢 Basse | Système de progression | JSON local : leçons complétées + score étudiant |
| 🟢 Basse | Export PDF | Capture du `render_area` + code via `reportlab` ou `fpdf2` |
| 🟢 Basse | Multi-onglets | `ttk.Notebook` dans la zone éditeur pour plusieurs fichiers |

### Points d'amélioration identifiés

| Limitation actuelle | Solution envisagée |
|---|---|
| Pas de numérotation de lignes cliquable | Binding `<Button-1>` sur `_line_numbers` |
| Coloration syntaxique par regex (lente sur gros fichiers) | Migration vers `pygments` avec invalidation partielle |
| Leçons uniquement embarquées dans le code | Chargement depuis `lessons/*.py` avec métadonnées JSON |
| Pas de sauvegarde de la session | Pickle ou JSON dans `~/.tklearn/session.json` |

---

## Récapitulatif technique

| Critère | Valeur |
|---|---|
| Nombre de modules | 9 fichiers Python |
| Erreurs syntaxiques | 0 (validé avec `py_compile`) |
| Dépendances externes | 0 (`pip install` non requis) |
| Lignes de code (total) | ~1 600 lignes |
| Leçons embarquées | 10 leçons progressives |
| Niveaux de sécurité | 3 (regex + AST + namespace) |
| Modules interdits | 18 (os, sys, subprocess...) |
| Fonctions builtins exposées | 30 (liste blanche minimale) |
| Raccourcis clavier | 11 |
| Widgets Tkinter utilisés | 13 types différents |

---

*TkLearn Studio — Principe de responsabilité unique (SRP) · Chaque module est indépendant et testable séparément.*  
*Pr. Brahim BAKKAS · Interface Graphique Desktop · Mars 2026*
