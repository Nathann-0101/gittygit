import tkinter as tk


def abrir_conversor():
    conv_app = tk.Toplevel()
    conv_app.title("conversor de temperatura")
    conv_app.geometry("400x250")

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

    tk.Label(conv_app, text="celsius a fahrenheit: ", font= lable_font, bg='light blue').pack(pady=5)

    celsius_entry = tk.Entry(conv_app, font=entry_font)
    celsius_entry.pack(pady=5)
    tk.Button(conv_app, text="Convertir a fahrenheit", font= button_font, 
            command=convertir_a_fahrenheit, bg='light gray').pack(pady=5)

    tk.Label(conv_app, text="fahrenheit a celsius: ", font= lable_font, bg='light blue').pack(pady=5)

    fahrenheit_entry= tk.Entry(conv_app, font=entry_font)
    fahrenheit_entry.pack(pady=5)
    tk.Button(conv_app, text="Convertir a celsius", font= button_font, 
            command=convertir_a_celsius, bg='light gray').pack(pady=5)



    result_label = tk.Label(conv_app, text= "Resultado: ", font=lable_font, bg='light blue')
    result_label.pack(pady=10)
