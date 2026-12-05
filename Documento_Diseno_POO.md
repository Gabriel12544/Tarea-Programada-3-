# Árbol de Decisión Interactivo — Documento de diseño orientado a objetos

**Curso:** Taller de Programación — Tarea programada
**Autor(es):** Gabriel Gómez Fallas y Saul Dorado Ureña 
**Lenguaje / librerías:** Python 3, tkinter (ttk), json, os

## 1. Idea general

El programa es un juego de "adivina en qué estoy pensando". Un árbol binario de decisión guarda preguntas de Sí/No en sus nodos internos y respuestas posibles en sus hojas. La aplicación recorre el árbol según lo que responde el usuario. Si llega a una hoja que no era la correcta, aprende: reemplaza esa hoja por una pregunta nueva y guarda el árbol en un archivo.

## 2. Módulos y clases creadas

### Módulos del proyecto

| Módulo | Contenido | Depende de |
|---|---|---|
| `arbol.py` | Clases `Nodo` y `ArbolDecision` y la función `arbolPorDefecto()`: la lógica del árbol | Nada |
| `archivos.py` | Clase `GestorArchivo` y la función `cargarArbol()`: guardar y cargar el árbol | `arbol.py` |
| `interfaz.py` | Clase `InterfazArbol`: la interfaz gráfica con tkinter | `archivos.py` |
| `main.py` | Punto de entrada: crea la interfaz y la pone en marcha | `interfaz.py` |

La dependencia va en una sola dirección (`main` → `interfaz` → `archivos` → `arbol`), así que la lógica del árbol no conoce ni los archivos ni la interfaz. El programa se ejecuta con `main.py`.

### Nodo
**Responsabilidad:** representar un elemento del árbol, que puede ser una pregunta o una respuesta.

| | |
|---|---|
| Atributos | `texto` (la pregunta o la respuesta), `si` (Nodo o None), `no` (Nodo o None) |
| Métodos | `esHoja()` indica si es una respuesta final (sin hijos). `aDiccionario()` convierte el nodo y sus descendientes a un diccionario. `desdeDiccionario(datos)` reconstruye el nodo y sus descendientes desde un diccionario y valida que cada nodo tenga texto y, o ningún hijo, o los dos |

### ArbolDecision
**Responsabilidad:** la lógica del juego. Guarda el árbol, sabe recorrerlo y sabe aprender. No conoce ni la interfaz ni los archivos.

| | |
|---|---|
| Atributos | `raiz` (Nodo inicial), `actual` (Nodo donde va la partida) |
| Métodos | `reiniciar()` vuelve a la raíz. `responder(esSi)` avanza al hijo Sí o No del nodo actual. `terminado()` indica si el nodo actual es hoja. `aprender(nuevaRespuesta, pregunta, esSiParaNueva)` convierte la hoja actual en una pregunta nueva. `_contarNodosRec(nodo)` cuenta nodos de forma recursiva |

### GestorArchivo
**Responsabilidad:** todo el manejo de archivos. Lee y escribe el árbol en formato JSON y valida lo que lee.

| | |
|---|---|
| Atributos | Ninguno |
| Métodos | `guardar(arbol, ruta)` escribe el árbol completo en un archivo. `cargar(ruta)` lee el archivo y devuelve un `ArbolDecision`. Lanza `ValueError` con un mensaje claro si el archivo no existe, no se puede leer, está vacío o tiene un formato incorrecto |

### InterfazArbol
**Responsabilidad:** la interfaz gráfica con tkinter. Solo muestra información y llama a los métodos de las otras clases; no contiene la lógica del árbol ni lee archivos por su cuenta.

| | |
|---|---|
| Atributos | `ventana`, `style`, `arbol` (ArbolDecision), `gestor` (GestorArchivo), `rutaArchivo` (archivo donde se guarda), `frameActual`, `lblTexto`, `btnSi`, `btnNo` |
| Métodos | `iniciar()`, `cambiarFrame()`, `mostrarPortada()`, `empezarJuego()`, `mostrarNodo()`, `responder()`, `cargarArchivo()`, `reiniciarPartida()`, `acerto()` y `fallo()` |

### Funciones auxiliares
- `arbolPorDefecto()` crea el árbol inicial: ¿Es un animal? → Sí: Perro, No: Computadora.
- `cargarArbol(gestor)` intenta cargar `Arbol.txt` al abrir la aplicación. Si no existe o está dañado, devuelve el árbol por defecto y el texto del error.

## 3. Relación entre clases

- `InterfazArbol` **tiene** un `ArbolDecision` y un `GestorArchivo`, y los usa para responder a los botones.
- `ArbolDecision` **contiene** `Nodo`: guarda la raíz y el nodo actual.
- Cada `Nodo` referencia a otros dos `Nodo` (`si` y `no`), así que la estructura es recursiva.
- `GestorArchivo` **usa** `ArbolDecision` y `Nodo` para escribir y reconstruir el árbol.

## 4. Cómo se representa el árbol

Es un árbol binario de objetos `Nodo`. Un nodo de pregunta tiene sus dos hijos (`si` y `no`), y una hoja tiene los dos en `None` y representa una respuesta. El árbol por defecto tiene 3 nodos: una pregunta y dos hojas. Como cada pregunta tiene exactamente dos hijos, con R hojas el árbol tiene 2R − 1 nodos.

## 5. Cómo se recorre el árbol

`ArbolDecision` guarda en `actual` el nodo donde va la partida. Cada vez que el usuario presiona Sí o No, la interfaz llama a `responder(esSi)`, que mueve `actual` a `actual.si` o a `actual.no`. Cuando `terminado()` devuelve verdadero, `actual` es una hoja y la aplicación pregunta si el usuario pensaba en esa respuesta. `reiniciar()` vuelve `actual` a la raíz para una nueva partida.

## 6. Cómo se agrega una nueva pregunta y respuesta

Cuando la aplicación falla, `fallo()` pide al usuario tres datos: la respuesta correcta, una pregunta que la diferencie de la respuesta anterior, y si para la respuesta nueva la contestación a esa pregunta es Sí o No. Se valida que ninguno de los textos esté vacío. Después `aprender()` modifica la hoja actual en su lugar:

1. Guarda el texto viejo en un nodo `viejo` y la respuesta nueva en un nodo `nuevo`.
2. Cambia el texto de la hoja actual por la pregunta nueva, con lo que deja de ser hoja.
3. Si la respuesta para la nueva es Sí, `nuevo` va en `si` y `viejo` en `no`. Si es No, queda al revés.

Así el árbol crece en dos nodos por cada aprendizaje.

## 7. Cómo se guarda el árbol

Después de cada aprendizaje, `InterfazArbol` llama a `GestorArchivo.guardar(arbol, rutaArchivo)`. Esta función convierte el árbol a un diccionario con `Nodo.aDiccionario()`, de forma recursiva, y lo escribe como JSON con `json.dump` (UTF-8, sin escapar tildes ni ñ y con sangría para que sea legible). Si no se cargó ningún archivo, se guarda en `Arbol.txt`; si el usuario cargó uno, se guarda en ese mismo archivo. Si ocurre un error al guardar, se muestra un mensaje y el programa sigue funcionando.

## 8. Cómo se carga el árbol desde un archivo

El usuario escoge el archivo con el botón "Cargar árbol desde archivo". `GestorArchivo.cargar(ruta)` valida que exista, que se pueda leer y que no esté vacío. Después convierte el JSON en nodos con `Nodo.desdeDiccionario()`, que comprueba que cada nodo tenga texto y que ningún nodo tenga un solo hijo. Si algo falla, la interfaz muestra el mensaje del error y se continúa con el árbol actual. Al abrir la aplicación se intenta cargar `Arbol.txt` de la misma manera; si falla, se usa el árbol por defecto.

### Formato del archivo

```json
{
  "texto": "¿Es un animal?",
  "si": { "texto": "Perro", "si": null, "no": null },
  "no": { "texto": "Computadora", "si": null, "no": null }
}
```

## 9. Separación de responsabilidades

| Parte | Módulo | Clase | Qué hace |
|---|---|---|---|
| Lógica del árbol | `arbol.py` | `Nodo`, `ArbolDecision` | Estructura, recorrido y aprendizaje |
| Archivos | `archivos.py` | `GestorArchivo` | Guardar, cargar y validar |
| Interfaz | `interfaz.py` | `InterfazArbol` | Pantallas, botones, diálogos y mensajes |
| Programa principal | `main.py` | Ninguna | Arranca la aplicación |

Los botones solo llaman a métodos de la interfaz, y esos métodos usan `ArbolDecision` y `GestorArchivo`. Ninguna regla del juego está dentro de los botones.
