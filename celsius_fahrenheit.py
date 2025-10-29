import tkinter as tk

# --- Contenedor de proyectos---
# main.py
import tkinter as tk
from apps.conversor_temperatura import abrir_conversor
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



def abrir_conversor():
    conv_window = tk.Toplevel()
    conv_window.title("conversor de temperatura")
    conv_window("300x200")


def convertir_a_fahrenheit():
    celsius = float(celsius_entry.get())
    fahrenheit = round(celsius * 9 / 5 + 32, 1)
    result_label.config(text=f"{fahrenheit} Fahrenheit")


def convertir_a_celsius():
    fahrenheit = float(fahrenheit_entry.get())
    celsius = round((fahrenheit - 32) * 5 / 9, 1)
    result_label.config(text=f"{celsius} Celsius")


#app = tk.Tk()
#app.title("Convertidor de Temperatura")
#app.geometry("400x300")
#app.configure(bg='lightblue')


lable_font = ('verdana', 10, 'bold')
entry_font = ('verdana', 12)
button_font = ('verdana', 10, 'bold')

tk.Label(app, text="celsius a fahrenheit: ", font= lable_font, bg='light blue').pack(pady=5)

celsius_entry = tk.Entry(app, font=entry_font)
celsius_entry.pack(pady=5)
tk.Button(app, text="Convertir a fahrenheit", font= button_font, 
          command=convertir_a_fahrenheit, bg='light gray').pack(pady=5)

tk.Label(app, text="fahrenheit a celsius: ", font= lable_font, bg='light blue').pack(pady=5)

fahrenheit_entry= tk.Entry(app, font=entry_font)
fahrenheit_entry.pack(pady=5)
tk.Button(app, text="Convertir a celsius", font= button_font, 
          command=convertir_a_celsius, bg='light gray').pack(pady=5)



result_label = tk.Label(app, text= "Resultado: ", font=lable_font, bg='light blue')
result_label.pack(pady=10)




app.mainloop()
