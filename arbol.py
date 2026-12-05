"""Módulo del árbol: nodos del árbol de decisión y lógica del juego."""


# === INICIO Árbol POO ===
class Nodo:
    def __init__(self, texto, si=None, no=None):
        """
        Funcionalidad: Crea un nodo del árbol de decisión
        Entrada: texto (pregunta o respuesta), si (Nodo), no (Nodo)
        Salida: Nodo
        """
        self.texto = texto
        self.si = si
        self.no = no

    def esHoja(self):
        """
        atomo en el arbol binario del profe
        Funcionalidad: Indica si el nodo es una respuesta final
        Entrada: Ninguna
        Salida: True si no tiene hijos, False en otro caso
        """
        if self.si==None and self.no== None:
            return True
        return False

    def aDiccionario(self):
        """
        Funcionalidad: Convierte el nodo y todos sus descendientes a diccionario
        Entrada: Ninguna
        Salida: Diccionario con las claves texto, si y no
        """
        siDic = None
        noDic = None
        if self.si is not None:
            siDic = self.si.aDiccionario()
        if self.no is not None:
            noDic = self.no.aDiccionario()
        return {"texto": self.texto, "si": siDic, "no": noDic}


    def desdeDiccionario(self, datos):
        """
        Funcionalidad: Llena este nodo y todos sus descendientes desde un diccionario
        Entrada: datos (diccionario con las claves texto, si y no)
        Salida: Ninguna
        """
        # === INICIO Validación del contenido del archivo ===
        if not isinstance(datos["texto"], str) or datos["texto"].strip() == "":
            raise ValueError("Un nodo tiene el texto vacío o inválido")
        if (datos["si"] is None) != (datos["no"] is None):
            raise ValueError("Un nodo de pregunta debe tener sus dos hijos")
        # === FIN Validación del contenido del archivo ===
        self.texto = datos["texto"]
        self.si = None
        self.no = None
        if datos["si"] is not None:
            self.si = Nodo("")
            self.si.desdeDiccionario(datos["si"])
        if datos["no"] is not None:
            self.no = Nodo("")
            self.no.desdeDiccionario(datos["no"])


class ArbolDecision:
    def __init__(self, raiz):
        """
        Funcionalidad: Crea el árbol y deja el juego en la raíz
        Entrada: raiz (Nodo)
        Salida: ArbolDecision
        """
        self.raiz = raiz
        self.actual = raiz

    def reiniciar(self):
        """
        Funcionalidad: Vuelve a la primera pregunta
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.actual = self.raiz

    def responder(self, esSi):
        """
        Funcionalidad: Avanza al hijo sí o no del nodo actual
        Entrada: esSi (True para sí, False para no)
        Salida: Ninguna
        """
        if not self.actual.esHoja():
            if esSi:
                self.actual = self.actual.si
            else:
                self.actual = self.actual.no

    def terminado(self):
        """
        Funcionalidad: Indica si ya se llegó a una respuesta final
        Entrada: Ninguna
        Salida: True si el nodo actual es hoja
        """
        return self.actual.esHoja()

    def aprender(self, nuevaRespuesta, pregunta, esSiParaNueva):
        """
        Funcionalidad: Convierte la hoja actual en una pregunta nueva
        Entrada: nuevaRespuesta (texto), pregunta (texto que las distingue),
                 esSiParaNueva (True si la respuesta nueva va en el sí)
        Salida: Ninguna
        """
        viejo = Nodo(self.actual.texto)
        nuevo = Nodo(nuevaRespuesta)
        self.actual.texto = pregunta
        if esSiParaNueva:
            self.actual.si = nuevo
            self.actual.no = viejo
        else:
            self.actual.si = viejo
            self.actual.no = nuevo

    def _contarNodosRec(self, nodo):
        """
        Funcionalidad: Cuenta recursivamente los nodos de un subárbol
        Entrada: nodo (Nodo o None)
        Salida: Entero con la cantidad de nodos
        """
        if nodo== None:
            return 0
        return 1 + self._contarNodosRec(nodo.si) + self._contarNodosRec(nodo.no)


def arbolPorDefecto():
    """
    Funcionalidad: Crea el árbol inicial del juego
    Entrada: Ninguna
    Salida: ArbolDecision
    """
    return ArbolDecision(Nodo("¿Es un animal?", Nodo("Perro"), Nodo("Computadora")))
# === FIN Árbol POO ===
