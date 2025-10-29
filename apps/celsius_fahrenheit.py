import tkinter as tk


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
