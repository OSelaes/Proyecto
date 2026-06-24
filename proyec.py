import tkinter as tk
from tkinter import messagebox

def calcular_promedio():

    try:

        nombre = entry_nombre.get().strip()

        # Validación del nombre
        if not nombre.replace(" ", "").isalpha():

            messagebox.showerror(
                "Error",
                "Coloca el nombre del estudiante de seguimiento"
            )
            return

        nota1 = float(entry_nota1.get())
        nota2 = float(entry_nota2.get())
        nota3 = float(entry_nota3.get())

        # Validación de notas
        if (nota1 < 0 or nota1 > 100 or
            nota2 < 0 or nota2 > 100 or
            nota3 < 0 or nota3 > 100):

            messagebox.showerror(
                "Error",
                "Las notas tienen que ser mayor a cero"
            )
            return

        promedio = (nota1 + nota2 + nota3) / 3

        if promedio >= 51:
            estado = "APROBADO"

        elif promedio >= 40:
            estado = "RECUPERACIÓN"

        else:
            estado = "REPROBADO"

        resultado = (
            f"Estudiante: {nombre}\n"
            f"Promedio: {round(promedio, 2)}\n"
            f"Estado: {estado}"
        )

        messagebox.showinfo(
            "Resultado Académico",
            resultado
        )

    except ValueError:

        messagebox.showerror(
            "Error",
            "Ingrese únicamente números válidos en las notas."
        )

# Ventana principal
ventana = tk.Tk()
ventana.title("Seguimiento Académico")
ventana.geometry("400x300")

tk.Label(ventana, text="Nombre del estudiante").pack()
entry_nombre = tk.Entry(ventana)
entry_nombre.pack()

tk.Label(ventana, text="Nota Materia 1").pack()
entry_nota1 = tk.Entry(ventana)
entry_nota1.pack()

tk.Label(ventana, text="Nota Materia 2").pack()
entry_nota2 = tk.Entry(ventana)
entry_nota2.pack()

tk.Label(ventana, text="Nota Materia 3").pack()
entry_nota3 = tk.Entry(ventana)
entry_nota3.pack()

tk.Button(
    ventana,
    text="Calcular Promedio",
    command=calcular_promedio
).pack(pady=15)

ventana.mainloop()