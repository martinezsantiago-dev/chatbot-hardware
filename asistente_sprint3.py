import csv # Utilizado para manejar la interacción con el csv
import difflib # Utilizado para manejar las coincidencias con el csv
import os # Utilizado para encontrar archivos del sistema
import re # Utilizado para encontrar las palabras clave del csv
import unicodedata # Utilizado para normalizar el texto para interpretación
from datetime import datetime # Utilizado para importar el tiempo real
from collections import defaultdict 


import nltk # Utilizado para stemización y tokenización del texto
from nltk.stem import SnowballStemmer
from nltk.tokenize import word_tokenize # Tokens

spanish_stemmer = SnowballStemmer('spanish')

def obtener_ruta_csv(nombre_archivo):
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        base_path = os.getcwd()
    return os.path.join(base_path, nombre_archivo)

LOG_RUTA = obtener_ruta_csv("log.txt")

contador_preguntas = defaultdict(int)

pclave = [
    "hardware", "ram", "cpu", "ssd", "hdd", "gpu", "tarjeta",
    "procesador", "fuente", "ventilador", "placa madre", "motherboard",
    "overclocking", "pc", "cable", "bios", "usb", "rendimiento",
    "refrigeración", "dpi", "benchmark", "mouse", "mousepad",
    "pantalla", "teclado", "monitor", "hdmi", "displayport",
    "vga", "dvi", "conector", "puerto", "conexión", "red",
    "chip", "microprocesador", "placa base", "vram", "NVMe",
    "preguntar"

]

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    print("Descargando 'punkt' automáticamente...")
    nltk.download("punkt")

# Función para obtener la ruta del csv


CSV_RUTA = obtener_ruta_csv("preguntas.csv")

# Función para agregar texto al log
def reg_conver(origen, texto, incorrecto=False):
    tiempo_actual = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_RUTA, "a", encoding="utf-8") as archivo:
        if incorrecto:
            archivo.write(f" ERROR {tiempo_actual} {origen}: [ {texto} ]  \n")

        else:
            archivo.write(f"{tiempo_actual} {origen}: {texto}\n")

# Función para normalizar el texto
def normalizar_texto(texto):
    texto = texto.strip().lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    palabras = word_tokenize(texto, preserve_line=True)
    palabras_stemizadas = [spanish_stemmer.stem(p) for p in palabras]
    return " ".join(palabras_stemizadas)

# Función para crear una linea separadora en el log
def registrar_separador():
    with open(LOG_RUTA, "a", encoding="utf-8") as archivo:
        archivo.write("\n" + "-" * 60 + "\n")

# Función que carga la base de datos csv al programa
def cargar_preguntas_respuestas(CSV_RUTA):
    base = {}
    preguntas_originales = {}
    try:
        with open(CSV_RUTA, mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            if lector.fieldnames is None:
                raise ValueError("El archivo CSV no tiene cabecera.")
            for fila in lector:
                pregunta_original = fila["pregunta"].strip()
                pregunta_stem = normalizar_texto(pregunta_original)
                respuesta = fila["respuesta"].strip()
                base[pregunta_stem] = respuesta
                preguntas_originales[pregunta_stem] = pregunta_original
    except (FileNotFoundError, ValueError):
        print(
            f"Error: El archivo {CSV_RUTA} está vacío o no existe. "
            "Creando uno nuevo."
        )
        with open(
            CSV_RUTA, mode="w", encoding="utf-8", newline=""
        ) as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=["pregunta", "respuesta"]
            )
            escritor.writeheader()
    return base, preguntas_originales

# Función que agrega preguntas al csv escribiendo el archivo
def a_pre_csv(CSV_RUTA, pregunta, respuesta):
    with open(
        CSV_RUTA, mode="a", encoding="utf-8", newline=""
    ) as archivo:
        campos = ["pregunta", "respuesta"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writerow({
            "pregunta": pregunta,
            "respuesta": respuesta
        })

# Función para buscar palabras clave
def buscar_pclave(texto_stem, base):
    resultados = []
    preguntas_agregadas = set()
    pclave_stemizadas = [spanish_stemmer.stem(p) for p in pclave]

    for clave_stem in pclave_stemizadas:
        if re.search(rf"\b{re.escape(clave_stem)}\b", texto_stem):
            for pregunta, respuesta in base.items():
                if (
                    re.search(rf"\b{re.escape(clave_stem)}\b", pregunta)
                    and pregunta not in preguntas_agregadas
                ):
                    similitud = difflib.SequenceMatcher(
                        None, texto_stem, pregunta
                    ).ratio()
                    resultados.append((pregunta, respuesta, similitud))
                    preguntas_agregadas.add(pregunta)

    return resultados

# Función para elegir una pregunta del listado de respuestas similares
def elegir_respuesta_de_lista(coincidencias, preguntas_originales):
    if len(coincidencias) == 1:
        return coincidencias[0][1]

    print(
        "Chatbot: Se encontraron varias respuestas posibles a esa pregunta. "
        "Estas son las mas similares. "
        "¿Cuál deseas ver? 🤔​"
    )
    reg_conver(
        "Chatbot",
        "Se encontraron varias posibles respuestas."
    )
    # Ordenar por similitud descendente y tomar las 5 mejores
    coincidencias = sorted(coincidencias, key=lambda x: x[2], reverse=True)[:5]

    for i, (pregunta_stem, _, similitud) in enumerate(coincidencias, start=1):
        pregunta_mostrar = preguntas_originales.get(
            pregunta_stem,
            pregunta_stem
        )
        mensaje_opcion = (
            f"{i}. {pregunta_mostrar} "
        )

        mensaje_opcion_similitud = (
            f"{i}. {pregunta_mostrar} "
            f"(similitud: {similitud * 100:.0f}%)"
        )

        print("Chatbot:", mensaje_opcion)
        reg_conver("Chatbot", mensaje_opcion_similitud)

    print(
        "Chatbot: Pulsa 'F' para salir o escribe "
        "el número de la opción"
    )
    reg_conver(
        "Chatbot",
        "Pulsa 'F' para salir o escribe el número de la opción"
    )

    intentos = 0
    while intentos < 3:
        opcion = input("Elige una opción (número): ").strip()
        reg_conver("Tú", opcion)

        if opcion.lower() in ["salir", "chau", "f", "no"]:
            return (
                "¿Deseas realizar otra consulta? "
                "Puedes intentar con temas "
                "como '¿Qué es una GPU?' o "
                "'¿Cuál es la función de la RAM?'."
            )

        if opcion.isdigit():
            idx = int(opcion)
            if 1 <= idx <= len(coincidencias):
                return coincidencias[idx - 1][1]

        intentos += 1
        mensaje_error = f"Opción inválida. Intento {intentos} de 3."
        print("Chatbot:", mensaje_error)
        reg_conver(
            "Chatbot", f"Opción inválida. Intento {intentos} de 3. ERROR: El "
            "usuario ingreso una"
            " variable incorrecta o fuera de rango", incorrecto=True
        )

    print("Chatbot: Demasiados intentos inválidos.")
    error_msg = (
        "Demasiados intentos inválidos. ERROR: El usuario ingresó 3 veces "
        "una variable incorrecta, saliendo del apartado de opciones"
    )

    reg_conver("Chatbot", error_msg, incorrecto=True)
    return "NO_VALIDO"

# Función para responder al usuario con la respuesta de la base de datos csv
def responder(texto_usuario, base, preguntas_originales, CSV_RUTA):
    # Registrar la pregunta original en minúsculas
    texto_limpio = texto_usuario.strip().lower()
    global contador_preguntas
    if texto_limpio:
        contador_preguntas[texto_limpio] += 1

    texto_stem = normalizar_texto(texto_usuario)
    coincidencias = buscar_pclave(texto_stem, base)

    if coincidencias:
        if len(coincidencias) == 1:
            reg_conver(
                "Chatbot", "Respuesta directa por"
                "palabra clave (stemizada)."
            )
            return coincidencias[0][1]

        match = difflib.get_close_matches(
            texto_stem,
            [p for p, _, _ in coincidencias],
            n=1,
            cutoff=0.85
        )
        if match:
            for pregunta, respuesta, similitud in coincidencias:
                if pregunta == match[0]:
                    reg_conver(
                        "Chatbot",
                        f"Coincidencia global con "
                        "'{texto_usuario.strip().lower()}' "
                        f"(similitud: {similitud * 100:.0f}%)"
                    )
                    return respuesta

        resultado = elegir_respuesta_de_lista(
            coincidencias, preguntas_originales
        )
        if resultado in ["NO_VALIDO", None]:
            return "No se seleccionó ninguna opción válida."
        return resultado

    preguntas = list(base.keys())
    match = difflib.get_close_matches(
        texto_stem, preguntas, n=1, cutoff=0.7
    )
    if match:
        respuesta = base[match[0]]
        similitud = difflib.SequenceMatcher(
            None, texto_stem, match[0]
        ).ratio()
        reg_conver(
            "Chatbot",
            f"Coincidencia global con '{texto_usuario.strip().lower()}' "
            f"(similitud: {similitud * 100:.0f}%)"
        )
        return respuesta

    mensaje = "Lo siento, no entiendo esa pregunta. 😥"
    error = "ERROR: El usuario ingreso una pregunta que no esta en la base de datos"

    print("Chatbot:", mensaje)
    reg_conver("Chatbot", f"{mensaje} {error}", incorrecto=True)
    
    agregar = input(
        "Chatbot: ¿Deseas agregar esa pregunta? 🤔 (si/no)\nTú: "
    ).strip()
    reg_conver("Chatbot", "¿Deseas agregar esa pregunta? (si/no)")
    reg_conver("Tú", agregar)

    if agregar.lower() in ["salir", "chau"]:
        return (
            "¿Deseas realizar otra consulta? Puedes intentar con temas "
            "como '¿Qué es una GPU?' o '¿Cuál es la función de la RAM?'."
        )

    elif agregar.lower() in ["si", "sí"]:
        respuesta_nueva = input(
            "¿Cuál sería la respuesta a esa pregunta?\nTú: "
        )
        if not respuesta_nueva.strip():
            return "No se ingresó una respuesta válida."
        reg_conver("Chatbot", "¿Cuál sería la respuesta a esa pregunta?")
        reg_conver("Tú", respuesta_nueva)
        texto_stem = normalizar_texto(texto_usuario)
        base[texto_stem] = respuesta_nueva
        preguntas_originales[texto_stem] = texto_usuario
        a_pre_csv(CSV_RUTA, texto_usuario, respuesta_nueva)
        return "Chatbot: ¡Gracias, he aprendido algo nuevo 😁!"

    elif agregar.lower() in ["no", "nó"]:
        return "Está bien, no he aprendido nada nuevo ​😑​."

    return responder(agregar, base, preguntas_originales, CSV_RUTA)

# Función para guardar estadisticas de las preguntas
def guardar_estadisticas_preguntas():
    global contador_preguntas
    with open(LOG_RUTA, "a", encoding="utf-8") as archivo:
        archivo.write("\n--- Estadísticas de preguntas realizadas ---\n")
        for pregunta, cantidad in contador_preguntas.items():
            archivo.write(f"'{pregunta}' se preguntó {cantidad} vez/veces\n")

# Función principal del programa, interacción con el chatbot
def main():
    base, preguntas_originales = cargar_preguntas_respuestas(CSV_RUTA)
    registrar_separador()

    mensaje1 = "Chatbot iniciado. Escribe 'salir' para terminar."
    mensaje2 = (
        "Hola, soy tu asistente especializado en hardware. ​🥸​ 👋​"
        " Podés preguntarme cosas como "
        "'¿Qué es una GPU integrada?' o '¿Qué es un NVMe?'"
    )
    mensaje3 = (
        "Si tenes otra consulta, "
        "no dudes en escribirla a continuación 😄. "
    )

    print(mensaje1)
    reg_conver("Chatbot", mensaje1)
    print("Chatbot:", mensaje2)
    reg_conver("Chatbot", mensaje2)

    init = 0

    continuar = True

    while continuar:

        if init == 1:
            print("Chatbot:", mensaje3)
            reg_conver("Chatbot", mensaje3)

        if init < 1:
            init = 1

        entrada = input("Tú: ").strip()
        reg_conver("Tú", entrada)

        if entrada.lower() in ["salir", "chau"]:
            print("Chatbot: ¡Hasta luego!")
            reg_conver("Chatbot", "¡Hasta luego!")
            mensaje_final = "Chatbot finalizado."
            print(mensaje_final)
            reg_conver("Chatbot", mensaje_final)
            guardar_estadisticas_preguntas()
            registrar_separador()
            continuar = False
        else:
            respuesta = responder(
                entrada, base, preguntas_originales, CSV_RUTA
            )
            print("Chatbot:", respuesta, "\n")
            reg_conver("Chatbot", respuesta)


if __name__ == "__main__":
    main()
