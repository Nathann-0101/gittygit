# --- Contenedor de proyectos---

import tkinter as tk
from apps.celsius_fahrenheit import abrir_conversor

def main():
    root = tk.Tk()
    root.title("Panel de Aplicaciones")
    root.geometry("600x350")

    tk.Label(root, text="Selecciona una aplicación:", font=("Arial", 14)).pack(pady=10)

    # Botón para abrir el conversor
    tk.Button(root, text="Conversor de Temperatura", command=abrir_conversor).pack(pady=5)
    #proximos botones
    tk.Button(root, text="Calculadora (próximamente)", state="disabled").pack(pady=5)
    tk.Button(root, text="Bloc de notas (próximamente)", state="disabled").pack(pady=5)

    tk.Button(root, text="Salir", command=root.destroy).pack(side="bottom", pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()

