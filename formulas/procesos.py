import tkinter as tk 
from tkinter import font, messagebox, simpledialog
import math
import matplotlib.pyplot as plt
import util.util_ventana as util_ventana
from configuracion.diseño import *

"""
    En esta parte del código importamos las librerías que necesitábamos 
    para el proyecto. Usamos Tkinter para crear la interfaz gráfica y 
    hacerla interactiva,math y matplotlib para los cálculos y las gráficas, 
    y además incluimos algunos módulos propios (util_ventana y diseño) donde 
    guardamos funciones y estilos que usamos en toda la calculadora
    """

class Complejo:
    def __init__(self, real=0, imag=0):
        self.real = real
        self.imag = imag
        """ 
        En esta parte creamos la clase Complejo para representar
        números complejos dentro del programa. le pusimos dos 
        atributos, real e imag, que guardan la parte
        real e imaginaria del número
        """
    def __str__(self):
        # Formato mejorado para evitar +-
        if self.imag >= 0:
            return f"{self.real:.4f} + {self.imag:.4f}i"
        else:
            return f"{self.real:.4f} - {abs(self.imag):.4f}i"
        """
        definimos cómo se va a mostrar un número complejo cuando lo imprimimos.
        Hicimos que muestre la parte real y la imaginaria con cuatro
        decimales, y que use el signo “+” o “–” según corresponda. 
        así logramos que los resultados se vean más claros y con un formato 
        ordenado al mostrarlos en pantalla
        """

    def a_polar(self):
        """Convierte a forma polar (r, theta)"""
        r = math.sqrt(self.real**2 + self.imag**2)
        theta = math.atan2(self.imag, self.real)
        """creamos una función para convertir un número complejo a su forma polar.
        Calculamos el valor de r (la magnitud) con el teorema de Pitágoras y el 
        ángulo θ usando atan2, que nos da la dirección 
        correcta según el signo de cada parte
        """

        # ÁNGULO: Normalizar ángulo a positivo [0, 2pi]
        if theta < 0:
            theta += 2 * math.pi
            
        return (r, theta)
    
    @staticmethod
    def desde_polar(r, theta):
        """Crea un complejo desde coordenadas polares"""
        real = r * math.cos(theta)
        imag = r * math.sin(theta)
        return Complejo(real, imag)
        """
        usamos las fórmulas básicas para pasar de coordenadas polares a 
        rectangulares: multiplicamos el radio r por el coseno y el seno
        del ángulo θ para obtener la parte real e imaginaria
        """

# Operaciones con números complejos (implementadas manualmente)
def suma_complejos(a, b):
    return Complejo(a.real + b.real, a.imag + b.imag)

    """
    Lo que hacemos es sumar por separado las partes reales y las
    imaginarias, y luego devolver un nuevo objeto Complejo con ese 
    resultado
    """

def resta_complejos(a, b):
    return Complejo(a.real - b.real, a.imag - b.imag)

    """
    Restamos las partes reales y las imaginarias por separado y 
    devolvemos un nuevo Complejo con el resultado
    """

def multiplicacion_complejos(a, b):
    real = a.real * b.real - a.imag * b.imag
    imag = a.real * b.imag + a.imag * b.real
    return Complejo(real, imag)

    """
    Aplicamos la fórmula matemática clásica, la parte real 
    es a.real * b.real - a.imag * b.imag y la imaginaria
    es a.real * b.imag + a.imag * b.real
    """

def division_complejos(a, b):
    denominador = b.real**2 + b.imag**2
    if abs(denominador) < 1e-10:
        raise ValueError("División por cero")
    real = (a.real * b.real + a.imag * b.imag) / denominador
    imag = (a.imag * b.real - a.real * b.imag) / denominador
    return Complejo(real, imag)

    """
    Calculamos primero el denominador como la suma de los cuadrados
    de la parte real e imaginaria del divis0r y verificamos que no 
    sea cero para evitar errores. luego aplicamos la fórmula estándar para obtener 
    la parte real e imaginaria del resultado y devolvemos un nuevo Complejo
    """

def potencia_compleja(z, n):
    r, theta = z.a_polar()
    r_potencia = r ** n
    theta_potencia = n * theta
    return Complejo.desde_polar(r_potencia, theta_potencia)
    """
    Definimos cómo elevar un número complejo a una potencia entera.
    Primero convertimos el número a su forma polar para trabajar más
    fácilmente con la magnitud y el ángulo, luego elevamos la magnitud
    r a la potencia n y multiplicamos el ángulo θ por n
    """
def raiz_cuadrada_compleja(z):
    r, theta = z.a_polar()
    r_raiz = math.sqrt(r)
    theta_raiz = theta / 2
    return Complejo.desde_polar(r_raiz, theta_raiz)

    """
    Convertimos el número a su forma polar, tomamos la raíz cuadrada de
    la magnitud r y dividimos el ángulo θ entre 2. Luego usamos desde_polar
    para regresar a la forma binomica
    """

def raiz_n_esima_compleja(z, n):
    r, theta = z.a_polar()
    r_raiz = r ** (1/n)
    raices = []

    """
    Calculamos todas las raíces n-ésimas de un número complejo.
    Primero convertimos el número a forma polar, porque en esta forma es
    mucho más sencillo trabajar con raíces, calculamos la magnitud de
    la raíz como r^1/n y preparamos una lista para guardar todas las soluciones
    """   

    for k in range(n):
        theta_raiz = (theta + 2 * math.pi * k) / n
        raiz = Complejo.desde_polar(r_raiz, theta_raiz)
        raices.append(raiz)
    return raices

    """
    Calculamos cada una de las n raíces del número complejo, para cada k 
    usamos la fórmula θk​= (θ+2πk/n) que nos da el ángulo correcto de cada
    raíz en el plano . Luego creamos el número complejo correspondiente con desde_polar 
    y lo agregamos a la lista de resultados.
    """   

class FormularioCalculadora(tk.Tk):
    def __init__(self):
        super().__init__()
        self.dark_theme = True
        self.numero_A = None
        self.numero_B = None
        
        self.config_window()
        self.construir_widgets()
        self.construir_widget_toggle()
        
        # Inicializar las variables correctamente
        self.actualizar_A()
        self.actualizar_B()

        """
        Creamos la clase FormularioCalculadora que será nuestra ventana 
        principal de la calculadora, hicimos que herede de tk.Tk para 
        aprovechar todas las funcionalidades de Tkinter, en el __init__ 
        inicializamos algunas variables, como si está activado el tema
        oscuro y los números que el usuario ingresará luego llamamos
        a funciones para configurar la ventana y construir los botones,
        entradas de texto, etc
        """

    def construir_widget_toggle(self):
        font_awesome = font.Font(family='FontAwesome', size=12)
        self.theme_button = tk.Button(self, text="Modo Oscuro \uf186", width=13, font=font_awesome,  
                                     bd=0, borderwidth=0, highlightthickness=0, relief=tk.FLAT, 
                                     command=self.toggle_theme, bg=COLOR_BOTONES_ESPECIALES_DARK,
                                     fg=COLOR_DE_TEXTO_DARK)
        self.theme_button.grid(row=0, column=0, columnspan=2, pady=5, padx=5, sticky="nw")

        """
        Creamos el botón para cambiar entre modo oscuro y claro.
        Usamos la fuente FontAwesome para agregar un ícono al botón y le dimos
        un estilo plano y moderno, sin bordes ni relieve, le asignamos colores 
        y tamaño según el tema oscuro, y lo conectamos a la función 
        toggle_theme para que cambie el estilo de la calculadora cuando el usuario 
        lo presione.Finalmente lo colocamos en la ventana usando grid, definiendo
        su posición y márgenes para que se vea bien y sea fácil de usar
        """

    def toggle_theme(self):
        if self.dark_theme:
            self.configure(bg=COLOR_DE_FONDO_LIGHT)

            """
            cambiamos el fondo de la ventana al color del tema claro, y después 
            actualizaríamos los botones y textos para que se vean bien con este 
            estilo
            """
            # Actualizar secciones y textos
            self.seccion_A.configure(bg=COLOR_SECCION_LIGHT)
            self.seccion_B.configure(bg=COLOR_SECCION_LIGHT)
            self.seccion_resultado.configure(bg=COLOR_SECCION_LIGHT)

            """
            Se actualiza el color de las secciones cuando cambiamos de tema.
            en cada sección, como la de los números A y B y la del resultado, se pone
            con el color del tema claro para que todo se vea consistente
            """
            # Actualizan etiquetas
            for widget in [self.label_A, self.label_B, self.label_resultado, 
                           self.label_forma_A, self.label_forma_B]:
                widget.configure(bg=COLOR_SECCION_LIGHT, fg=COLOR_DE_TEXTO_LIGHT)

                """
                Actualizamos el color de las secciones cuando cambiamos de tema.
                Cada sección, como la de los números A y B y la del resultado, se pone
                con el color del tema claro para que todo se vea consistente
                """
            # Actualizar entradas de texto
            self.entry_A_bin.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_CAJA_TEXTO_LIGHT)
            self.entry_A_polar.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_CAJA_TEXTO_LIGHT)
            self.entry_B_bin.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_CAJA_TEXTO_LIGHT)
            self.entry_B_polar.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_CAJA_TEXTO_LIGHT)
            self.entry_resultado.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_DE_TEXTO_LIGHT)

            """
            Se cambia el color de las cajas de texto cuando activamos el tema claro
            cada entrada, tanto las de los números A y B como las del resultado, 
            se actualiza para que el fondo y el texto se vean bien con el tema nuevo
            """
             # Actualizar botón de tema
            self.theme_button.configure(text="\uf185 Modo Claro", bg=COLOR_BOTONES_ESPECIALES_LIGHT, fg=COLOR_DE_TEXTO_LIGHT)
            # Actualizar botones de operaciones
            self.actualizar_colores_botones(COLOR_BOTONES_LIGHT, COLOR_DE_TEXTO_LIGHT, COLOR_DE_TEXTO_LIGHT)
        else:
            self.configure(bg=COLOR_DE_FONDO_DARK)
            # Actualiza secciones
            self.seccion_A.configure(bg=COLOR_SECCION_DARK)
            self.seccion_B.configure(bg=COLOR_SECCION_DARK)
            self.seccion_resultado.configure(bg=COLOR_SECCION_DARK)

            """Actualizamos las secciones al modo oscuro, cambiando sus fondos"""
            # Actualizar etiquetas

            for widget in [self.label_A, self.label_B, self.label_resultado, 
                           self.label_forma_A, self.label_forma_B]:
                widget.configure(bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)

                """
                Cambiamos las etiquetas al tema oscuro, ajustando fondo y color de texto
                para que se vean bien y legibles
                """
                # Actualizar entradas

            self.entry_A_bin.configure(fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
            self.entry_A_polar.configure(fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
            self.entry_B_bin.configure(fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
            self.entry_B_polar.configure(fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
            self.entry_resultado.configure(fg=COLOR_DE_TEXTO_LIGHT, bg=COLOR_BOTONES_ESPECIALES_DARK)
 
            """
             Actualizamos las cajas de texto al tema oscuro, cambiando fondo y color 
             de letra para que todo se vea bien y legible, la del resultado la dejamos 
             con un color especial para que destaque un poco del resto
            """
            # Actualizar botón del tema
            self.theme_button.configure(text="Modo Oscuro \uf186", bg=COLOR_BOTONES_ESPECIALES_DARK, fg=COLOR_DE_TEXTO_LIGHT)
            # Actualizar botones de operaciones         
            self.actualizar_colores_botones(COLOR_BOTONES_DARK, COLOR_BOTONES_ESPECIALES_DARK, COLOR_BOTONES_ESPECIALES_DARK)
        
        self.dark_theme = not self.dark_theme
        """
        Cambiamos los colores de los botones de operaciones según el tema y, al final, 
        invertimos la variable dark_theme para que el programa sepa qué tema está activo ahora
        """
    def actualizar_colores_botones(self, color_normal, color_especial, color_texto):
        """Actualiza los colores de todos los botones de operaciones"""
        for widget in self.winfo_children():
            if isinstance(widget, tk.Button) and widget not in [self.theme_button]:
                if widget['text'] in ['+', '-', '*', '/', 'x²', '√', 'xⁿ', 'Raíz n']:
                    widget.configure(bg=color_especial, fg=color_texto)
                else:
                    widget.configure(bg=color_normal, fg=color_texto)

    def config_window(self):
        self.title('Calculadora de Números Complejos')
        self.configure(bg=COLOR_DE_FONDO_DARK)
        self.attributes('-alpha', 0.96)
        w, h = 550, 720 # Aumenté un poco la altura
        util_ventana.centrar_ventana(self, w, h)

        """
        de momento solo actualizamos los diferentes colores, dependiendo
        del modo que el usuario eliga
        """
        
        # Configurar grid para que sea responsive

        for i in range(10):
            self.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)

        """
        Se usa los bucles for i in range(10) y for i in range(4) para configurar
        el grid de la ventana, con self.grid_rowconfigure(i, weight=1) y self.grid_columnconfigure(i, weight=1) 
        logramos que todas las filas y columnas se ajusten al tamaño de la ventana
        de manera uniforme, haciendo que la interfaz sea responsive y se vea bien
        """

    def construir_widgets(self):
        # Sección para el Número A
        self.seccion_A = tk.Frame(self, bg=COLOR_SECCION_DARK, bd=1, relief=tk.RAISED)
        self.seccion_A.grid(row=1, column=0, columnspan=4, padx=10, pady=5, sticky="nsew")
        
        self.label_A = tk.Label(self.seccion_A, text="Número A", font=('Arial', 12, 'bold'), 
                               bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_A.grid(row=0, column=0, columnspan=4, pady=5)
        
        self.label_forma_A = tk.Label(self.seccion_A, text="Forma Binómica (a+bi):", 
                                     font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_forma_A.grid(row=1, column=0, padx=5, pady=2, sticky="w")
        
        self.entry_A_bin = tk.Entry(self.seccion_A, width=20, font=('Arial', 12),
                                   fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
        self.entry_A_bin.grid(row=1, column=1, columnspan=3, padx=5, pady=2, sticky="ew")
        self.entry_A_bin.insert(0, "3+4i")  
        
        """
        Se armam toda la parte del numero A, que es donde el usuario mete el primer numero complejo.
        primero creamos el frame (self.seccion_A) que basicamente sirve como el recuadro que contiene
        todo, le pusimos un borde y un pequeño relieve para que se note separado del resto de la interfaz.
        despues agregamos la etiqueta principal self.label_A con el texto “numero A” y una fuente un poco 
        mas grande para que se destaque, tambien pusimos otra etiqueta self.label_forma_A que dice “forma binomica (a+bi)” para que el usuario 
        sepa como tiene que escribir el numero luego hicimos la caja de texto 
        self.entry_A_bin, donde se escribe el numero, con colores acordes al tema oscuro.
        por ultimo le metimos un valor por defecto con self.entry_A_bin.insert(0, "3+4i") 
        asi el usuario ve el formato desde el inicio
        """

        self.label_forma_A_polar = tk.Label(self.seccion_A, text="Forma Polar (r,θ):", 
                                           font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_forma_A_polar.grid(row=2, column=0, padx=5, pady=2, sticky="w")
        
        self.entry_A_polar = tk.Entry(self.seccion_A, width=20, font=('Arial', 12),
                                     fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
        self.entry_A_polar.grid(row=2, column=1, columnspan=3, padx=5, pady=2, sticky="ew")
        """
        Se agrega la parte para mostrar la forma polar del número A.
        creamos la etiqueta self.label_forma_A_polar con el texto “Forma Polar (r,θ):”
        y al lado la caja de texto self.entry_A_polar, donde se puede escribir o mostrar el valor.
        le dimos los mismos colores y estilo que al resto de la sección
        """
        # Si se escribe en Binaria, limpia Polar
        self.entry_A_bin.bind('<KeyRelease>', lambda e: self.entry_A_polar.delete(0, tk.END))
        # Si escribes en Polar, limpia Binaria
        self.entry_A_polar.bind('<KeyRelease>', lambda e: self.entry_A_bin.delete(0, tk.END))
        
        btn_actualizar_A = tk.Button(self.seccion_A, text="Actualizar A", font=('Arial', 10),
                                    command=self.actualizar_A, bg=COLOR_BOTONES_ESPECIALES_DARK, 
                                    fg=COLOR_DE_TEXTO_DARK)
        btn_actualizar_A.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        
        btn_limpiar_A = tk.Button(self.seccion_A, text="Limpiar A", font=('Arial', 10),
                                 command=self.limpiar_A, bg=COLOR_BOTONES_DARK, fg=COLOR_DE_TEXTO_DARK)
        btn_limpiar_A.grid(row=3, column=2, columnspan=2, padx=5, pady=5, sticky="ew")
        
        """
        Usamos tk.Button para crear dos botones dentro de self.seccion_A.
        el primero, btn_actualizar_A, tiene el texto "Actualizar A" y usamos command=self.actualizar_A
        para que al presionarlo se actualicen los valores del número A. 
        Le dimos bg=COLOR_BOTONES_ESPECIALES_DARK y fg=COLOR_DE_TEXTO_DARK para que destaque del resto.
        el segundo, btn_limpiar_A, tiene command=self.limpiar_A 
        para vaciar los campos de A y lo diferenciamos con bg=COLOR_BOTONES_DARK 
        ambos los colocamos con .grid(row=3, column=..., sticky="ew") 
        para alinearlos en la misma fila y que ocupen todo 
        el ancho disponible
        """

        # Sección para el Número B
        self.seccion_B = tk.Frame(self, bg=COLOR_SECCION_DARK, bd=1, relief=tk.RAISED)
        self.seccion_B.grid(row=2, column=0, columnspan=4, padx=10, pady=5, sticky="nsew")
        
        self.label_B = tk.Label(self.seccion_B, text="Número B", font=('Arial', 12, 'bold'), 
                               bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_B.grid(row=0, column=0, columnspan=4, pady=5)
        
        self.label_forma_B = tk.Label(self.seccion_B, text="Forma Binómica (a+bi):", 
                                     font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_forma_B.grid(row=1, column=0, padx=5, pady=2, sticky="w")
        
        self.entry_B_bin = tk.Entry(self.seccion_B, width=20, font=('Arial', 12),
                                   fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
        self.entry_B_bin.grid(row=1, column=1, columnspan=3, padx=5, pady=2, sticky="ew")
        self.entry_B_bin.insert(0, "1-2i")  
        
        self.label_forma_B_polar = tk.Label(self.seccion_B, text="Forma Polar (r,θ):", 
                                           font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_forma_B_polar.grid(row=2, column=0, padx=5, pady=2, sticky="w")
        
        self.entry_B_polar = tk.Entry(self.seccion_B, width=20, font=('Arial', 12),
                                     fg=COLOR_DE_TEXTO_DARK, bg=COLOR_CAJA_TEXTO_DARK)
        self.entry_B_polar.grid(row=2, column=1, columnspan=3, padx=5, pady=2, sticky="ew")
        
        self.entry_B_bin.bind('<KeyRelease>', lambda e: self.entry_B_polar.delete(0, tk.END))
        self.entry_B_polar.bind('<KeyRelease>', lambda e: self.entry_B_bin.delete(0, tk.END))
        
        """
        Se creó un Frame llamado self.seccion_B usando tk.Frame para agrupar todos los 
        widgets relacionados con el número B. Se utilizó el método grid con row=2, 
        column=0, columnspan=4, sticky="nsew" para que el frame ocupe toda la fila y se 
        adapte al tamaño de la ventana, lo que permite organizar los elementos de forma 
        clara y ordenada, dentro del frame, se agregó un Label self.label_B con el texto 
        "Número B", usando fuente en negrita y los colores definidos por las constantes. 
        Esto sirve para identificar visualmente la sección principal. Se configuró columnspan=4 
        para centrar la etiqueta sobre todo el ancho del frame, para la forma binómica, se 
        incluyó un label self.label_forma_B que indica "Forma Binómica (a+bi)" y se posicionó a 
        la izquierda con sticky="w" para que quede alineado. Justo al lado se colocó un Entry 
        self.entry_B_bin, que permite al usuario ingresar el número B en forma binómica, se le 
        dio un ancho de 20, fuente más grande y colores específicos para mantener consistencia 
        visual. Además, se usó columnspan=3 y sticky="ew" para que el campo de entrada se estire
        horizontalmente, ocupando varias columnas. Se insertó un valor de ejemplo "1-2i" para guiar 
        al usuario, de manera similar, para la forma polar, se creó un label self.label_forma_B_polar 
        con el texto "Forma Polar (r,θ)" y un entry self.entry_B_polar. Se aplicaron los mismos estilos 
        y configuración de grid que en la forma binómica para mantener consistencia y facilitar 
        la interacción, se insertó el ejemplo "(2.236, -1.107)" como guía visual
        """
        # Botones para el Número B
        btn_actualizar_B = tk.Button(self.seccion_B, text="Actualizar B", font=('Arial', 10),
                                    command=self.actualizar_B, bg=COLOR_BOTONES_ESPECIALES_DARK, 
                                    fg=COLOR_DE_TEXTO_DARK)
        btn_actualizar_B.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        
        btn_limpiar_B = tk.Button(self.seccion_B, text="Limpiar B", font=('Arial', 10),
                                 command=self.limpiar_B, bg=COLOR_BOTONES_DARK, fg=COLOR_DE_TEXTO_DARK)
        btn_limpiar_B.grid(row=3, column=2, columnspan=2, padx=5, pady=5, sticky="ew")
        
        """
        El Button btn_actualizar_B usa command=self.actualizar_B para actualizar los valores del número B cuando se 
        resiona; se coloca con grid usando columnspan=2 y sticky="ew" para que se expanda horizontalmente,
        el Button btn_limpiar_B usa command=self.limpiar_B para vaciar los campos de entrada; también se organiza 
        con grid, columnspan=2 y sticky="ew" para mantener la misma alineación y tamaño que el botón de actualizar
        """

        # Sección de Operaciones
        frame_operaciones = tk.Frame(self, bg=COLOR_DE_FONDO_DARK)
        frame_operaciones.grid(row=3, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        
        operaciones_binarias = [
            ['+', 'Suma'], ['-', 'Resta'], ['*', 'Multiplicación'], ['/', 'División']
        ]
        
        for i, (op, texto) in enumerate(operaciones_binarias):
            btn = tk.Button(frame_operaciones, text=f"{texto}\nA {op} B", 
                           font=('Arial', 10, 'bold'), height=2,
                           command=lambda o=op: self.operacion_binaria(o),
                           bg=COLOR_BOTONES_ESPECIALES_DARK, fg=COLOR_DE_TEXTO_DARK)
            btn.grid(row=0, column=i, padx=2, pady=2, sticky="nsew")
            frame_operaciones.grid_columnconfigure(i, weight=1)
            """
            Con un bucle for, se recorre esta lista y se crea un Button por cada operación,
            usando command=lambda o=op: self.operacion_binaria(o) para pasar el operador 
            correspondiente a la función que realiza la operación, cada botón se posiciona 
            con grid, se ajusta su tamaño con sticky="nsew" y se usa 
            frame_operaciones.grid_columnconfigure(i, weight=1) para que todos los botones 
            se expandan de manera uniforme, asegurando que la interfaz sea clara y accesible
            """
        operaciones_unarias = [
            ['x²', 'Potencia 2'], ['xⁿ', 'Potencia n'], ['√', 'Raíz cuadrada'], ['Raíz n', 'Raíz n-ésima']
        ]
        
        for i, (op, texto) in enumerate(operaciones_unarias):
            if op == 'x²': cmd = lambda: self.calcular_potencia(2)
            elif op == 'xⁿ': cmd = self.pedir_exponente
            elif op == '√': cmd = self.calcular_raiz_cuadrada
            else: cmd = self.pedir_indice_raiz
                
            btn = tk.Button(frame_operaciones, text=f"{texto}\n{op}", 
                           font=('Arial', 10, 'bold'), height=2, command=cmd,
                           bg=COLOR_BOTONES_ESPECIALES_DARK, fg=COLOR_DE_TEXTO_DARK)
            btn.grid(row=1, column=i, padx=2, pady=2, sticky="nsew")
            frame_operaciones.grid_columnconfigure(i, weight=1)
        
            """
            Se define la lista operaciones_unarias con el símbolo y el nombre de cada operación
            'x²', 'xⁿ', '√' y 'Raíz n'. Luego, usando un bucle for, se asigna la función 
            correspondiente a cada botón: x² llama a calcular_potencia(2), xⁿ a pedir_exponente,
            √ a calcular_raiz_cuadrada y 'Raíz n' a pedir_indice_raiz cada botón se crea con tk.Button, 
            se posiciona con grid, se ajusta con sticky="nsew" y frame_operaciones.grid_columnconfigure(i, weight=1) 
            asegura que todos los botones tengan el mismo ancho y se vean uniformes. Esto permite que la interfaz sea 
            intuitiva y funcional para operaciones que solo usan A
            """

        # Sección de Resultado
        self.seccion_resultado = tk.Frame(self, bg=COLOR_SECCION_DARK, bd=1, relief=tk.RAISED)
        self.seccion_resultado.grid(row=4, column=0, columnspan=4, padx=10, pady=5, sticky="nsew")
        
        self.label_resultado = tk.Label(self.seccion_resultado, text="Resultado", 
                                       font=('Arial', 12, 'bold'), 
                                       bg=COLOR_SECCION_DARK, fg=COLOR_BOTONES_ESPECIALES_DARK)
        self.label_resultado.grid(row=0, column=0, columnspan=4, pady=5)
        
        self.label_resultado_bin = tk.Label(self.seccion_resultado, text="Forma Binómica:", 
                                           font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_BOTONES_ESPECIALES_DARK)
        self.label_resultado_bin.grid(row=1, column=0, padx=5, pady=2, sticky="w")
        
        self.entry_resultado = tk.Entry(self.seccion_resultado, width=30, font=('Arial', 12),
                                       fg=COLOR_BOTONES_ESPECIALES_DARK, bg=COLOR_CAJA_TEXTO_DARK, state='readonly')
        self.entry_resultado.grid(row=1, column=1, columnspan=3, padx=5, pady=2, sticky="ew")
        
        self.label_resultado_polar = tk.Label(self.seccion_resultado, text="Forma Polar:", 
                                             font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_resultado_polar.grid(row=2, column=0, padx=5, pady=2, sticky="w")
        
        self.label_polar_valor = tk.Label(self.seccion_resultado, text="(r, θ) = (0, 0)", 
                                         font=('Arial', 10), bg=COLOR_SECCION_DARK, fg=COLOR_DE_TEXTO_DARK)
        self.label_polar_valor.grid(row=2, column=1, columnspan=3, padx=5, pady=2, sticky="w")
        
        """
        Se crea la sección de Resultado usando un tk.Frame (self.seccion_resultado) para mostrar los resultados de las operaciones
        Dentro de esta sección, se usan tk.Label para indicar “Resultado”, “Forma Binómica” y “Forma Polar”, 
        y un tk.Entry de solo lectura (state='readonly') para mostrar la forma binómica calculada.
        El valor de la forma polar se muestra con otro tk.Label (self.label_polar_valor) que inicialmente se inicia en (0, 0). 
        Se usa grid para organizar los elementos en filas y columnas, y se configuran columnspan y sticky="ew".
        """
        # Botones para el resultado y la gráfica
        btn_graficar = tk.Button(self.seccion_resultado, text="Graficar Resultado", 
                                font=('Arial', 10), command=self.graficar_resultado,
                                bg=COLOR_BOTONES_ESPECIALES_DARK, fg=COLOR_DE_TEXTO_DARK)
        btn_graficar.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        
        btn_limpiar_resultado = tk.Button(self.seccion_resultado, text="Limpiar Resultado", 
                                         font=('Arial', 10), command=self.limpiar_resultado,
                                         bg=COLOR_BOTONES_DARK, fg=COLOR_DE_TEXTO_DARK)
        btn_limpiar_resultado.grid(row=3, column=2, columnspan=2, padx=5, pady=5, sticky="ew")

        

    def parsear_binomica(self, texto):
        """Convierte texto en forma binómica a un número complejo"""
        texto = texto.replace(' ', '')
        if 'i' not in texto:
            # Es un número real
            return Complejo(float(texto), 0)
        """
        Botones para el resultado se usan dos tk button dentro de self.seccion_resultado
        btn_graficar llama a self.graficar_resultado para mostrar graficamente el resultado
        btn_limpiar_resultado llama a self.limpiar_resultado para reiniciar los campos de resultado
        ambos usan grid con columnspan y sticky="ew" para ocupar varias columnas y expandirse horizontalmente
        y se configuran colores y fuente con bg fg y font para mantener consistencia visual con la interfaz
        """
         # Es un número complejo
        if '+' in texto:
            if texto.startswith('+'):
                # Solo parte imaginaria positiva
                imag_str = texto[1:].replace('i', '')
                imag = float(imag_str) if imag_str != '' else 1.0
                return Complejo(0, imag)
            partes = texto.split('+')
            real = float(partes[0])
            imag_str = partes[1].replace('i', '')
            imag = float(imag_str) if imag_str != '' else 1.0
        elif '-' in texto[1:]: 
            # Buscar '-' que no sea el primero
            idx = texto[1:].find('-') + 1
            real = float(texto[:idx])
            imag_str = texto[idx+1:].replace('i', '')
            imag = -float(imag_str) if imag_str != '' else -1.0
        else:
            # Solo parte imaginaria
            imag_str = texto.replace('i', '')
            if imag_str == '': return Complejo(0, 1)
            elif imag_str == '-': return Complejo(0, -1)
            else: return Complejo(0, float(imag_str))
        return Complejo(real, imag)
        """
        Convierte un texto que representa un numero complejo en un objeto Complejo
        si el texto tiene + se separa la parte real y la imaginaria
        si empieza con + significa que solo tiene parte imaginaria positiva
        si tiene un - en medio se toma como parte imaginaria negativa
        si no tiene + ni - se considera solo parte imaginaria
        se usa float para pasar de texto a numero y Complejo(real, imag) para devolver el resultado
        """
    def parsear_polar(self, texto):
        """Convierte texto en forma polar a un número complejo"""
        texto = texto.replace('(', '').replace(')', '').replace(' ', '')
        partes = texto.split(',')
        if len(partes) == 2:
            r = float(partes[0])
            theta = float(partes[1])
            return Complejo.desde_polar(r, theta)
        else:
            raise ValueError("Formato polar incorrecto. Use: (r,theta)")

            """
            Convierte un texto que representa un numero en forma polar a un objeto Complejo
            quita los parentesis y espacios y separa por coma
            usa float para convertir r y theta a numeros
            llama a Complejo.desde_polar(r, theta) para crear el numero complejo
            si no hay exactamente dos valores lanza un error indicando formato incorrecto
            """

    def actualizar_A(self):
        """Actualiza el número A desde cualquiera de las dos formas"""
        try:
            texto_bin = self.entry_A_bin.get()
            texto_polar = self.entry_A_polar.get()
            
            if texto_bin:
                self.numero_A = self.parsear_binomica(texto_bin)
                r, theta = self.numero_A.a_polar()
                # Actualizar la forma polar
                self.entry_A_polar.delete(0, tk.END)
                self.entry_A_polar.insert(0, f"({r:.4f}, {theta:.4f})")
            elif texto_polar:
                self.numero_A = self.parsear_polar(texto_polar)
                # Actualizar la forma binómica 
                self.entry_A_bin.delete(0, tk.END)
                self.entry_A_bin.insert(0, str(self.numero_A))
            else:
                messagebox.showwarning("Advertencia", "Ingrese un valor para A")
                return
                
            messagebox.showinfo("Éxito", "Número A actualizado correctamente")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar A: {str(e)}")

            """
            Actualiza el número A usando lo que haya ingresado en la forma binómica o polar
            primero intenta leer la entrada binómica con entry_A_bin
            si hay valor, lo convierte a número complejo con parsear_binomica
            luego calcula r y theta con a_polar y actualiza entry_A_polar
            si no hay binómica pero hay polar, usa parsear_polar y actualiza entry_A_bin
            si no hay ninguna entrada, muestra un mensaje de advertencia
            al final informa al usuario que se actualizó correctamente o muestra error si falla
            """

    def actualizar_B(self):
        """Actualiza el número B desde cualquiera de las dos formas"""
        try:
            texto_bin = self.entry_B_bin.get()
            texto_polar = self.entry_B_polar.get()
            
            if texto_bin:
                self.numero_B = self.parsear_binomica(texto_bin)
                r, theta = self.numero_B.a_polar()
                self.entry_B_polar.delete(0, tk.END)
                self.entry_B_polar.insert(0, f"({r:.4f}, {theta:.4f})")
            elif texto_polar:
                self.numero_B = self.parsear_polar(texto_polar)
                self.entry_B_bin.delete(0, tk.END)
                self.entry_B_bin.insert(0, str(self.numero_B))
            else:
                messagebox.showwarning("Advertencia", "Ingrese un valor para B")
                return
                
            messagebox.showinfo("Éxito", "Número B actualizado correctamente")
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar B: {str(e)}")

            """
            Actualiza el número B a partir de la entrada del usuario
            primero toma el texto de entry_B_bin y entry_B_polar
            si entry_B_bin tiene valor usa parsear_binomica para convertirlo 
            en un número complejo luego calcula r y theta usando a_polar
            actualiza entry_B_polar con el valor en forma polar
            si entry_B_bin está vacío pero entry_B_polar tiene valor:
            usa parsear_polar para convertirlo en un número complejo
            actualiza entry_B_bin con la forma binómica si ambas entradas 
            están vacías muestra una advertencia al usuario
            al final, si todo sale bien, muestra un mensaje de éxito
            si ocurre algún error, muestra un mensaje de error con la descripción
            """


    def limpiar_A(self):
        """Limpia las entradas del número A"""
        self.entry_A_bin.delete(0, tk.END)
        self.entry_A_polar.delete(0, tk.END)
        self.numero_A = None

    def limpiar_B(self):
        """Limpia las entradas del número B"""
        self.entry_B_bin.delete(0, tk.END)
        self.entry_B_polar.delete(0, tk.END)
        self.numero_B = None

    def limpiar_resultado(self):
        """Limpia el resultado"""
        self.entry_resultado.configure(state='normal')
        self.entry_resultado.delete(0, tk.END)
        self.entry_resultado.configure(state='readonly')
        self.label_polar_valor.config(text="(r, θ) = (0, 0)")

        """
        Estas funciones sirven para borrar los datos del usuario
        limpiar_A borra entry_A_bin y entry_A_polar y pone numero_A en none
        limpiar_B borra entry_B_bin y entry_B_polar y pone numero_B en none
        limpiar_resultado habilita temporalmente entry_resultado para borrarlo
        luego lo deja de solo lectura y reinicia label_polar_valor a (0, 0)
        """


    def mostrar_resultado(self, resultado):
        """Muestra el resultado en ambas formas"""
        self.entry_resultado.configure(state='normal')
        self.entry_resultado.delete(0, tk.END)
        self.entry_resultado.insert(0, str(resultado))
        self.entry_resultado.configure(state='readonly')
        
        r, theta = resultado.a_polar()
        #  Muestra en grados también para ayudar al usuario a verificar
        grados = math.degrees(theta)
        self.label_polar_valor.config(text=f"r={r:.4f}, θ={theta:.4f} rad ({grados:.2f}°)")
        """
        Muestra el resultado en la sección de resultado
        habilita temporalmente entry_resultado para escribir la forma binómica
        borra lo anterior y coloca el nuevo valor después lo vuelve de solo lectura
        convierte el número a polar usando a_polar y actualiza label_polar_valor con r y theta
        """
    def operacion_binaria(self, operacion):
        """Realiza una operación binaria entre A y B"""
        if not self.numero_A or not self.numero_B:
            messagebox.showwarning("Faltan datos", "Debe actualizar ambos números A y B")
            return
        
        try:
            if operacion == '+': resultado = suma_complejos(self.numero_A, self.numero_B)
            elif operacion == '-': resultado = resta_complejos(self.numero_A, self.numero_B)
            elif operacion == '*': resultado = multiplicacion_complejos(self.numero_A, self.numero_B)
            elif operacion == '/': resultado = division_complejos(self.numero_A, self.numero_B)
            self.mostrar_resultado(resultado)
        except Exception as e:
            messagebox.showerror("Error", f"Error en la operación: {str(e)}")

            """
            Realiza una operación binaria entre los números A y B
            primero verifica que self.numero_A y self.numero_B existan, si no muestra un messagebox 
            de advertencia según el valor de operacion ('+', '-', '*', '/') llama a la función correspondiente 
            (suma_complejos, resta_complejos, multiplicacion_complejos o division_complejos)
            almacena el resultado en la variable resultado luego llama a self.mostrar_resultado(resultado) 
            para actualizar tanto la entrada de forma binómica como la etiqueta de forma polar
            cualquier error durante la operación se captura y muestra un messagebox de error
            """

    def calcular_potencia(self, exponente):
        """Calcula la potencia del número A"""
        if not self.numero_A:
            messagebox.showwarning("Falta dato", "Debe actualizar el número A")
            return
        try:
            resultado = potencia_compleja(self.numero_A, exponente)
            self.mostrar_resultado(resultado)
        except Exception as e:
            messagebox.showerror("Error", f"Error en potencia: {str(e)}")

            """
            Calcula la potencia del número A primero verifica que self.numero_A exista, 
            si no muestra un messagebox de advertencia usa la función potencia_compleja 
            pasando self.numero_A y el exponente almacena el resultado en resultado
            llama a self.mostrar_resultado(resultado) para actualizar la entrada binómica y la etiqueta polar
            cualquier error se captura y muestra un messagebox de error
            """

    def pedir_exponente(self):
        """Pide el exponente para la potencia"""
        if not self.numero_A:
            messagebox.showwarning("Falta dato", "Debe actualizar el número A")
            return
        try:
            exponente = simpledialog.askinteger("Potencia", "Ingrese el exponente:", parent=self)
            if exponente is not None:
                self.calcular_potencia(exponente)
        except:
            messagebox.showerror("Error", "Exponente debe ser un número entero")

            """
            Pide el exponente para la potencia de A
            primero verifica que self.numero_A exista, si no muestra un messagebox de advertencia
            usa simpledialog.askinteger para que el usuario ingrese el exponente
            si el usuario ingresa un valor llama a self.calcular_potencia(exponente)
            cualquier error muestra un messagebox indicando que el exponente debe ser un número entero
            """

    def calcular_raiz_cuadrada(self):
        """Calcula la raíz cuadrada del número A"""
        if not self.numero_A:
            messagebox.showwarning("Falta dato", "Debe actualizar el número A")
            return
        try:
            resultado = raiz_cuadrada_compleja(self.numero_A)
            self.mostrar_resultado(resultado)
        except Exception as e:
            messagebox.showerror("Error", f"Error en raíz cuadrada: {str(e)}")

            """
            Verifica que self.numero_A exista y si no muestra un messagebox de advertencia
            llama a raiz_cuadrada_compleja(self.numero_A) para obtener el resultado
            después muestra el resultado usando self.mostrar_resultado
            cualquier error se captura y se muestra con un messagebox
            """

    def pedir_indice_raiz(self):
        """Pide el índice para la raíz n-ésima"""
        if not self.numero_A:
            messagebox.showwarning("Falta dato", "Debe actualizar el número A")
            return
        try:
            n = simpledialog.askinteger("Raíz n-ésima", "Ingrese el índice de la raíz:", parent=self)
            if n is not None and n > 0:
                raices = raiz_n_esima_compleja(self.numero_A, n)
                self.mostrar_resultado(raices[0])
                if len(raices) > 1 and messagebox.askyesno("Raíces Múltiples", f"Se encontraron {n} raíces. ¿Desea ver todas?"):
                    self.mostrar_todas_raices(raices)
        except Exception as e:
            messagebox.showerror("Error", f"Error en raíz n-ésima: {str(e)}")

    def mostrar_todas_raices(self, raices):
        """Muestra todas las raíces en una ventana emergente"""
        ventana_raices = tk.Toplevel(self)
        ventana_raices.title("Todas las Raíces")
        ventana_raices.geometry("400x300")
        ventana_raices.configure(bg=COLOR_DE_FONDO_DARK)
        
        texto = tk.Text(ventana_raices, wrap=tk.WORD, bg=COLOR_CAJA_TEXTO_DARK, 
                       fg=COLOR_DE_TEXTO_DARK, font=('Arial', 10))
        texto.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for i, raiz in enumerate(raices):
            r, theta = raiz.a_polar()
            texto.insert(tk.END, f"Raíz {i+1}:\n")
            texto.insert(tk.END, f"  Binómica: {raiz}\n")
            texto.insert(tk.END, f"  Polar: (r={r:.4f}, θ={theta:.4f} rad)\n")
            texto.insert(tk.END, f"  Polar: (r={r:.4f}, θ={math.degrees(theta):.2f}°)\n\n")
        
        texto.configure(state='disabled')

        """
        Primero verifica que self.numero_A exista, si no muestra un messagebox
        usa simpledialog.askinteger para que el usuario ingrese n
        si n es válido llama a raiz_n_esima_compleja(self.numero_A, n) para obtener todas las raíces
        muestra la primera raíz usando self.mostrar_resultado
        si hay más de una raíz pregunta con messagebox.askyesno si quiere ver todas
        si el usuario acepta llama a self.mostrar_todas_raices(raices)
        mostrar_todas_raices muestra todas las raíces en una ventana nueva
        crea un tk.Toplevel con fondo y tamaño definido
        usa un tk.Text para listar cada raíz en forma binómica y polar
        convierte theta a radianes y grados y lo muestra
        deshabilita el Text para que solo sea de lectura
        """

    def graficar_resultado(self):
        """Grafica el resultado actual"""
        try:
            texto_resultado = self.entry_resultado.get()
            if not texto_resultado:
                messagebox.showwarning("Sin resultado", "No hay resultado para graficar")
                return
            
            """
            Grafica el resultado que se muestra en la sección de resultado
            primero obtiene el texto de self.entry_resultado
            si no hay texto muestra un messagebox de advertencia y termina
            la función continuará luego para convertir el texto en número complejo y graficarlo
            """
            # Parsear el resultado actual
            
            resultado = self.parsear_binomica(texto_resultado)
            fig, ax = plt.subplots(figsize=(6, 6)) # Tamaño ajustado
            
            # Configurar el plano complejo
            ax.axhline(y=0, color='k', linewidth=0.5)
            ax.axvline(x=0, color='k', linewidth=0.5)
            ax.grid(True, linestyle='--', alpha=0.7)
            
            """
            Convierte el texto del resultado en un número complejo usando parsear_binomica
            crea una figura y un eje con matplotlib para graficar
            dibuja los ejes x e y en el plano complejo con axhline y axvline
            activa la cuadrícula con líneas punteadas y transparencia
            """
            # Graficar el vector del resultado
            ax.quiver(0, 0, resultado.real, resultado.imag, angles='xy', scale_units='xy', scale=1, 
                     color='red', width=0.015, 
                     label=f'Z: {resultado.real:.2f} + {resultado.imag:.2f}i')
            """
            dibuja un vector desde el origen hasta el punto (resultado.real, resultado.imag)
            usa ax.quiver con escala 1 y color rojo añade una etiqueta 
            con los valores reales e imaginarios del resultado
            """
            # Marcar el punto final
            ax.plot(resultado.real, resultado.imag, 'ro', markersize=8)
            # Se añade información polar
            r, theta = resultado.a_polar()
            # Mostrar grados en la gráfica también
            ax.text(0.05, 0.95, f'r = {r:.2f}\nθ = {theta:.2f} rad\n({math.degrees(theta):.1f}°)', 
                   transform=ax.transAxes, fontsize=10, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
            """
            Obtiene r y theta del resultado con resultado.a_polar() luego usa ax.text para 
            mostrar r y theta (en rad y grados) en la gráfica el texto se coloca en la 
            esquina superior izquierda con un recuadro claro para que se vea bien
            """
            #Configuracion de la grafica 
            ax.set_xlabel('Real')
            ax.set_ylabel('Imaginaria')
            ax.set_title('Plano Complejo')
            ax.legend(loc='lower right')
            
            """
            configura el gráfico poniendo etiquetas en los ejes con ax.set_xlabel y ax.set_ylabel
            añade un título con ax.set_title y muestra la leyenda con ax.legend para identificar 
            los elementos graficados
            """
            # Ajustar límites

            max_limit = max(abs(resultado.real), abs(resultado.imag), r) * 1.2
            if max_limit == 0: max_limit = 1
            ax.set_xlim(-max_limit, max_limit)
            ax.set_ylim(-max_limit, max_limit)
            """
            Ajusta los límites del gráfico para que todo el vector y el punto sean visibles
            calcula max_limit tomando el valor absoluto más grande entre la parte real, 
            imaginaria y r, y lo amplía un 20% luego usa ax.set_xlim y ax.set_ylim para definir 
            los ejes de forma simétrica
            """
            # Se añade un círculo para mostrar el módulo
            circle = plt.Circle((0, 0), r, fill=False, linestyle='--', color='blue', alpha=0.3)
            ax.add_artist(circle)
            
            plt.gca().set_aspect('equal', adjustable='box')
            plt.show()
            
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo generar la gráfica: {str(e)}")
            """
            Añade un círculo que representa el módulo del número complejo
            se crea con plt.Circle centrado en (0,0) y con radio r
            fill=False para que solo sea el contorno, linestyle='--' para 
            que sea punteado, color azul y un poco transparente
            luego se agrega al gráfico con ax.add_artist plt.gca().set_aspect('equal', adjustable='box')
            asegura que los ejes tengan la misma escala, para que el círculo se vea redondo
            plt.show() muestra el gráfico en pantalla
            """
if __name__ == "__main__":
    calculadora = FormularioCalculadora()
    calculadora.mainloop()
    """
    Esta sección inicia la aplicación creando una instancia de FormularioCalculadora
    y llamando a su método mainloop para que la ventana se mantenga abierta y responda a eventos
    """