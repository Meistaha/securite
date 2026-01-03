# calculatrice.py
import tkinter as tk

def lancer_calculatrice():
    # --------- LOGIQUE ----------
    def ajouter(valeur):
        ecran.set(ecran.get() + valeur)

    def calculer(event=None):
        expression = ecran.get()
        try:
            allowed = "0123456789+-*/."
            if not all(c in allowed for c in expression):
                raise ValueError("Expression non valide")
            result = str(eval(expression))
            ecran.set(result)
        except Exception:
            ecran.set("Erreur")

    def effacer():
        ecran.set("")

    def backspace():
        ecran.set(ecran.get()[:-1])

    # --------- FENÊTRE ----------
    fenetre = tk.Tk()
    fenetre.title("Calculatrice")
    fenetre.geometry("320x460")
    fenetre.configure(bg="#121212")
    fenetre.resizable(False, False)

    # --------- ÉCRAN ----------
    global ecran
    ecran = tk.StringVar()
    affichage = tk.Entry(
        fenetre,
        textvariable=ecran,
        font=("Segoe UI", 28),
        bg="#121212",
        fg="white",
        bd=0,
        justify="right",
        insertbackground="white",
        disabledforeground="white"
    )
    affichage.pack(fill="x", padx=20, pady=(20, 10))
    affichage.focus_set()

    def block_typing(event):
        return "break"
    affichage.bind("<Key>", block_typing)

    # --------- BOUTONS ----------
    frame = tk.Frame(fenetre, bg="#121212")
    frame.pack(padx=10, pady=10, fill="both", expand=True)

    def creer_bouton(text, row, col, bg, cmd, colspan=1):
        bouton = tk.Button(
            frame,
            text=text,
            font=("Segoe UI", 14),
            bg=bg,
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            bd=0,
            width=5,
            height=2,
            command=cmd
        )
        bouton.grid(row=row, column=col, columnspan=colspan,
                    padx=6, pady=6, sticky="nsew")

    for i in range(4):
        frame.columnconfigure(i, weight=1)
    for i in range(5):
        frame.rowconfigure(i, weight=1)

    # Ligne 1
    creer_bouton("C", 0, 0, "#d32f2f", effacer, colspan=2)
    creer_bouton("⌫", 0, 2, "#616161", backspace)
    creer_bouton("/", 0, 3, "#ff9800", lambda: ajouter("/"))

    # Ligne 2
    creer_bouton("7", 1, 0, "#1f1f1f", lambda: ajouter("7"))
    creer_bouton("8", 1, 1, "#1f1f1f", lambda: ajouter("8"))
    creer_bouton("9", 1, 2, "#1f1f1f", lambda: ajouter("9"))
    creer_bouton("*", 1, 3, "#ff9800", lambda: ajouter("*"))

    # Ligne 3
    creer_bouton("4", 2, 0, "#1f1f1f", lambda: ajouter("4"))
    creer_bouton("5", 2, 1, "#1f1f1f", lambda: ajouter("5"))
    creer_bouton("6", 2, 2, "#1f1f1f", lambda: ajouter("6"))
    creer_bouton("-", 2, 3, "#ff9800", lambda: ajouter("-"))

    # Ligne 4
    creer_bouton("1", 3, 0, "#1f1f1f", lambda: ajouter("1"))
    creer_bouton("2", 3, 1, "#1f1f1f", lambda: ajouter("2"))
    creer_bouton("3", 3, 2, "#1f1f1f", lambda: ajouter("3"))
    creer_bouton("+", 3, 3, "#ff9800", lambda: ajouter("+"))

    # Ligne 5
    creer_bouton("0", 4, 0, "#1f1f1f", lambda: ajouter("0"), colspan=2)
    creer_bouton(".", 4, 2, "#1f1f1f", lambda: ajouter("."))
    creer_bouton("=", 4, 3, "#4caf50", calculer)

    # Raccourcis clavier
    def key_handler(event):
        char = event.char
        if char in "0123456789+-*/.":
            ajouter(char)
        elif event.keysym == "Return":
            calculer()
        elif event.keysym == "BackSpace":
            backspace()
        elif event.keysym.upper() == "C":
            effacer()

    fenetre.bind("<Key>", key_handler)
    fenetre.mainloop()

if __name__ == "__main__":
    lancer_calculatrice()
