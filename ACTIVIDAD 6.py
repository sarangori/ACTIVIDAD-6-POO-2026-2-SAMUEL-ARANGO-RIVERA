import tkinter as tk
from tkinter import ttk, messagebox

class Estudiante:

    def __init__(self, codigo, nombre, edad, carrera):
        self.codigo = codigo
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def convertir_a_texto(self):
        return f"{self.codigo}|{self.nombre}|{self.edad}|{self.carrera}"



class GestorEstudiantes:

    def __init__(self):
        self.archivo = "estudiantes.txt"

    def leer_todos(self):
        estudiantes = []

        try:
            with open(self.archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    datos = linea.strip().split("|")

                    if len(datos) == 4:
                        estudiante = Estudiante(
                            datos[0], datos[1], datos[2], datos[3]
                        )
                        estudiantes.append(estudiante)

        except FileNotFoundError:
            pass

        return estudiantes


    def crear(self, estudiante):
        estudiantes = self.leer_todos()

        for e in estudiantes:
            if e.codigo == estudiante.codigo:
                return False

        with open(self.archivo, "a", encoding="utf-8") as archivo:
            archivo.write(estudiante.convertir_a_texto() + "\n")

        return True


    def leer(self):
        return self.leer_todos()


    def actualizar(self, codigo, nuevo_estudiante):
        estudiantes = self.leer_todos()
        encontrado = False

        for i in range(len(estudiantes)):
            if estudiantes[i].codigo == codigo:
                estudiantes[i] = nuevo_estudiante
                encontrado = True
                break

        if encontrado:
            with open(self.archivo, "w", encoding="utf-8") as archivo:
                for estudiante in estudiantes:
                    archivo.write(
                        estudiante.convertir_a_texto() + "\n"
                    )

        return encontrado


    def eliminar(self, codigo):
        estudiantes = self.leer_todos()

        nuevos = [
            estudiante for estudiante in estudiantes
            if estudiante.codigo != codigo
        ]

        if len(nuevos) == len(estudiantes):
            return False

        with open(self.archivo, "w", encoding="utf-8") as archivo:
            for estudiante in nuevos:
                archivo.write(estudiante.convertir_a_texto() + "\n")

        return True

class InterfazEstudiantes:

    def __init__(self, ventana):
        self.ventana = ventana
        self.gestor = GestorEstudiantes()

        self.ventana.title("Sistema de estudiantes - CRUD")
        self.ventana.geometry("750x550")
        self.ventana.resizable(False, False)

        self.crear_interfaz()
        self.mostrar_estudiantes()

    def crear_interfaz(self):

        titulo = tk.Label(
            self.ventana,
            text="GESTIÓN DE ESTUDIANTES",
            font=("Arial", 18, "bold")
        )
        titulo.pack(pady=15)

        formulario = tk.Frame(self.ventana)
        formulario.pack(pady=10)


        tk.Label(formulario, text="Código:").grid(row=0, column=0, padx=10, pady=8)
        tk.Label(formulario, text="Nombre:").grid(row=1, column=0, padx=10, pady=8)
        tk.Label(formulario, text="Edad:").grid(row=2, column=0, padx=10, pady=8)
        tk.Label(formulario, text="Carrera:").grid(row=3, column=0, padx=10, pady=8)

        self.codigo = tk.Entry(formulario, width=30)
        self.nombre = tk.Entry(formulario, width=30)
        self.edad = tk.Entry(formulario, width=30)
        self.carrera = tk.Entry(formulario, width=30)

        self.codigo.grid(row=0, column=1)
        self.nombre.grid(row=1, column=1)
        self.edad.grid(row=2, column=1)
        self.carrera.grid(row=3, column=1)

        
        botones = tk.Frame(self.ventana)
        botones.pack(pady=15)

        tk.Button(
            botones, text="Create", width=12,
            command=self.crear
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            botones, text="Read", width=12,
            command=self.mostrar_estudiantes
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            botones, text="Update", width=12,
            command=self.actualizar
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            botones, text="Delete", width=12,
            command=self.eliminar
        ).grid(row=0, column=3, padx=5)

       
        self.tabla = ttk.Treeview(
            self.ventana,
            columns=("Codigo", "Nombre", "Edad", "Carrera"),
            show="headings"
        )

        self.tabla.heading("Codigo", text="Código")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Edad", text="Edad")
        self.tabla.heading("Carrera", text="Carrera")

        self.tabla.column("Codigo", width=100)
        self.tabla.column("Nombre", width=180)
        self.tabla.column("Edad", width=80)
        self.tabla.column("Carrera", width=250)

        self.tabla.pack(pady=15)

        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    def obtener_datos(self):
        codigo = self.codigo.get().strip()
        nombre = self.nombre.get().strip()
        edad = self.edad.get().strip()
        carrera = self.carrera.get().strip()

        if not codigo or not nombre or not edad or not carrera:
            messagebox.showwarning(
                "Advertencia", "Todos los campos son obligatorios"
            )
            return None

        if not edad.isdigit() or int(edad) <= 0:
            messagebox.showwarning(
                "Advertencia", "La edad debe ser un número positivo"
            )
            return None

        if any("|" in dato or "\n" in dato
               for dato in (codigo, nombre, edad, carrera)):
            messagebox.showwarning(
                "Advertencia", "No se permite utilizar | en los datos"
            )
            return None

        return Estudiante(codigo, nombre, edad, carrera)

    def limpiar(self):
        self.codigo.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.edad.delete(0, tk.END)
        self.carrera.delete(0, tk.END)
        
    def crear(self):
        estudiante = self.obtener_datos()

        if estudiante is None:
            return

        if self.gestor.crear(estudiante):
            messagebox.showinfo("Éxito", "Estudiante registrado")
            self.limpiar()
            self.mostrar_estudiantes()
        else:
            messagebox.showerror(
                "Error", "El código ya está registrado"
            )
    def mostrar_estudiantes(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        estudiantes = self.gestor.leer()

        for estudiante in estudiantes:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    estudiante.codigo,
                    estudiante.nombre,
                    estudiante.edad,
                    estudiante.carrera
                )
            )
    def seleccionar(self, evento):
        seleccionado = self.tabla.selection()

        if seleccionado:
            valores = self.tabla.item(seleccionado[0], "values")

            self.limpiar()

            self.codigo.insert(0, valores[0])
            self.nombre.insert(0, valores[1])
            self.edad.insert(0, valores[2])
            self.carrera.insert(0, valores[3])

    def actualizar(self):
        estudiante = self.obtener_datos()

        if estudiante is None:
            return

        if self.gestor.actualizar(estudiante.codigo, estudiante):
            messagebox.showinfo("Éxito", "Estudiante actualizado")
            self.limpiar()
            self.mostrar_estudiantes()
        else:
            messagebox.showerror(
                "Error", "No se encontró el código"
            )

    def eliminar(self):
        codigo = self.codigo.get().strip()

        if not codigo:
            messagebox.showwarning(
                "Advertencia", "Ingrese el código del estudiante"
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar", "¿Desea eliminar este estudiante?"
        )

        if confirmar:
            if self.gestor.eliminar(codigo):
                messagebox.showinfo("Éxito", "Estudiante eliminado")
                self.limpiar()
                self.mostrar_estudiantes()
            else:
                messagebox.showerror(
                    "Error", "No se encontró el estudiante"
                )

if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = InterfazEstudiantes(ventana)
    ventana.mainloop()
