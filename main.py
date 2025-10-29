# --- Contenedor de proyectos---
# main.py
import tkinter as tk
#from apps.conversor_temperatura import abrir_conversor
# (luego podrás importar más apps, por ejemplo otras utilidades)

def main():
    root = tk.Tk()
    root.title("Panel de Aplicaciones")
    root.geometry("400x300")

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

