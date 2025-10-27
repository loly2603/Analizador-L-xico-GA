import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import subprocess

def analizar_codigo():
    codigo = entrada_texto.get("1.0", tk.END)
    with open("codigo.txt", "w", encoding="utf-8") as f:
        f.write(codigo)

    try:
        resultado = subprocess.run(
            ["scanner.exe"], input=codigo.encode("utf-8"),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE
        )
        salida_texto.delete("1.0", tk.END)
        salida_texto.insert(tk.END, resultado.stdout.decode("utf-8"))
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo ejecutar scanner.exe\n{e}")

def cargar_archivo():
    ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt")])
    if ruta:
        with open(ruta, "r", encoding="utf-8") as f:
            entrada_texto.delete("1.0", tk.END)
            entrada_texto.insert(tk.END, f.read())

def limpiar_todo():
    entrada_texto.delete("1.0", tk.END)
    salida_texto.delete("1.0", tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Analizador Léxico en FLEX")
ventana.geometry("800x600")
ventana.configure(bg="#e6f2ff")  # Fondo azul claro

# Estilos comunes
fuente_titulo = ("Arial", 14, "bold")
fuente_texto = ("Consolas", 11)

# Estilos individuales para cada botón
estilo_boton_base = {
    "font": ("Arial", 10, "bold"),
    "fg": "white",
    "bd": 0,
    "relief": tk.FLAT,
    "padx": 12,
    "pady": 6,
    "cursor": "hand2",
    "compound": "left"
}

estilo_boton_cargar = {**estilo_boton_base, "bg": "#28a745", "activebackground": "#218838"}
estilo_boton_analizar = {**estilo_boton_base, "bg": "#007bff", "activebackground": "#0056b3"}
estilo_boton_limpiar = {**estilo_boton_base, "bg": "#dc3545", "activebackground": "#c82333"}

# Cargar íconos
icon_cargar = ImageTk.PhotoImage(Image.open("icon_cargar.png").resize((24, 24)))
icon_analizar = ImageTk.PhotoImage(Image.open("icon_analizar.png").resize((24, 24)))
icon_limpiar = ImageTk.PhotoImage(Image.open("icon_limpiar.png").resize((24, 24)))

# Etiqueta de entrada
tk.Label(ventana, text="Código fuente:", bg="#e6f2ff", font=fuente_titulo).pack(pady=(10, 0))

# Área de entrada
entrada_texto = tk.Text(ventana, height=10, width=90, bg="#ffffff", fg="#000000", font=fuente_texto)
entrada_texto.pack(pady=5)

# Botones
frame_botones = tk.Frame(ventana, bg="#e6f2ff")
frame_botones.pack(pady=10)

boton_cargar = tk.Button(frame_botones, text=" Cargar archivo", image=icon_cargar, command=cargar_archivo, **estilo_boton_cargar)
boton_cargar.image = icon_cargar
boton_cargar.pack(side=tk.LEFT, padx=10)

boton_analizar = tk.Button(frame_botones, text=" Analizar", image=icon_analizar, command=analizar_codigo, **estilo_boton_analizar)
boton_analizar.image = icon_analizar
boton_analizar.pack(side=tk.LEFT, padx=10)

boton_limpiar = tk.Button(frame_botones, text=" Limpiar todo", image=icon_limpiar, command=limpiar_todo, **estilo_boton_limpiar)
boton_limpiar.image = icon_limpiar
boton_limpiar.pack(side=tk.LEFT, padx=10)

# Etiqueta de salida
tk.Label(ventana, text="Tokens reconocidos:", bg="#e6f2ff", font=fuente_titulo).pack(pady=(20, 0))

# Área de salida
salida_texto = tk.Text(ventana, height=12, width=90, bg="#f9f9f9", fg="#333333", font=fuente_texto)
salida_texto.pack(pady=5)

ventana.mainloop()