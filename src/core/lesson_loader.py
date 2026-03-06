# =============================================================================
# lesson_loader.py — Catalogue de leçons embarquées
# Auteur : Pr. Brahim BAKKAS
# =============================================================================


LESSONS = [
    {"name": "01 — Label simple",          "file": "lesson_01_label.py"},
    {"name": "02 — Bouton & commande",      "file": "lesson_02_button.py"},
    {"name": "03 — Entry & saisie",         "file": "lesson_03_entry.py"},
    {"name": "04 — Formulaire complet",     "file": "lesson_04_form.py"},
    {"name": "05 — Layouts (pack/grid)",    "file": "lesson_05_layout.py"},
    {"name": "06 — Frames & conteneurs",    "file": "lesson_06_frames.py"},
    {"name": "07 — Checkbutton & Radio",    "file": "lesson_07_checks.py"},
    {"name": "08 — Listbox & Scrollbar",    "file": "lesson_08_listbox.py"},
    {"name": "09 — Canvas & dessins",       "file": "lesson_09_canvas.py"},
    {"name": "10 — ttk Widgets modernes",   "file": "lesson_10_ttk.py"},
]


LESSON_CONTENTS: dict[str, str] = {

    "lesson_01_label.py": '''\
# Leçon 01 — tk.Label
# Un Label affiche du texte ou une image.
# 'root' est le conteneur parent (déjà fourni).

label1 = tk.Label(root,
    text="Bonjour, TkLearn Studio !",
    font=("Helvetica", 16, "bold"),
    fg="#1e40af",
    bg="#dbeafe",
    padx=20, pady=10,
    relief="groove"
)
label1.pack(pady=20)

label2 = tk.Label(root,
    text="Un second label en orange",
    font=("Arial", 12),
    fg="white",
    bg="#ea580c",
    padx=12, pady=6
)
label2.pack(pady=5)
''',

    "lesson_02_button.py": '''\
# Leçon 02 — tk.Button & commandes
# Un bouton déclenche une fonction via 'command'.

compteur = [0]  # liste pour permettre la mutation

def incrementer():
    compteur[0] += 1
    label_count.config(text=f"Clics : {compteur[0]}")

def reinitialiser():
    compteur[0] = 0
    label_count.config(text="Clics : 0")

label_count = tk.Label(root,
    text="Clics : 0",
    font=("Helvetica", 18),
    fg="#1e293b"
)
label_count.pack(pady=20)

btn_inc = tk.Button(root,
    text="➕ Incrémenter",
    command=incrementer,
    bg="#16a34a", fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat", padx=16, pady=8,
    cursor="hand2"
)
btn_inc.pack(pady=6)

btn_reset = tk.Button(root,
    text="🔄 Réinitialiser",
    command=reinitialiser,
    bg="#dc2626", fg="white",
    font=("Segoe UI", 11),
    relief="flat", padx=16, pady=8,
    cursor="hand2"
)
btn_reset.pack(pady=6)
''',

    "lesson_03_entry.py": '''\
# Leçon 03 — tk.Entry : champ de saisie
# StringVar synchronise la variable avec le widget.

var_nom = tk.StringVar()

def saluer():
    nom = var_nom.get().strip()
    if nom:
        label_result.config(text=f"Bonjour, {nom} ! 👋", fg="#16a34a")
    else:
        label_result.config(text="⚠️ Veuillez entrer un nom.", fg="#dc2626")

tk.Label(root, text="Votre prénom :", font=("Segoe UI", 11)).pack(pady=(20,4))

entry = tk.Entry(root,
    textvariable=var_nom,
    font=("Segoe UI", 13),
    width=24,
    relief="solid",
    bd=1
)
entry.pack(ipady=4)
entry.focus()

btn = tk.Button(root,
    text="Dire bonjour",
    command=saluer,
    bg="#2563eb", fg="white",
    font=("Segoe UI", 11, "bold"),
    relief="flat", padx=14, pady=6,
    cursor="hand2"
)
btn.pack(pady=10)

label_result = tk.Label(root, text="", font=("Segoe UI", 13))
label_result.pack()
''',

    "lesson_04_form.py": '''\
# Leçon 04 — Formulaire complet avec grid
# grid() positionne les widgets en tableau (ligne, colonne).

FIELDS = ["Prénom", "Nom", "Email", "Téléphone"]
entries = {}

def soumettre():
    lines = []
    for f in FIELDS:
        val = entries[f].get().strip()
        lines.append(f"  {f}: {val if val else '(vide)'}")
    result.config(text="📋 Résumé :\n" + "\n".join(lines))

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

for i, field in enumerate(FIELDS):
    tk.Label(frame, text=field + " :", anchor="w",
             font=("Segoe UI", 10)).grid(row=i, column=0, sticky="w", pady=4)
    e = tk.Entry(frame, width=28, font=("Segoe UI", 10), relief="solid", bd=1)
    e.grid(row=i, column=1, padx=(10,0), pady=4, ipady=3)
    entries[field] = e

btn = tk.Button(frame, text="✅ Soumettre",
    command=soumettre,
    bg="#16a34a", fg="white",
    font=("Segoe UI", 10, "bold"),
    relief="flat", pady=6, cursor="hand2")
btn.grid(row=len(FIELDS), column=0, columnspan=2, pady=14, sticky="ew")

result = tk.Label(frame, text="", font=("Courier New", 9),
    justify="left", fg="#1e40af")
result.grid(row=len(FIELDS)+1, column=0, columnspan=2, sticky="w")
''',

    "lesson_05_layout.py": '''\
# Leçon 05 — Layouts : pack vs grid
# Démonstration des deux gestionnaires de géométrie.

tk.Label(root, text="— pack() —", font=("Segoe UI", 10, "bold"),
         bg="#dbeafe", pady=4).pack(fill="x", padx=10, pady=(10,2))

for color, text in [("#ef4444","Rouge"),("#22c55e","Vert"),("#3b82f6","Bleu")]:
    tk.Label(root, text=text, bg=color, fg="white",
             font=("Segoe UI", 10), padx=10, pady=4).pack(
        fill="x", padx=20, pady=2)

tk.Label(root, text="— grid() —", font=("Segoe UI", 10, "bold"),
         bg="#dcfce7", pady=4).pack(fill="x", padx=10, pady=(10,2))

grid_frame = tk.Frame(root)
grid_frame.pack(padx=20, pady=4)

colors = ["#fbbf24","#f87171","#34d399","#60a5fa",
          "#a78bfa","#fb923c","#38bdf8","#4ade80","#f472b6"]
for i, c in enumerate(colors):
    tk.Label(grid_frame, bg=c, width=6, height=2,
             text=f"({i//3},{i%3})", font=("Segoe UI",8)).grid(
        row=i//3, column=i%3, padx=2, pady=2)
''',

    "lesson_06_frames.py": '''\
# Leçon 06 — Frames & LabelFrame
# Les frames organisent et regroupent les widgets.

top = tk.Frame(root, bg="#1e40af", height=40)
top.pack(fill="x")
tk.Label(top, text="En-tête (Frame haut)", bg="#1e40af",
         fg="white", font=("Segoe UI", 11, "bold")).pack(pady=8)

body = tk.Frame(root, pady=10)
body.pack(fill="both", expand=True)

lf1 = tk.LabelFrame(body, text="Section A",
    font=("Segoe UI", 10, "bold"), fg="#1e40af", padx=10, pady=8)
lf1.pack(side="left", fill="both", expand=True, padx=10)
tk.Label(lf1, text="Widget dans\nSection A", justify="center").pack()

lf2 = tk.LabelFrame(body, text="Section B",
    font=("Segoe UI", 10, "bold"), fg="#16a34a", padx=10, pady=8)
lf2.pack(side="left", fill="both", expand=True, padx=10)
tk.Label(lf2, text="Widget dans\nSection B", justify="center").pack()

bot = tk.Frame(root, bg="#f1f5f9", height=30)
bot.pack(fill="x", side="bottom")
tk.Label(bot, text="Pied de page (Frame bas)", bg="#f1f5f9",
         fg="#64748b", font=("Segoe UI", 8)).pack(pady=4)
''',

    "lesson_07_checks.py": '''\
# Leçon 07 — Checkbutton & Radiobutton
# BooleanVar et StringVar contrôlent l\'état.

frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

# --- Checkbuttons ---
tk.Label(frame, text="Langages maîtrisés :",
         font=("Segoe UI", 11, "bold")).pack(anchor="w")

langs = ["Python", "JavaScript", "Java", "C++", "Rust"]
vars_check = {}
for lang in langs:
    var = tk.BooleanVar()
    vars_check[lang] = var
    tk.Checkbutton(frame, text=lang, variable=var,
                   font=("Segoe UI", 10)).pack(anchor="w", padx=20)

# --- Radiobuttons ---
tk.Label(frame, text="\nNiveau :",
         font=("Segoe UI", 11, "bold")).pack(anchor="w")
var_level = tk.StringVar(value="Débutant")
for level in ["Débutant", "Intermédiaire", "Expert"]:
    tk.Radiobutton(frame, text=level, variable=var_level,
                   value=level, font=("Segoe UI", 10)).pack(anchor="w", padx=20)

def afficher():
    choix = [l for l, v in vars_check.items() if v.get()]
    lbl.config(text=f"Langages: {', '.join(choix) or 'aucun'}\nNiveau: {var_level.get()}")

tk.Button(frame, text="Afficher", command=afficher,
    bg="#7c3aed", fg="white", relief="flat",
    padx=12, pady=4, cursor="hand2").pack(pady=10)
lbl = tk.Label(frame, text="", font=("Segoe UI", 10), fg="#1e40af")
lbl.pack()
''',

    "lesson_08_listbox.py": '''\
# Leçon 08 — Listbox & Scrollbar
# Une Listbox affiche une liste sélectionnable.

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

tk.Label(frame, text="Frameworks Python :",
         font=("Segoe UI", 11, "bold")).pack(anchor="w")

list_frame = tk.Frame(frame)
list_frame.pack(fill="both", expand=True, pady=8)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set,
    font=("Segoe UI", 11), selectbackground="#2563eb",
    selectforeground="white", height=8, bd=1, relief="solid")
listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox.yview)

items = ["Django","Flask","FastAPI","Pyramid","Tornado",
         "Starlette","Bottle","CherryPy","Falcon","Sanic"]
for item in items:
    listbox.insert(tk.END, item)

lbl = tk.Label(frame, text="Sélectionnez un framework →", font=("Segoe UI", 10))
lbl.pack()

def on_select(event):
    sel = listbox.curselection()
    if sel:
        lbl.config(text=f"✅ Choix : {listbox.get(sel[0])}", fg="#16a34a")

listbox.bind("<<ListboxSelect>>", on_select)
''',

    "lesson_09_canvas.py": '''\
# Leçon 09 — Canvas & formes géométriques
# Canvas permet de dessiner des formes, texte, lignes.

canvas = tk.Canvas(root, width=480, height=280,
    bg="#0f172a", highlightthickness=0)
canvas.pack(padx=10, pady=10)

# Rectangle
canvas.create_rectangle(20, 20, 160, 100,
    fill="#2563eb", outline="#60a5fa", width=2)
canvas.create_text(90, 60, text="Rectangle",
    fill="white", font=("Segoe UI", 10, "bold"))

# Ovale
canvas.create_oval(180, 20, 320, 100,
    fill="#16a34a", outline="#4ade80", width=2)
canvas.create_text(250, 60, text="Ovale",
    fill="white", font=("Segoe UI", 10, "bold"))

# Polygone (triangle)
canvas.create_polygon(370, 100, 340, 20, 460, 20,
    fill="#ea580c", outline="#fb923c", width=2)
canvas.create_text(400, 55, text="Triangle",
    fill="white", font=("Segoe UI", 10, "bold"))

# Ligne
canvas.create_line(20, 140, 460, 140,
    fill="#f8fafc", width=1, dash=(4,4))

# Texte stylisé
canvas.create_text(240, 170, text="🎨 Canvas Tkinter",
    fill="#f8fafc", font=("Segoe UI", 18, "bold"))

# Arc
canvas.create_arc(60, 200, 200, 270,
    start=0, extent=270, fill="#7c3aed", outline="#a78bfa")

# Ligne brisée
canvas.create_line(240, 200, 280, 250, 320, 200, 360, 250, 400, 200,
    fill="#fbbf24", width=3, smooth=True)
''',

    "lesson_10_ttk.py": '''\
# Leçon 10 — Widgets ttk modernes
# ttk offre des widgets au look natif et thémable.

style = ttk.Style()
style.theme_use("clam")

nb = ttk.Notebook(root)
nb.pack(fill="both", expand=True, padx=10, pady=10)

# Onglet 1 — Combobox & Spinbox
tab1 = ttk.Frame(nb)
nb.add(tab1, text="  Combobox  ")

ttk.Label(tab1, text="Choisir un langage :").pack(pady=(20,4))
combo = ttk.Combobox(tab1, values=["Python","Java","C++","Rust","Go"],
    state="readonly", width=20)
combo.current(0)
combo.pack()

ttk.Label(tab1, text="\nQuantité :").pack()
spin = ttk.Spinbox(tab1, from_=1, to=100, width=10)
spin.pack()

# Onglet 2 — Progressbar
tab2 = ttk.Frame(nb)
nb.add(tab2, text="  Progressbar  ")

ttk.Label(tab2, text="Progression :").pack(pady=(20,8))
pb = ttk.Progressbar(tab2, length=300, mode="determinate")
pb.pack()

val = [0]
def avancer():
    val[0] = (val[0] + 10) % 110
    pb["value"] = val[0]

ttk.Button(tab2, text="Avancer +10%", command=avancer).pack(pady=10)

# Onglet 3 — Treeview
tab3 = ttk.Frame(nb)
nb.add(tab3, text="  Treeview  ")

cols = ("Prénom", "Rôle", "Score")
tree = ttk.Treeview(tab3, columns=cols, show="headings", height=5)
for c in cols:
    tree.heading(c, text=c)
    tree.column(c, width=100, anchor="center")
for row in [("Alice","Dev",98),("Bob","Designer",87),
            ("Clara","DevOps",92),("David","QA",79)]:
    tree.insert("", tk.END, values=row)
tree.pack(padx=10, pady=10)
''',
}


class LessonLoader:
    """Gère le catalogue et le chargement des leçons."""

    def __init__(self):
        self._lessons = LESSONS
        self._contents = LESSON_CONTENTS

    def get_lessons(self) -> list[dict]:
        """Retourne la liste des leçons disponibles."""
        return list(self._lessons)

    def load_lesson(self, filename: str) -> str | None:
        """
        Charge le contenu d'une leçon par son nom de fichier.
        Retourne None si introuvable.
        """
        return self._contents.get(filename)

    def get_lesson_count(self) -> int:
        return len(self._lessons)
