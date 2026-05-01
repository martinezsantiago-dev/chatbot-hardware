> LA RUTA DEL CSV SE ENCUENTRA EN LA LINEA 43
> 💡 Importante: El chatbot está dentro de una carpeta llamada `desafio3`. Abrí **esa carpeta completa** desde Visual Studio Code para que funcione bien. Además, el archivo CSV debe estar en la misma carpeta que el script.
## 🧠 ¿Qué hace el chatbot?

- Responde preguntas sobre componentes como CPU, GPU, RAM, etc.
- Usa procesamiento de lenguaje natural con NLTK.
- Aprende nuevas preguntas y guarda las respuestas.
- Registra cada conversación en un archivo `.txt`.

---

## 📁 Estructura del proyecto

desafio3/
├── asistente_sprint3.py # Código principal del chatbot
├── preguntas.csv # Base de datos de preguntas y respuestas
├── log.txt # Historial de conversaciones

!!!
> 💡 Importante: El chatbot está dentro de una carpeta llamada `desafio3`. Abrí **esa carpeta completa** desde Visual Studio Code para que funcione bien.
!!!
---

## ⚙️ Tecnologías utilizadas

- Python 3
- Librerías estándar: `csv`, `os`, `re`, `difflib`, `datetime`, `unicodedata`
- Librería externa: `nltk`

---

## 🧩 Explicación de TODAS las funciones (en orden)

### 1. `obtener_ruta_csv(nombre_archivo)`
Devuelve la ruta correcta al archivo `.csv` sin importar desde dónde se ejecute el código.

---

### 2. `reg_conver(origen, texto)`
Registra una línea de conversación (quién dijo qué) en el archivo `log.txt`, junto con la hora.

---

### 3. `registrar_separador()`
Agrega una línea divisoria (`----------`) en el archivo de log para separar sesiones de conversación.

---

### 4. `normalizar_texto(texto)`
Limpia el texto del usuario:
- Lo convierte a minúsculas.
- Quita tildes.
- Lo divide en palabras.
- Reduce las palabras a su raíz (usando stemmer en español).

---

### 5. `cargar_preguntas_respuestas(CSV_RUTA)`
Lee el archivo `preguntas.csv`, normaliza las preguntas y las guarda en un diccionario.

---

### 6. `a_pre_csv(CSV_RUTA, pregunta, respuesta)`
Agrega una nueva pregunta y su respuesta al archivo `preguntas.csv`.

---

### 7. `buscar_pclave(texto_stem, base)`
Busca coincidencias entre la pregunta del usuario y las preguntas guardadas, usando las palabras clave definidas en `pclave`. También calcula la similitud de texto.

---

### 8. `elegir_respuesta_de_lista(coincidencias, preguntas_originales)`
Si hay varias respuestas posibles, le muestra opciones al usuario para que elija. Si no elige bien después de 3 intentos, cancela la selección.

---

### 9. `responder(texto_usuario, base, preguntas_originales, CSV_RUTA)`
Es la función central de respuestas:
- Procesa el texto del usuario.
- Busca coincidencias con la base.
- Si encuentra varias, llama a `elegir_respuesta_de_lista`.
- Si no encuentra nada, le pregunta al usuario si quiere enseñar una nueva respuesta.

---

### 10. `main()`
Inicia el chatbot:
- Carga la base de datos.
- Da la bienvenida.
- Llama repetidamente a `responder()` hasta que el usuario escriba “salir”.

---

### 11. Bloque `try/except` (descarga automática de NLTK)
Al inicio del código, verifica si `punkt` está instalado (recurso de NLTK necesario para dividir frases). Si no está, lo descarga automáticamente.

---

## 👨‍🏫 Guía fácil para instalar y usar el chatbot (todo desde VS Code)

### ✅ Paso 1: Instalar Python

1. Ir a 👉 https://www.python.org/downloads/
2. Descargar e instalar Python.
3. Muy importante: **marcar la casilla** `Add Python to PATH` ✅ durante la instalación.

---

### ✅ Paso 2: Instalar Visual Studio Code

1. Ir a 👉 https://code.visualstudio.com/
2. Descargar e instalar VS Code.
3. Abrir VS Code > `File > Open Folder...` y elegir la carpeta `desafio3`.

---

### ✅ Paso 3: Abrir la terminal integrada

1. En VS Code, ir al menú superior: **Ver > Terminal**
2. Se abrirá una terminal en la parte inferior del editor.

---

### ✅ Paso 4: Instalar NLTK

En la terminal de Visual, escribir lo siguiente y presionar Enter:

pip install nltk

### ✅ Paso 5: Descargar recursos necesarios de NLTK
En la terminal de la COMPUTADORA (ya sea Windows, PowerShell o CMD), escribir:

python

En esa misma terminal, escribir lo siguiente una línea a la vez:

import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('rslp')
exit()

### ✅ Paso 6: Ejecutar el chatbot
En la terminal, asegurate de estar dentro de la carpeta desafio3.
Escribí:

python asistente_sprint3.py

¡Listo! El chatbot va a saludarte y podés empezar a hacerle preguntas 🎉

### 💬 Ejemplo de uso

Tú: ¿Qué es una GPU?
Chatbot: Es la tarjeta gráfica que procesa imágenes y gráficos.

Tú: salir
Chatbot: ¡Hasta luego!
📓 Notas
El chatbot aprende si no sabe una respuesta.

Las respuestas nuevas se guardan en el archivo CSV.

Toda la conversación se guarda en log.txt.

### 🛠 Autores
Este proyecto fue realizado como parte de un desafío de programación.