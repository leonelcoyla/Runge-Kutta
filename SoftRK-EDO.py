import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math

from PIL import ImageTk
from PIL import Image

class AppRungeKutta(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        self.title("EDO  Método Runge - Kutta")
        self.geometry("1150x900")

        # Menú en sentido vertical
        self.menuFrame = tk.Frame(self, bg="#2E8B57", width=180) 
        self.menuFrame.pack(side="left", fill="y")

        self.mensajeTexto = tk.Frame(self, bg="white")
        self.mensajeTexto.pack(fill="both", expand=True)

        menuOpciones = ["Presentación", "Runge-Kutta", "Ayuda", "Acerca de"]
        self.botonesMenu = []
        self.xs = []
        self.ys = []
        self.msg_label = None

        for menu in menuOpciones:
            btn = tk.Button(
                self.menuFrame,
                text=menu,
                bg="#3CB371",
                fg="white",
                font=("Ariel", 12, "bold"),
                bd=0,
                padx=10,
                pady=10,
                command=lambda n=menu: self.mostrarOpciones(n)
            )
            btn.pack(side="top", fill="x", padx=5, pady=5)
            self.botonesMenu.append(btn)

        self.mostrarOpciones("Presentación")

    def eliminarContenido(self):
        for widget in self.mensajeTexto.winfo_children():
            widget.destroy()

    def mostrarOpciones(self, menuOpciones):
        self.eliminarContenido()
        if menuOpciones == "Presentación":
            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack() 
            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack() 
            tk.Label(self.mensajeTexto, text="BIENVENIDOS A LA APLICACIÓN",
                     font=("Comic Sans MS", 18, "bold"),  fg="#00008B", bg="white").pack()
            tk.Label(self.mensajeTexto, text="Ecuación Diferencial Ordinaria\n Método Runge - Kutta",
                     font=("Arial", 14, "bold"), fg="#00008B", bg="white").pack()
            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack()
            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack()

            try:
                image = Image.open("SoftRK-EDO.png")  
                image = image.resize((500,350))
                imageRungeKutta = ImageTk.PhotoImage(image)
                imageLabel = tk.Label(self.mensajeTexto, image=imageRungeKutta, bg="white")
                imageLabel.image = imageRungeKutta
                imageLabel.pack(pady=20)
            except Exception as e:
                print(f"Error al cargar la imagen: {e}")

            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack()
            tk.Label(self.mensajeTexto, text="", font=("Arial", 12, "bold"), fg="#00008B", bg="white").pack()
            tk.Label(self.mensajeTexto, text="SoftRK-EDO v1.0", font=("Comic Sans MS", 20, "bold"),
                     fg="#00008B", bg="white").pack()

        elif menuOpciones == "Runge-Kutta":
            self.mostrarRungeKutta()

        elif menuOpciones == "Ayuda":
  
            tk.Label(self.mensajeTexto, text="\n\nPASOS PARA USAR ESTE PRODUCTO", bg="white",
                     font=("Lucida Handwriting", 14,"bold"), fg="#00008B").pack(pady=20)
            tk.Label(self.mensajeTexto, text="SoftRK-EDO v1.0:\n\n", bg="white",
                     font=("Comic Sans MS", 14,"bold"), fg="#00008B").pack(pady=20)
            tk.Label(self.mensajeTexto, text="\n1. Haz un clic en el menu Runge-Kutta"
                     f"\n2. Haz clic en la ventana de f(x,y) luego escribe la ecuación diferencial\n"
                     f"Ejemplo: x + y, y - x**2, np.cos(x).\n"
                     f"3.Haz clic en la ventana de x0 y escribe el valor inicial de x0        \n "
                     f"4.Haz clic en la ventana de y0 y escribe el valor inicial de y0        \n "
                     f"5.Haz clic en la ventana de h y escribe el valor del incremento en x\n "
                     f"6. Haz clic en la ventana de n y escribe el indice del paso actual\n",
                     bg="white",
                     font=("Arial", 14)).pack(pady=20)

        elif menuOpciones == "Acerca de":
            tk.Label(self.mensajeTexto, text="\n\n\n\nEcuaciones Diferenciales Ordinarias\nSoftRK-EDO v1.0",
                     bg="white", font=("Comic Sans MS", 14, "bold"),
                     fg="#00008B").pack(pady=(0, 10))
            # Lista de autores
            listaAutores = [
                            "\nDesarrollado por: Leonel Coyla Idme",
                            "Elqui Yeye Pari Condori",
                            "Juan Reynaldo Paredes Quispe",
                            "José Pánfilo Tito Lipa",
            ]

            # Etiqueta por autor
            for autor in listaAutores:
                tk.Label(self.mensajeTexto, text=autor, bg="white",
                         font=("Comic Sans MS", 14)).pack(pady=2)

            labelAcercade = tk.Label(self.mensajeTexto, text= "\n\nLanzamiento : agosto  2025",
                                      font=("Comic Sans MS", 14),fg="#003366",bg="white")
            labelAcercade.pack(pady=(1,10))
            labelAcercade = tk.Label(self.mensajeTexto, text= "Contacto: lcoyla@unap.edu.pe",
                                      font=("Comic Sans MSl", 14),fg="#003366",bg="white")
            labelAcercade.pack(pady=(1,10))

       
    def mostrarRungeKutta(self):
        tk.Label(self.mensajeTexto, text="Resolver EDO con Runge - Kutta  de 4° Orden",
                 font=("Arial", 16, "bold"), bg="white").pack(pady=10)

        formResolver = tk.Frame(self.mensajeTexto, bg="white")
        formResolver.pack(pady=10)

        # Ingreso de datos
        tk.Label(formResolver, text="f(x,y) =", font=("Arial", 12, "italic"),bg="white").grid(row=0, column=0, sticky="e")
        ecuacion_entry = tk.Entry(formResolver, width=20, font=("Arial", 12))
        ecuacion_entry.grid(row=0, column=1, padx=5, pady=5)
        ecuacion_entry.insert(0, "5 *x*y + math.cos(y)")

        tk.Label(formResolver, text="x0 =", font=("Arial", 12, "italic"), bg="white").grid(row=1, column=0, sticky="e")
        x0_entry = tk.Entry(formResolver, width=10)
        x0_entry.grid(row=1, column=1, padx=5,pady=5)
        x0_entry.insert(0, "1")

        tk.Label(formResolver, text="y0 =", font=("Arial", 12, "italic"), bg="white").grid(row=2, column=0, sticky="e")
        y0_entry = tk.Entry(formResolver, width=10)
        y0_entry.grid(row=2, column=1, padx=5,pady=5)
        y0_entry.insert(0, "2")

        tk.Label(formResolver, text="h =", font=("Arial", 12, "italic"), bg="white").grid(row=3, column=0, sticky="e")
        h_entry = tk.Entry(formResolver, width=10)
        h_entry.grid(row=3, column=1, padx=5,pady=5)
        h_entry.insert(0, "0.1")

        tk.Label(formResolver, text="n =", font=("Arial", 12, "italic"), bg="white").grid(row=4, column=0, sticky="e")
        n_entry = tk.Entry(formResolver, width=10)
        n_entry.grid(row=4, column=1, padx=5,pady=5)
        n_entry.insert(0, "8")

        resultadoFrame = tk.Frame(self.mensajeTexto, bg="white")
        resultadoFrame.pack(fill="both", expand=True, pady=10)

        def calcular():
            try:
                funcionCadena = ecuacion_entry.get()
                x0 = float(x0_entry.get())
                y0 = float(y0_entry.get())
                h = float(h_entry.get())
                n = int(n_entry.get())

                def funcion(x, y):
                    variablesOperacion = {
                        "x": x,
                        "y": y,
                        "np": np,
                        "math": math
                    }
                    return eval(funcionCadena, variablesOperacion)

                # Método de Runge-Kutta de 4º orden (RK4)
                self.xs = [x0]
                self.ys = [y0]
                for _ in range(n):
                    xn = self.xs[-1]
                    yn = self.ys[-1]

                    k1 = funcion(xn, yn)
                    k2 = funcion(xn + h / 2, yn + h / 2 * k1)
                    k3 = funcion(xn + h / 2, yn + h / 2 * k2)
                    k4 = funcion(xn + h, yn + h * k3)

                    ynuevo = yn + (k1 + 2 * k2 + 2 * k3 + k4) * (h / 6)
                    xnuevo = xn + h

                    self.xs.append(xnuevo)
                    self.ys.append(ynuevo)

                # Limpiar contenido anterior
                for w in resultadoFrame.winfo_children():
                    w.destroy()

                # === FRAME para la tabla ===
                tablaFrame = tk.Frame(resultadoFrame)
                tablaFrame.pack(side="top", pady=5, expand=True)

                columnas = ("i", "x", "y")

                # Contenedor de tabla + scrollbar
                tablaContenedor = tk.Frame(tablaFrame)
                tablaContenedor.pack(fill="both", expand=True)

                # Número de filas en la tabla
                tree = ttk.Treeview(tablaContenedor, columns=columnas,
                                    show="headings", height=10)

                # Scrollbar barra vertical
                scrollbar_y = tk.Scrollbar(tablaContenedor, orient="vertical", command=tree.yview)
                tree.configure(yscrollcommand=scrollbar_y.set)
                scrollbar_y.pack(side="right", fill="y")

                tree.pack(side="left")

                # Encabezado por columna
                for col in columnas:
                    tree.heading(col, text=col)

                # Ajuste de ancho de columna
                tree.column("i", width=70, anchor="center")
                tree.column("x", width=140, anchor="w")
                tree.column("y", width=210, anchor="w")

                # Estilos
                style = ttk.Style()
                style.theme_use("clam")
                style.configure("Treeview.Heading", font=("Arial", 11, "bold"),
                                background="#3CB371", foreground="white", relief="flat")
                style.configure("Treeview", background="#F5F5F5", foreground="black",
                                rowheight=25, fieldbackground="#F5F5F5")
                style.map("Treeview", background=[("selected", "#FFB347")])

                tree.tag_configure("oddrow", background="#f2f2f2")
                tree.tag_configure("evenrow", background="white")

                # Insertar datos en la tabla
                for i in range(len(self.xs)):
                    xx = self.xs[i]
                    yy = self.ys[i]
                    tag = "oddrow" if i % 2 == 0 else "evenrow"
                    valores = (i, f"{xx:.4f}", f"{yy:.10f}")
                    tree.insert("", "end", values=valores, tags=(tag,))
               
            except Exception as e:
                for w in resultadoFrame.winfo_children():
                    w.destroy()
                tk.Label(resultadoFrame, text=f"Error: {e}", fg="red", bg="white").pack()

        def graficar():
                for w in resultadoFrame.winfo_children():
                    w.destroy()
                if not self.xs or not self.ys:
                    tk.Label(resultadoFrame, text="Debe ejecutar primero 'Resolver' antes de graficar.",
                             fg="red", bg="white").pack()
                    return
    
                figura = Figure(figsize=(5, 4), dpi=100)
                eje = figura.add_subplot(111)
                eje.plot(self.xs, self.ys, marker='o', color="green", label="Runge-Kutta")
                eje.set_title("EDO método Runge-Kutta 4° orden - Solución aproximada")
                eje.set_xlabel("x")
                eje.set_ylabel("y")
                eje.grid(True, which='major', color='#B0C4DE', linestyle='--', linewidth=0.7, alpha=0.8)
                eje.legend()

                # Etiquetas sobre los puntos
                for x, y in zip(self.xs, self.ys):
                    eje.text(x, y, f"{y:10.2f}", fontsize=8, ha='right', va='bottom', color='#00008B')

                canvas = FigureCanvasTkAgg(figura, master=resultadoFrame)
                canvas.draw()
                canvas.get_tk_widget().pack(fill="both", expand=True)

        #Uso de botones
        botonesFrame = tk.Frame(formResolver, bg="white")
        botonesFrame.grid(row=5, column=1, columnspan=2, pady=8)

        tk.Button(botonesFrame, text="Resolver", command=calcular,
                  bg="#3CB371", fg="white", font=("Arial", 11, "bold")).grid(row=0, column=0,  padx=10)

        tk.Button(botonesFrame, text="Mostrar gráfico", command=graficar,
          bg="#3CB371", fg="white", font=("Arial", 11, "bold")).grid(row=0, column=1, pady=10)

def main():
    app = AppRungeKutta()
    app.mainloop()
if __name__ == "__main__":
    main()
