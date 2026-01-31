import tkinter as tk
from tkinter import ttk, messagebox

# Funciones de cálculo
def calcular_interes_compuesto():
    try:
        principal = float(entry_principal_ic.get())
        tasa_interes = float(entry_tasa_ic.get()) / 100  # Convertir a decimal
        periodos = int(entry_periodos_ic.get())
        tiempo = int(entry_tiempo_ic.get())
        monto = principal * (1 + tasa_interes / periodos) ** (periodos * tiempo)
        messagebox.showinfo("Resultado", f"Monto final con interés compuesto: {monto:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingrese valores válidos en todos los campos.")

def calcular_anualidades():
    try:
        valor_futuro = float(entry_valor_futuro_a.get())
        tasa_interes = float(entry_tasa_a.get()) / 100  # Convertir a decimal
        periodos = int(entry_periodos_a.get())
        tiempo = int(entry_tiempo_a.get())
        tasa_periodica = tasa_interes / periodos
        factor = (1 - (1 + tasa_periodica) ** (-periodos * tiempo)) / tasa_periodica
        valor_presente = valor_futuro / factor
        messagebox.showinfo("Resultado", f"Valor presente de la anualidad: {valor_presente:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingrese valores válidos en todos los campos.")

# Función para borrar los campos de entrada
def borrar_campos():
    entry_principal_ic.delete(0, tk.END)
    entry_tasa_ic.delete(0, tk.END)
    entry_periodos_ic.delete(0, tk.END)
    entry_tiempo_ic.delete(0, tk.END)
    entry_valor_futuro_a.delete(0, tk.END)
    entry_tasa_a.delete(0, tk.END)
    entry_periodos_a.delete(0, tk.END)
    entry_tiempo_a.delete(0, tk.END)

# Función para mostrar el manual de usuario
def mostrar_manual():
    manual = (
        "Manual de Usuario:\n\n"
        "Interés Compuesto:\n"
        "1. Ingrese el monto principal.\n"
        "2. Ingrese la tasa de interés anual en porcentaje.\n"
        "3. Ingrese el número de periodos por año.\n"
        "4. Ingrese el número de años.\n"
        "5. Presione 'Calcular' para obtener el monto final con interés compuesto.\n\n"
        "Anualidades:\n"
        "1. Ingrese el valor futuro deseado.\n"
        "2. Ingrese la tasa de interés anual en porcentaje.\n"
        "3. Ingrese el número de periodos por año.\n"
        "4. Ingrese el número de años.\n"
        "5. Presione 'Calcular' para obtener el valor presente de la anualidad.\n\n"
        "Borrar:\n"
        "Presione 'Borrar' para limpiar todos los campos de entrada en todas las pestañas."
    )
    messagebox.showinfo("Manual de Usuario", manual)

# Configuración de la interfaz gráfica
root = tk.Tk()
root.title("Calculadora Financiera")
root.geometry("400x600")
root.configure(bg="#2e2e2e")  # Fondo negro
root.resizable(False, False)  # Evitar que la ventana se pueda redimensionar

notebook = ttk.Notebook(root)
notebook.pack(pady=10, expand=True)

# Estilo de los cuadros de entrada
style = ttk.Style()
style.configure("TEntry", padding=5)
style.configure("TLabel", background="#2e2e2e", foreground="#ffffff", font=("Arial", 12))
style.configure("TButton", font=("Arial", 12), padding=5)

# Estilo de los botones
button_style = {
    "font": ("Arial", 12, "bold"),
    "foreground": "black",
    "background": "#ffffff",
    "borderwidth": 2,
    "relief": "solid",
    "highlightthickness": 2,
    "highlightbackground": "white"
}

# Interfaz de Interés Compuesto
frame_ic = ttk.Frame(notebook, style="TFrame")
frame_ic.pack(fill='both', expand=True)
notebook.add(frame_ic, text="Interés Compuesto")

label_principal_ic = ttk.Label(frame_ic, text="Principal (monto inicial):")
label_principal_ic.pack(pady=5)
entry_principal_ic = ttk.Entry(frame_ic)
entry_principal_ic.pack(pady=5)

label_tasa_ic = ttk.Label(frame_ic, text="Tasa de interés anual (en porcentaje):")
label_tasa_ic.pack(pady=5)
entry_tasa_ic = ttk.Entry(frame_ic)
entry_tasa_ic.pack(pady=5)

label_periodos_ic = ttk.Label(frame_ic, text="Número de periodos por año:")
label_periodos_ic.pack(pady=5)
entry_periodos_ic = ttk.Entry(frame_ic)
entry_periodos_ic.pack(pady=5)

label_tiempo_ic = ttk.Label(frame_ic, text="Número de años:")
label_tiempo_ic.pack(pady=5)
entry_tiempo_ic = ttk.Entry(frame_ic)
entry_tiempo_ic.pack(pady=5)

button_calcular_ic = tk.Button(frame_ic, text="Calcular", command=calcular_interes_compuesto, **button_style)
button_calcular_ic.pack(pady=5)

button_borrar_ic = tk.Button(frame_ic, text="Borrar", command=borrar_campos, **button_style)
button_borrar_ic.pack(pady=5)

# Interfaz de Anualidades
frame_a = ttk.Frame(notebook, style="TFrame")
frame_a.pack(fill='both', expand=True)
notebook.add(frame_a, text="Anualidades")

label_valor_futuro_a = ttk.Label(frame_a, text="Valor futuro deseado:")
label_valor_futuro_a.pack(pady=5)
entry_valor_futuro_a = ttk.Entry(frame_a)
entry_valor_futuro_a.pack(pady=5)

label_tasa_a = ttk.Label(frame_a, text="Tasa de interés anual (en porcentaje):")
label_tasa_a.pack(pady=5)
entry_tasa_a = ttk.Entry(frame_a)
entry_tasa_a.pack(pady=5)

label_periodos_a = ttk.Label(frame_a, text="Número de periodos por año:")
label_periodos_a.pack(pady=5)
entry_periodos_a = ttk.Entry(frame_a)
entry_periodos_a.pack(pady=5)

label_tiempo_a = ttk.Label(frame_a, text="Número de años:")
label_tiempo_a.pack(pady=5)
entry_tiempo_a = ttk.Entry(frame_a)
entry_tiempo_a.pack(pady=5)

button_calcular_a = tk.Button(frame_a, text="Calcular", command=calcular_anualidades, **button_style)
button_calcular_a.pack(pady=5)

button_borrar_a = tk.Button(frame_a, text="Borrar", command=borrar_campos, **button_style)
button_borrar_a.pack(pady=5)


# Botón para mostrar el manual de usuario
button_manual = tk.Button(root, text="Manual de Usuario", command=mostrar_manual, **button_style)
button_manual.pack(pady=10)

root.mainloop()
