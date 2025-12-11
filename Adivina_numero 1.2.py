import tkinter as tk
from tkinter import messagebox
import math 
import re # Librería para validar la entrada de datos

# ===============================================
# Universidad Internacional del Ecuador (UIDE)
# Especialidad: Ingeniería en Ciberseguridad
# Asignatura: Lógica de Programación
# Autor: RIVERA MENDOZA JHAMIR YOMAR
# Fecha: 01 de Noviembre del 2025
# ===============================================

# --- 1. Inicialización de Variables Globales (Lógica y Datos de Usuario) ---

# Variables del juego (se manejan como globales para la interacción con la GUI)
rango_min = 1             # Límite inferior del rango de búsqueda
rango_max = 100           # Límite superior del rango de búsqueda
intentos = 0              # Contador para llevar la cuenta de los intentos del computador
intento_computador = 0    # Almacena el intento actual del computador
juego_activo = True       # Bandera para controlar el estado del juego

# --- Nuevas Variables Globales de Usuario ---
nombre_usuario = "Jugador" # Valor por defecto
edad_usuario = 0

# --- Variables de Gamificación (Pensamiento Humano: Competencia) ---
MAX_INTENTOS = math.ceil(math.log2(rango_max - rango_min + 1)) 


# --- Funciones de Lógica de Juego ---

def inicializar_juego():
    """Inicializa o reinicia las variables para un nuevo juego."""
    global rango_min, rango_max, intentos, juego_activo
    
    rango_min = 1
    rango_max = 100
    intentos = 0
    juego_activo = True
    
    calcular_siguiente_intento()
    
    actualizar_gui(f"🧠 ¡Desafíame, {nombre_usuario}! Piensa en un número entre 1 y 100.")
    
    # Habilita los botones de pista y restaura sus colores originales
    for btn in [btn_mayor, btn_menor, btn_igual]:
        # Se usa el atributo original_bg para restaurar el color
        btn.config(state=tk.NORMAL, bg=btn.original_bg, fg='white') # Se asegura texto blanco
    
    # Limpia el resultado final
    lbl_resultado.config(text="")


def calcular_siguiente_intento():
    """Calcula el siguiente intento basado en el rango actual (Búsqueda Binaria)."""
    global intento_computador
    # Corresponde a la Búsqueda Binaria para minimizar la Carga Cognitiva
    intento_computador = int((rango_min + rango_max) / 2)


def procesar_pista(pista_usuario):
    """Procesa la pista del usuario, ajusta el rango y verifica errores."""
    global rango_min, rango_max, intentos
    
    if not juego_activo:
        return

    intentos += 1 
    
    # --- 4. Lógica de Decisión (Selection anidados) ---
    if pista_usuario == "I":
        finalizar_juego(True)
        return

    elif pista_usuario == "M":
        rango_min = intento_computador + 1
        
    elif pista_usuario == "m":
        rango_max = intento_computador - 1
    
    # --- Verificación de Rango Imposible (Mejora: Manejo de Errores) ---
    if rango_min > rango_max:
        finalizar_juego(False)
        return
        
    # Si la pista no fue válida (los botones lo evitan)
    if pista_usuario not in ["I", "M", "m"]:
        return
        
    # Si no ha adivinado ni hay error
    if juego_activo:
        calcular_siguiente_intento()
        # Mensaje motivacional de proceso (Refuerzo)
        mensaje_proceso = f"Analizando... ¡Espacio reducido al 50%! Queda el rango [{rango_min} - {rango_max}]."
        actualizar_gui(mensaje_proceso)


def finalizar_juego(adivinado):
    """Muestra el resultado final y controla la motivación, personalizado por nombre."""
    global juego_activo
    juego_activo = False
    
    # Deshabilita los botones al finalizar 
    for btn in [btn_mayor, btn_menor, btn_igual]:
        btn.config(state=tk.DISABLED, bg='#343A40', fg='white') # Gris oscuro deshabilitado
    
    if not adivinado:
        # Resultado de Error Lógico (Frustración Controlada)
        mensaje = "🚨 ¡ERROR! Me diste pistas contradictorias. ¿Trampa o error? Presiona Reiniciar."
        lbl_resultado.config(fg='#DC3545', text=f"¡FALLO LÓGICO, {nombre_usuario}!")
    else:
        # Resultado de Éxito (Refuerzo Positivo y Competencia)
        if intentos <= MAX_INTENTOS:
            resultado_competencia = f"¡VICTORIA CEREBRAL, {nombre_usuario}! Superaste la Meta de {MAX_INTENTOS} intentos."
            color = '#00CC00' # Verde Neón para fondo oscuro
        else:
            resultado_competencia = f"¡ADIVINADO, {nombre_usuario}! Lo logré en {intentos} intentos. Estuvo cerca de la meta."
            color = '#00CCFF' # Azul Ciber
            
        # Mensaje de felicitación personalizado
        mensaje = f"{resultado_competencia}\nTu número era el {intento_computador}."
        lbl_resultado.config(fg=color, text=f"¡FELICIDADES, {nombre_usuario}!")
    
    mostrar_mensaje(mensaje)


# --- Funciones de Interfaz Gráfica (Tkinter) ---

def actualizar_gui(log_message):
    """Actualiza los textos en la interfaz del juego con el estado actual."""
    lbl_intento_actual.config(text=f"Intento #{intentos + 1} de {MAX_INTENTOS}:")
    lbl_pregunta.config(text=f"{intento_computador}")
    lbl_rango_actual.config(text=f"Rango de búsqueda: [{rango_min} - {rango_max}]")
    mostrar_mensaje(log_message)

def mostrar_mensaje(texto):
    """Muestra mensajes importantes en el área de log."""
    lbl_log.config(text=texto)
    
# --- GESTIÓN DE PANTALLAS (Frames) ---

def mostrar_frame(frame):
    """Oculta todos los frames y muestra el frame seleccionado."""
    for f in [frame_bienvenida, frame_registro, frame_juego]:
        f.pack_forget()
    frame.pack(fill='both', expand=True)

def validar_registro():
    """Valida los campos de registro antes de pasar al juego."""
    global nombre_usuario, edad_usuario
    
    nombre = entry_nombre.get().strip()
    edad_str = entry_edad.get().strip()
    
    # Validar nombre: no vacío y solo letras/espacios
    if not nombre or not re.match("^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$", nombre):
        messagebox.showerror("Error de Registro", "Por favor, ingresa un nombre válido (solo letras).")
        return
    
    # Validar edad: debe ser un número entero positivo
    if not edad_str.isdigit():
        messagebox.showerror("Error de Registro", "Por favor, ingresa una edad válida (número).")
        return

    nombre_usuario = nombre
    edad_usuario = int(edad_str)
    
    # Pasa a la pantalla del juego
    inicializar_juego()
    mostrar_frame(frame_juego)

# --- Configuración de la Ventana Principal y Estilos (ESTILO HACKER/CYBER) ---
raiz = tk.Tk()
raiz.title("🧠 Adivina Mi Número | Desafío Cognitivo")
raiz.geometry("450x450")

# COLORES CIBERSEGURIDAD
FONDO_PRIMARIO = '#000000' # Fondo Negro (Alta Concentración)
FONDO_SECUNDARIO = '#1E1E1E' # Gris Oscuro para el marco (Flota sobre el negro)
TEXTO_PRINCIPAL = '#FFFFFF' # Texto Blanco/Claro
COLOR_ACENTO = '#00CCFF'    # Azul Ciber/Neón
COLOR_BOTON_ACCION = '#00CCFF' # Botones de acción ciber

raiz.config(bg=FONDO_PRIMARIO) 

# --- Frames Contenedores de las Pantallas (Fondo Negro) ---
frame_bienvenida = tk.Frame(raiz, bg=FONDO_PRIMARIO)
frame_registro = tk.Frame(raiz, bg=FONDO_PRIMARIO)
frame_juego = tk.Frame(raiz, bg=FONDO_PRIMARIO)

# =========================================================================================
# 1. PANTALLA DE BIENVENIDA
# =========================================================================================

lbl_bienvenida = tk.Label(frame_bienvenida, 
                         text="¡Bienvenido al\nDesafío Lógico!", 
                         font=("Arial", 24, "bold"), bg=FONDO_PRIMARIO, fg='#00CC00') # Verde Neón
lbl_bienvenida.pack(pady=100)

lbl_instruccion_bienvenida = tk.Label(frame_bienvenida, 
                                     text="Prepárate para desafiar la lógica binaria de la IA.", 
                                     font=("Arial", 12), bg=FONDO_PRIMARIO, fg='#AAAAAA') # Gris Claro
lbl_instruccion_bienvenida.pack(pady=10)

btn_continuar_bienvenida = tk.Button(frame_bienvenida, text="Continuar", 
                                     command=lambda: mostrar_frame(frame_registro), 
                                     bg=COLOR_BOTON_ACCION, fg=FONDO_SECUNDARIO, font=("Arial", 12, "bold"), relief=tk.FLAT, width=15)
btn_continuar_bienvenida.pack(pady=20)


# =========================================================================================
# 2. PANTALLA DE REGISTRO (Información de Usuario)
# =========================================================================================

lbl_registro = tk.Label(frame_registro, 
                        text="Identificación del Jugador...", 
                        font=("Arial", 20, "bold"), bg=FONDO_PRIMARIO, fg=TEXTO_PRINCIPAL)
lbl_registro.pack(pady=50)

# Campo Nombre (Tipografía y fondo invertidos para el estilo oscuro)
lbl_nombre = tk.Label(frame_registro, text="Tu Nombre:", font=("Arial", 12), bg=FONDO_PRIMARIO, fg=TEXTO_PRINCIPAL)
lbl_nombre.pack(pady=5)
entry_nombre = tk.Entry(frame_registro, font=("Arial", 12), bg=FONDO_SECUNDARIO, fg=TEXTO_PRINCIPAL, insertbackground=TEXTO_PRINCIPAL)
entry_nombre.pack(pady=5)

# Campo Edad
lbl_edad = tk.Label(frame_registro, text="Tu Edad:", font=("Arial", 12), bg=FONDO_PRIMARIO, fg=TEXTO_PRINCIPAL)
lbl_edad.pack(pady=5)
entry_edad = tk.Entry(frame_registro, font=("Arial", 12), bg=FONDO_SECUNDARIO, fg=TEXTO_PRINCIPAL, insertbackground=TEXTO_PRINCIPAL)
entry_edad.pack(pady=5)

btn_continuar_registro = tk.Button(frame_registro, text="Comenzar Desafío", 
                                   command=validar_registro, 
                                   bg=COLOR_BOTON_ACCION, fg=FONDO_SECUNDARIO, font=("Arial", 12, "bold"), relief=tk.FLAT, width=18)
btn_continuar_registro.pack(pady=20)


# =========================================================================================
# 3. PANTALLA DEL JUEGO (Lógica Principal)
# =========================================================================================

# Título y Meta
lbl_titulo = tk.Label(frame_juego, text="🤖 DESAFÍO COGNITIVO", font=("Arial", 18, "bold"), bg=FONDO_PRIMARIO, fg=TEXTO_PRINCIPAL)
lbl_titulo.pack(pady=(20, 5))

lbl_meta = tk.Label(frame_juego, text=f"META: Menos de {MAX_INTENTOS} intentos (Lógica Pura)", font=("Arial", 10), bg=FONDO_PRIMARIO, fg='#AAAAAA') # Gris Claro
lbl_meta.pack()

# --- Marco Principal del Intento (Foco Visual y Percepción) ---
frame_principal = tk.Frame(frame_juego, bg=FONDO_SECUNDARIO, relief=tk.RAISED, bd=1)
frame_principal.pack(pady=20, padx=20, fill='x')

lbl_intento_actual = tk.Label(frame_principal, text="", font=("Arial", 12), bg=FONDO_SECUNDARIO, fg='#AAAAAA')
lbl_intento_actual.pack(pady=(10, 0))

lbl_pregunta = tk.Label(frame_principal, text="", font=("Helvetica", 48, "bold"), bg=FONDO_SECUNDARIO, fg=COLOR_ACENTO)
lbl_pregunta.pack(pady=5)

lbl_pregunta_secundaria = tk.Label(frame_principal, text="¿ES TU NÚMERO?", font=("Arial", 10, "bold"), bg=FONDO_SECUNDARIO, fg=TEXTO_PRINCIPAL)
lbl_pregunta_secundaria.pack(pady=(0, 10))

# Rango Visible (Baja Carga Cognitiva)
lbl_rango_actual = tk.Label(frame_juego, text="", font=("Arial", 10), bg=FONDO_PRIMARIO, fg='#AAAAAA')
lbl_rango_actual.pack()

# --- Contenedor de Botones de Pista (El flujo de "un solo toque") ---
frame_botones = tk.Frame(frame_juego, bg=FONDO_PRIMARIO)
frame_botones.pack(pady=15)

# Botones de Acción (Reconocimiento sobre Recuerdo y Color como Affordance)
btn_mayor = tk.Button(frame_botones, text="MAYOR ⬆️", command=lambda: procesar_pista("M"), 
                      bg='#00CC00', fg=FONDO_SECUNDARIO, font=("Arial", 10, "bold"), width=12, relief=tk.FLAT) # Verde Neón
btn_mayor.original_bg = '#00CC00'
btn_mayor.pack(side=tk.LEFT, padx=5)

btn_igual = tk.Button(frame_botones, text="¡ES ESE! ✅", command=lambda: procesar_pista("I"), 
                      bg=COLOR_ACENTO, fg=FONDO_SECUNDARIO, font=("Arial", 10, "bold"), width=12, relief=tk.FLAT) # Azul Ciber
btn_igual.original_bg = COLOR_ACENTO
btn_igual.pack(side=tk.LEFT, padx=5)

btn_menor = tk.Button(frame_botones, text="MENOR ⬇️", command=lambda: procesar_pista("m"), 
                      bg='#DC3545', fg=FONDO_SECUNDARIO, font=("Arial", 10, "bold"), width=12, relief=tk.FLAT) # Rojo Alerta
btn_menor.original_bg = '#DC3545'
btn_menor.pack(side=tk.LEFT, padx=5)

# Área de Resultados Finales
lbl_resultado = tk.Label(frame_juego, text="", font=("Arial", 14, "bold"), bg=FONDO_PRIMARIO, fg=TEXTO_PRINCIPAL)
lbl_resultado.pack(pady=(5, 5))

# Área de Mensajes/Log (Feedback del "debate" y Refuerzo)
lbl_log = tk.Label(frame_juego, text="", font=("Arial", 10, "italic"), bg=FONDO_PRIMARIO, fg='#AAAAAA', wraplength=400, justify=tk.CENTER)
lbl_log.pack()

# Botón de Reinicio
btn_reiniciar = tk.Button(frame_juego, text="REINICIAR DESAFÍO", command=inicializar_juego, 
                          bg='#FFC107', fg=FONDO_SECUNDARIO, font=("Arial", 10, "bold"), relief=tk.FLAT) # Naranja/Amarillo Alerta
btn_reiniciar.pack(pady=3)


# --- Inicio del Programa ---
mostrar_frame(frame_bienvenida)
raiz.mainloop()