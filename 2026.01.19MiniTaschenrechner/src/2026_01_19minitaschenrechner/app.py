# ===================================================================
# Mini-Rechner Anwendung mit Tkinter
# ===================================================================
# Diese Anwendung erstellt einen einfachen grafischen Taschenrechner,
# der die vier Grundrechenarten (Addition, Subtraktion, Multiplikation
# und Division) unterstützt.
# ===================================================================

# Import des tkinter-Moduls für die grafische Benutzeroberfläche (GUI)
import tkinter as tk


def calculate(op):
    """
    Führt eine mathematische Berechnung basierend auf dem übergebenen Operator aus.
    
    Diese Funktion liest die Werte aus den beiden Eingabefeldern,
    konvertiert sie in Fließkommazahlen und führt die entsprechende
    Rechenoperation aus.
    
    Parameter:
    ----------
    op : str
        Der mathematische Operator ('+', '-', '*' oder '/')
    
    Fehlerbehandlung:
    -----------------
    - ValueError: Wird ausgelöst, wenn die Eingabe keine gültige Zahl ist
    - Division durch Null: Wird gesondert behandelt und gibt eine Fehlermeldung aus
    """
    try:
        # Einlesen und Konvertieren der ersten Zahl aus dem Eingabefeld entry_a
        a = float(entry_a.get())
        
        # Einlesen und Konvertieren der zweiten Zahl aus dem Eingabefeld entry_b
        b = float(entry_b.get())
        
        # Überprüfung des Operators und Durchführung der entsprechenden Berechnung
        if op == '+':
            # Addition: a + b
            res = a + b
        elif op == '-':
            # Subtraktion: a - b
            res = a - b
        elif op == '*':
            # Multiplikation: a * b
            res = a * b
        elif op == '/':
            # Division: a / b
            # Sonderprüfung: Division durch Null wird verhindert
            if b != 0:
                res = a / b
            else:
                result.set("Fehler: Division durch 0")
                return
        
        # Formatierung des Ergebnisses für bessere Anzeige
        # Wenn das Ergebnis eine ganze Zahl ist, wird sie ohne Dezimalstellen angezeigt
        if res == int(res):
            result.set(f"Ergebnis: {int(res)}")
        else:
            result.set(f"Ergebnis: {res:.2f}")
        
        # Farb-Feedback basierend auf dem Ergebnis
        if res > 0:
            result_label.config(bg="#90EE90")  # Hellgrün für positive Werte
        elif res < 0:
            result_label.config(bg="#FF6B6B")  # Hellrot für negative Werte
        else:
            result_label.config(bg="#FFFFFF")  # Weiß für Null
            
    except ValueError:
        # Fehlerbehandlung für ungültige Eingaben (z.B. Text statt Zahlen)
        result.set("Fehler: Ungültige Eingabe")


# ===================================================================
# Hauptfenster erstellen und konfigurieren
# ===================================================================

# Erstellen des Hauptfensters (Root-Widget) der Tkinter-Anwendung
root = tk.Tk()

# Setzen des Fenstertitels, der in der Titelleiste angezeigt wird
root.title("Mini-Rechner")

# Setzen der Mindestgröße des Fensters für bessere Sichtbarkeit
root.geometry("600x300")

# Konfigurierung der Grid-Gewichte für responsive Gestaltung
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_rowconfigure(2, weight=2)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_columnconfigure(3, weight=1)

# ===================================================================
# Eingabefelder erstellen
# ===================================================================

# Erstellen des ersten Eingabefeldes für die erste Zahl
# font=("Arial", 16): Größere Schriftart für bessere Lesbarkeit
entry_a = tk.Entry(root, font=("Arial", 16), width=20, justify="center")

# Erstellen des zweiten Eingabefeldes für die zweite Zahl
entry_b = tk.Entry(root, font=("Arial", 16), width=20, justify="center")

# Positionierung des ersten Eingabefeldes im Grid-Layout
# sticky="ew": Das Widget dehnt sich horizontal aus
entry_a.grid(row=0, column=0, padx=15, pady=15, sticky="ew")

# Positionierung des zweiten Eingabefeldes im Grid-Layout
entry_b.grid(row=0, column=1, padx=15, pady=15, sticky="ew")

# ===================================================================
# Ergebnis-Label erstellen
# ===================================================================

# Erstellen einer StringVar-Variable zur dynamischen Anzeige des Ergebnisses
# StringVar ist eine Tkinter-Variable, die automatisch das Label aktualisiert
result = tk.StringVar()
result.set("Ergebnis: 0")

# Erstellen eines Labels zur Anzeige des Berechnungsergebnisses
# Größere Schriftart und bessere Formatierung
result_label = tk.Label(root, textvariable=result, font=("Arial", 20, "bold"), 
                        bg="#e8f4f8", relief="sunken", padx=10, pady=10)
# grid(row=1, ...): Zweite Zeile (unter den Eingabefeldern)
# columnspan=2: Das Label erstreckt sich über beide Spalten
result_label.grid(row=1, column=0, columnspan=2, padx=15, pady=15, sticky="ew")

# ===================================================================
# Operator-Buttons erstellen
# ===================================================================

# Schleife zur Erstellung der vier Operator-Buttons
# enumerate(['+', '-', '*', '/']) gibt uns sowohl den Index (i) als auch den Operator (op)
for i, op in enumerate(['+', '-', '*', '/']):
    # Erstellen eines Buttons für jeden Operator
    # text=op: Der Button zeigt den Operator als Text an
    # command=lambda o=op: calculate(o): 
    #   - Lambda-Funktion zum Aufruf von calculate() mit dem aktuellen Operator
    #   - o=op ist notwendig, um den aktuellen Wert von op zu "binden"
    #     (andernfalls würden alle Buttons nur den letzten Operator verwenden)
    # grid(row=2, column=i): Dritte Zeile, Spalte entsprechend dem Index (0-3)
    # Größere Buttons mit besserer Formatierung
    btn = tk.Button(root, text=op, command=lambda o=op: calculate(o),
                    font=("Arial", 18, "bold"), bg="#4CAF50", fg="white",
                    height=3, relief="raised", activebackground="#45a049")
    btn.grid(row=2, column=i, padx=10, pady=10, sticky="nsew")

# ===================================================================
# Hauptprogrammschleife starten
# ===================================================================

# Startet die Tkinter Event-Loop (Hauptschleife)
# Diese Schleife wartet auf Benutzerinteraktionen (Klicks, Tastatureingaben etc.)
# und hält das Fenster geöffnet, bis es vom Benutzer geschlossen wird
root.mainloop()