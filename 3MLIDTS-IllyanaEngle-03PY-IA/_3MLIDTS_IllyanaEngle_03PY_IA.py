import tkinter as tk
from tkinter import messagebox, font

def actualizar_entry(entry, valor):
    entry.delete(0, tk.END)
    entry.insert(0, f"{valor:.2f}")

def calcular_temps(event=None):
    try:
        celsius_text = txtCelsius.get().strip()
        fahrenheit_text = txtFahrenheit.get().strip()
        kelvin_text = txtKelvin.get().strip()

        if calcular_temps.locked:
            return
        calcular_temps.locked = True

        # Detecta en qué campo se escribió y calcula los demás
        if event.widget == txtCelsius and celsius_text:
            ce = float(celsius_text)
            actualizar_entry(txtFahrenheit, ce * 9/5 + 32)
            actualizar_entry(txtKelvin, ce + 273.15)

        elif event.widget == txtFahrenheit and fahrenheit_text:
            fa = float(fahrenheit_text)
            ce = (fa - 32) * 5/9
            actualizar_entry(txtCelsius, ce)
            actualizar_entry(txtKelvin, ce + 273.15)

        elif event.widget == txtKelvin and kelvin_text:
            ke = float(kelvin_text)
            ce = ke - 273.15
            actualizar_entry(txtCelsius, ce)
            actualizar_entry(txtFahrenheit, ce * 9/5 + 32)

    except ValueError:
        # Opcional: mostrar advertencia solo si hay texto no numérico
        if event.widget.get().strip():
            messagebox.showwarning("Advertencia", "Ingrese un valor numérico válido")
    finally:
        calcular_temps.locked = False

calcular_temps.locked = False

def limpiar():
    for entry in (txtCelsius, txtFahrenheit, txtKelvin):
        entry.delete(0, tk.END)

# Ventana
ventana = tk.Tk()
ventana.title("Conversor de Temperaturas")
ventana.configure(bg="#f0f0f0")
ventana.resizable(False, False)

# Fuente personalizada
fuente_label = font.Font(family="Arial", size=12, weight="bold")
fuente_entry = font.Font(family="Arial", size=12)
fuente_boton = font.Font(family="Arial", size=12, weight="bold")

# Marco principal
frame = tk.Frame(ventana, bg="#f0f0f0", padx=20, pady=20)
frame.pack()

# Etiquetas y entradas
labels = ["Celsius", "Fahrenheit", "Kelvin"]
entries = []

for i, text in enumerate(labels):
    tk.Label(frame, text=text, font=fuente_label, bg="#f0f0f0").grid(row=i, column=0, sticky="w", pady=5)
    entry = tk.Entry(frame, font=fuente_entry, width=15, justify="center")
    entry.grid(row=i, column=1, pady=5)
    entry.bind("<KeyRelease>", calcular_temps)  # cálculo en tiempo real
    entries.append(entry)

txtCelsius, txtFahrenheit, txtKelvin = entries

# Botón Limpiar
btn_limpiar = tk.Button(frame, text="Limpiar", font=fuente_boton, width=12,
                        bg="#f44336", fg="white", activebackground="#d32f2f",
                        command=limpiar)
btn_limpiar.grid(row=3, column=0, columnspan=2, pady=15)

ventana.mainloop()
