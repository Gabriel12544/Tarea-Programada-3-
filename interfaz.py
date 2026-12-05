"""Módulo de la interfaz gráfica: pantallas, botones y mensajes con tkinter."""
import tkinter as tk
from tkinter import ttk
from tkinter import simpledialog
from tkinter import messagebox
from tkinter import filedialog
from archivos import GestorArchivo, cargarArbol, PATH_ARBOL

ANCHO = 500
ALTO = 600
COLOR_FONDO = "#121635"


#tkinter
class InterfazArbol:
    def __init__(self):
        self.ventana=tk.Tk()
        self.ventana.title("Arbol de decisiones")
        self.ventana.geometry(f"{ANCHO}x{ALTO}")

        self.style=ttk.Style()
        self.style.theme_use("clam")

        self.style.configure("TButton", font=("Arial", 12), padding=10)
        self.style.configure("TLabel", font=("Arial", 12), padding=10)
        self.style.configure("Fondo.TFrame", background=COLOR_FONDO)
        self.style.configure("Fondo.TLabel", background=COLOR_FONDO,
                             foreground="white", font=("Arial", 16))
        self.style.configure("Titulo.TLabel", background=COLOR_FONDO,
                             foreground="white", font=("Times New Roman", 24, "bold"))
        self.style.configure("Texto.TLabel", background=COLOR_FONDO,
                             foreground="white", font=("Arial", 12))
        self.style.configure("Empezar.TButton", background="#2ecc71", foreground="white")
        self.style.map("Empezar.TButton", background=[("active", "#27ae60")])
        self.style.configure("Salir.TButton", background="#c0392b", foreground="white")
        self.style.map("Salir.TButton", background=[("active", "#a93226")])
        self.style.configure("Respuesta.TButton", background="#2c3e50", foreground="white")
        self.style.map("Respuesta.TButton", background=[("active", "#34495e")])

        self.gestor = GestorArchivo()
        self.rutaArchivo = PATH_ARBOL
        self.arbol, errorCarga = cargarArbol(self.gestor)
        self.frameActual = None
        self.mostrarPortada()
        if errorCarga != "":
            messagebox.showerror("Error al cargar", errorCarga + "\nSe usará el árbol por defecto.",
                                 parent=self.ventana)

    def iniciar(self):
        """
        Funcionalidad: Pone la ventana en marcha
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.ventana.mainloop()

    def cambiarFrame(self, frame):
        """
        Funcionalidad: Reemplaza la pantalla visible por otra
        Entrada: frame (ttk.Frame nuevo)
        Salida: Ninguna
        """
        if self.frameActual is not None:
            self.frameActual.destroy()
        self.frameActual = frame
        self.frameActual.pack(fill="both", expand=True)

    def mostrarPortada(self):
        """
        Funcionalidad: Dibuja la pantalla de inicio
        Entrada: Ninguna
        Salida: Ninguna
        """
        frame = ttk.Frame(self.ventana, style="Fondo.TFrame")

        ttk.Label(frame, text="Árbol de Decisión\nInteractivo", style="Titulo.TLabel",
                  justify="center").pack(pady=(120, 60))

        ttk.Label(frame, text="Piensa en algo y responde Sí o No.\nIntentaré adivinarlo; si fallo, me enseñas y aprendo.",
                  style="Texto.TLabel", justify="center", wraplength=ANCHO - 60).pack(pady=(0, 10))

        ttk.Button(frame, text="1) Empezar juego", style="Empezar.TButton",
                   command=self.empezarJuego).pack(pady=10, ipadx=20)

        ttk.Button(frame, text="2) Cargar árbol desde archivo", style="Respuesta.TButton",
                   command=self.cargarArchivo).pack(pady=10, ipadx=20)

        ttk.Button(frame, text="3) Salir del juego", style="Salir.TButton",
                   command=self.ventana.destroy).pack(pady=10, ipadx=20)

        self.cambiarFrame(frame)

    def empezarJuego(self):
        """
        Funcionalidad: Dibuja la pantalla del juego y muestra la primera pregunta
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.arbol.reiniciar()

        frame = ttk.Frame(self.ventana, style="Fondo.TFrame")

        self.lblTexto = ttk.Label(frame, text="", style="Fondo.TLabel",
                                  wraplength=ANCHO - 60, justify="center")
        self.lblTexto.pack(pady=(140, 50))

        frameBotones = ttk.Frame(frame, style="Fondo.TFrame")
        frameBotones.pack()

        self.btnSi = ttk.Button(frameBotones, style="Respuesta.TButton")
        self.btnSi.grid(row=0, column=0, padx=15)
        self.btnNo = ttk.Button(frameBotones, style="Respuesta.TButton")
        self.btnNo.grid(row=0, column=1, padx=15)

        ttk.Button(frame, text="Volver al menú", command=self.mostrarPortada).pack(side="bottom", pady=20)
        ttk.Button(frame, text="Reiniciar partida", command=self.reiniciarPartida).pack(side="bottom")

        self.cambiarFrame(frame)
        self.mostrarNodo()

    def mostrarNodo(self):
        """
        Funcionalidad: Muestra el nodo actual y configura los botones según sea
                       pregunta o respuesta final
        Entrada: Ninguna
        Salida: Ninguna
        """
        if self.arbol.terminado():
            self.lblTexto.config(text="¿Pensabas en: " + self.arbol.actual.texto + "?")
            self.btnSi.config(text="Sí, acertaste", command=self.acerto)
            self.btnNo.config(text="No, fallaste", command=self.fallo)
        else:
            self.lblTexto.config(text=self.arbol.actual.texto)
            self.btnSi.config(text="1. Sí", command=lambda: self.responder(True))
            self.btnNo.config(text="2. No", command=lambda: self.responder(False))

    def responder(self, esSi):
        """
        Funcionalidad: Avanza en el árbol y actualiza la pantalla
        Entrada: esSi (True para sí, False para no)
        Salida: Ninguna
        """
        self.arbol.responder(esSi)
        self.mostrarNodo()

    def cargarArchivo(self):
        """
        Funcionalidad: Deja al usuario escoger un archivo y carga el árbol; si falla,
                       muestra el error y se sigue con el árbol actual
        Entrada: Ninguna
        Salida: Ninguna
        """
        ruta = filedialog.askopenfilename(
            parent=self.ventana,
            title="Seleccionar árbol",
            filetypes=[("Árboles", "*.json *.txt"), ("Todos los archivos", "*.*")])
        if ruta == "":
            return
        try:
            self.arbol = self.gestor.cargar(ruta)
        except ValueError as error:
            messagebox.showerror("Error al cargar", str(error), parent=self.ventana)
            return
        self.rutaArchivo = ruta
        messagebox.showinfo("Árbol cargado", "El árbol se cargó correctamente.", parent=self.ventana)

    def reiniciarPartida(self):
        """
        Funcionalidad: Vuelve a la primera pregunta sin salir de la pantalla del juego
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.arbol.reiniciar()
        self.mostrarNodo()

    def acerto(self):
        """
        Funcionalidad: Avisa que se adivinó y pregunta si se quiere jugar otra partida
        Entrada: Ninguna
        Salida: Ninguna
        """
        jugarOtra = messagebox.askyesno("Resultado",
                                        "¡Gané! Adiviné lo que pensabas.\n¿Quieres jugar otra partida?",
                                        parent=self.ventana)
        self.arbol.reiniciar()
        if jugarOtra:
            self.mostrarNodo()
        else:
            self.mostrarPortada()

    def fallo(self):
        """
        Funcionalidad: Pide la respuesta correcta, la pregunta que las diferencia y si la
                       respuesta nueva es Sí o No; valida los datos, hace que el árbol
                       aprenda y guarda el árbol en el archivo
        Entrada: Ninguna
        Salida: Ninguna
        """
        nueva = simpledialog.askstring("Aprender", "¿En qué estabas pensando?", parent=self.ventana)
        if nueva is None:
            return
        nueva = nueva.strip()
        if nueva == "":
            messagebox.showwarning("Campo vacío", "La respuesta correcta no puede estar vacía.",
                                   parent=self.ventana)
            return

        pregunta = simpledialog.askstring(
            "Aprender",
            "Escribe una pregunta que diferencie '" + nueva + "' de '" + self.arbol.actual.texto + "':",
            parent=self.ventana)
        if pregunta is None:
            return
        pregunta = pregunta.strip()
        if pregunta == "":
            messagebox.showwarning("Campo vacío", "La pregunta no puede estar vacía.",
                                   parent=self.ventana)
            return

        esSi = messagebox.askyesno(
            "Aprender",
            "Para '" + nueva + "', ¿la respuesta a «" + pregunta + "» es Sí?\n"
            "(Presiona No si la respuesta es No)",
            parent=self.ventana)

        self.arbol.aprender(nueva, pregunta, esSi)

        try:
            self.gestor.guardar(self.arbol, self.rutaArchivo)
            messagebox.showinfo("Aprendido", "¡Gracias! Ya aprendí algo nuevo.", parent=self.ventana)
        except OSError:
            messagebox.showerror("Error al guardar",
                                 "Aprendí algo nuevo, pero no se pudo guardar el árbol en el archivo.",
                                 parent=self.ventana)

        self.arbol.reiniciar()
        self.mostrarNodo()
