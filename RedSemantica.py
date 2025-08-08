import networkx as nx
import matplotlib.pyplot as plt
import unicodedata
# === Clases ===


def normalizar(texto):
    return unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('utf-8').lower()

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.relaciones = []

    def agregar_relacion(self, tipo, nodo_destino):
        self.relaciones.append((tipo, nodo_destino))

class RedSemantica:
    def __init__(self):
        self.nodos = {}


class RedSemantica:
    def __init__(self):
        self.nodos = {}

    def agregar_concepto(self, nombre):
        clave = normalizar(nombre)
        if clave not in self.nodos:
            self.nodos[clave] = Nodo(nombre)
        return self.nodos[clave]




    def agregar_relacion(self, origen, tipo, destino):
        nodo_origen = self.agregar_concepto(origen)
        nodo_destino = self.agregar_concepto(destino)
        nodo_origen.agregar_relacion(tipo, nodo_destino)

    def consultar_concepto(self, concepto):
        normalizado = normalizar(concepto)
        coincidencias = {k: v for k, v in self.nodos.items() if normalizar(k) == normalizado}

        if not coincidencias:
            print(f"❌ El concepto '{concepto}' no se encontró en la red.")
            print("¿Querías decir alguno de estos?")
            for k in self.nodos.keys():
                if normalizar(concepto) in normalizar(k):
                    print(f" - {k}")
            return

        for nombre, nodo in coincidencias.items():
            print(f"\n🔎 Concepto: {nombre}")
            for tipo, destino in nodo.relaciones:
                print(f" - [{tipo}] → {destino.nombre}")
            # Mostrar imagen de sus relaciones
            self.graficar_concepto(nombre)

    def graficar_concepto(self, concepto):
        G = nx.DiGraph()
        if concepto not in self.nodos:
            return

        nodo = self.nodos[concepto]
        G.add_node(nodo.nombre)

        for tipo, destino in nodo.relaciones:
            G.add_node(destino.nombre)
            G.add_edge(nodo.nombre, destino.nombre, label=tipo)

        pos = nx.spring_layout(G)
        plt.figure(figsize=(10, 6))
        nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2500, font_size=10, arrows=True)
        edge_labels = nx.get_edge_attributes(G, 'label')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='green')
        plt.title(f"Relaciones de: {concepto}", fontsize=14)
        plt.axis('off')
        plt.show()

        
    def visualizar_red(self, guardar_imagen=False):
        G = nx.DiGraph()
        for origen, nodo in self.nodos.items():
            for tipo, destino in nodo.relaciones:
                G.add_edge(origen, destino.nombre, label=tipo)

        plt.figure(figsize=(18, 12))
        pos = nx.spring_layout(G, k=0.5, seed=42)

        nx.draw_networkx_nodes(G, pos, node_size=2500, node_color='lightblue')
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold')
        nx.draw_networkx_edges(G, pos, edge_color='gray', arrows=True, arrowstyle='-|>')
        etiquetas = nx.get_edge_attributes(G, 'label')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=etiquetas, font_color='green', font_size=9)

        plt.title("Red Semántica de Inteligencia Artificial", fontsize=16)
        plt.axis('off')
        plt.show()



# === Construcción de la red ===

def construir_red():
    red = RedSemantica()
    red.agregar_relacion("Inteligencia Artificial", "incluye", "Aprendizaje Automático")
    red.agregar_relacion("Inteligencia Artificial", "incluye", "Visión por Computadora")
    red.agregar_relacion("Inteligencia Artificial", "incluye", "Procesamiento de Lenguaje Natural")
    red.agregar_relacion("Inteligencia Artificial", "incluye", "Robótica")
    red.agregar_relacion("Inteligencia Artificial", "incluye", "Sistemas Expertos")
    red.agregar_relacion("Aprendizaje Automático", "se divide en", "Aprendizaje Supervisado")
    red.agregar_relacion("Aprendizaje Automático", "se divide en", "Aprendizaje No Supervisado")
    red.agregar_relacion("Aprendizaje Automático", "se divide en", "Aprendizaje por Refuerzo")
    red.agregar_relacion("Aprendizaje Supervisado", "utiliza", "Clasificación")
    red.agregar_relacion("Aprendizaje Supervisado", "utiliza", "Regresión")
    red.agregar_relacion("Aprendizaje No Supervisado", "utiliza", "Clustering")
    red.agregar_relacion("Aprendizaje No Supervisado", "utiliza", "Reducción de Dimensiones")
    red.agregar_relacion("Aprendizaje por Refuerzo", "interactúa con", "Agente - Entorno")
    red.agregar_relacion("Agente - Entorno", "aprende mediante", "Recompensas y Castigos")
    red.agregar_relacion("Clasificación", "usa", "Árboles de Decisión")
    red.agregar_relacion("Clasificación", "usa", "Redes Neuronales")
    red.agregar_relacion("Clasificación", "usa", "SVM")
    red.agregar_relacion("Regresión", "usa", "Regresión Lineal")
    red.agregar_relacion("Regresión", "usa", "Regresión Logística")
    red.agregar_relacion("Clustering", "usa", "K-Means")
    red.agregar_relacion("Clustering", "usa", "DBSCAN")
    red.agregar_relacion("Reducción de Dimensiones", "incluye", "PCA")
    red.agregar_relacion("Reducción de Dimensiones", "incluye", "t-SNE")
    red.agregar_relacion("Redes Neuronales", "incluye", "Perceptrón Multicapa")
    red.agregar_relacion("Redes Neuronales", "incluye", "Redes Convolucionales")
    red.agregar_relacion("Redes Neuronales", "incluye", "Redes Recurrentes")
    red.agregar_relacion("Visión por Computadora", "utiliza", "Detección de Objetos")
    red.agregar_relacion("Visión por Computadora", "utiliza", "Reconocimiento Facial")
    red.agregar_relacion("Visión por Computadora", "utiliza", "Segmentación de Imágenes")
    red.agregar_relacion("Procesamiento de Lenguaje Natural", "incluye", "Análisis de Sentimientos")
    red.agregar_relacion("Procesamiento de Lenguaje Natural", "incluye", "Traducción Automática")
    red.agregar_relacion("Procesamiento de Lenguaje Natural", "incluye", "Chatbots")
    red.agregar_relacion("Procesamiento de Lenguaje Natural", "usa", "Modelos de Lenguaje")
    red.agregar_relacion("Modelos de Lenguaje", "ejemplos", "GPT")
    red.agregar_relacion("Modelos de Lenguaje", "ejemplos", "BERT")
    red.agregar_relacion("Robótica", "usa", "Percepción")
    red.agregar_relacion("Robótica", "usa", "Planificación")
    red.agregar_relacion("Robótica", "usa", "Control")
    red.agregar_relacion("Sistemas Expertos", "se basan en", "Reglas")
    red.agregar_relacion("Sistemas Expertos", "usan", "Motor de Inferencia")
    red.agregar_relacion("Motor de Inferencia", "técnica", "Encadenamiento hacia adelante")
    red.agregar_relacion("Motor de Inferencia", "técnica", "Encadenamiento hacia atrás")
    return red


# === Interfaz interactiva por consola ===

def menu():
    red = construir_red()

    while True:
        print("\n🔍 MENÚ DE RED SEMÁNTICA IA")
        print("1. Consultar concepto")
        print("2. Mostrar visualización")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            concepto = input("Ingrese el concepto a consultar: ")
            red.consultar_concepto(concepto)
        elif opcion == "2":
            red.visualizar_red(guardar_imagen=False)
        elif opcion == "3":
            print("👋 Saliendo del sistema.")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")

# Ejecutar menú
if __name__ == "__main__":
    menu()

