from pyswip import Prolog
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import font as tkfont

# Initialisation de Prolog

prolog = Prolog()
try:
    prolog.consult("enquete.pl")
except Exception as e:
    messagebox.showerror("Erreur de chargement", f"Impossible de charger enquete.pl. Assurez-vous que le fichier est présent et non corrompu.\n\nDétails : {e}")
    exit()

try:
    suspects_raw = list(prolog.query("suspect(X)"))
    crimes_raw = list(prolog.query("crime_type(X)"))
    
    suspects = sorted([s["X"] for s in suspects_raw])
    crimes = sorted([c["X"] for c in crimes_raw])
except Exception as e:
    messagebox.showerror("Erreur de données", "Impossible de charger les suspects et les crimes depuis Prolog. Vérifiez les faits dans 'enquete.pl'.")
    exit()

def verifier_culpabilite():
    """Vérifie si un suspect est coupable d'un crime donné en interrogeant Prolog."""
    suspect = combo_suspect.get()
    crime = combo_crime.get()

    if not suspect or not crime:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un suspect et un crime pour vérifier la culpabilité.")
        return


    result = list(prolog.query(f"is_guilty({suspect.lower()}, {crime.lower()})"))
    
    if result:
        lbl_result.config(text=f" {suspect.capitalize()} est coupable de {crime.lower()}.", fg="#28a745")
    else:
        lbl_result.config(text=f" {suspect.capitalize()} n'est pas coupable de {crime.lower()}.", fg="#dc3545")

def lister_coupables():
    """Liste tous les suspects coupables pour un crime donné en interrogeant Prolog."""
    crime = combo_crime.get()
    if not crime:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un crime pour lister les coupables.")
        return

    results = list(prolog.query(f"guilty_suspects({crime.lower()}, Suspect)"))
    
    if results:
        coupables = ", ".join([r["Suspect"].capitalize() for r in results])
        lbl_result.config(text=f" Coupables pour {crime.lower()} : {coupables}", fg="#007bff")
    else:
        lbl_result.config(text=f"Aucun coupable trouvé pour {crime.lower()}.", fg="#ffc107")

def reinitialiser():
    combo_suspect.set('')
    combo_crime.set('')
    lbl_result.config(text="")

# Interface graphique 
root = tk.Tk()
root.title("Détective PROLOG")
root.geometry("480x350")
root.resizable(False, False)
root.configure(bg="#f8f9fa")


style = ttk.Style(root)
style.theme_use("clam")
style.configure("TCombobox", fieldbackground="#e9ecef", foreground="#495057", font=("Arial", 11))
style.configure("TButton", font=("Arial", 10, "bold"), padding=10, relief="flat", foreground="white")
style.configure("Green.TButton", background="#28a745")
style.configure("Blue.TButton", background="#007bff")
style.configure("Red.TButton", background="#dc3545")
style.map("TButton", background=[('active', "#0056b3")])

main_font = tkfont.Font(family="Arial", size=11)
title_font = tkfont.Font(family="Arial", size=16, weight="bold")

main_frame = tk.Frame(root, padx=30, pady=30, bg="#f8f9fa")
main_frame.pack(fill="both", expand=True)


title_label = tk.Label(main_frame, text="Système d'Enquête policière", font=title_font, bg="#f8f9fa", fg="#343a40")
title_label.pack(pady=(0, 25))


suspect_frame = tk.Frame(main_frame, bg="#f8f9fa")
suspect_frame.pack(fill="x", pady=5)
tk.Label(suspect_frame, text=" Suspect :", bg="#f8f9fa", font=main_font, fg="#495057").pack(side="left")
combo_suspect = ttk.Combobox(suspect_frame, values=suspects, state="readonly", width=25)
combo_suspect.pack(side="right")
if suspects: combo_suspect.current(0)

crime_frame = tk.Frame(main_frame, bg="#f8f9fa")
crime_frame.pack(fill="x", pady=5)
tk.Label(crime_frame, text=" Crime :", bg="#f8f9fa", font=main_font, fg="#495057").pack(side="left")
combo_crime = ttk.Combobox(crime_frame, values=crimes, state="readonly", width=25)
combo_crime.pack(side="right")
if crimes: combo_crime.current(0)

btn_frame = tk.Frame(main_frame, bg="#f8f9fa")
btn_frame.pack(pady=25)
btn1 = ttk.Button(btn_frame, text="Vérifier Culpabilité", command=verifier_culpabilite, style="Green.TButton")
btn1.pack(side="left", padx=5)
btn2 = ttk.Button(btn_frame, text="Lister Coupables", command=lister_coupables, style="Blue.TButton")
btn2.pack(side="left", padx=5)
btn3 = ttk.Button(btn_frame, text="Réinitialiser", command=reinitialiser, style="Red.TButton")
btn3.pack(side="left", padx=5)

lbl_result = tk.Label(main_frame, text="", bg="#f8f9fa", font=("Arial", 12, "italic"))
lbl_result.pack(pady=15)

root.mainloop()
