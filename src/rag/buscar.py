import chromadb
from chromadb.utils import embedding_functions
from src.rag.cargar_documentos import cargar_pdfs, dividir_documentos

# Carpeta donde se guarda la memoria y nombre de la colección
CARPETA_CHROMA = "data/chroma_db"
NOMBRE_COLECCION = "nexus_documentos"

def crear_base():
    print("=== Nexus-Agent - Buscador ===")

    # 1. Cargar los PDFs con TU cargador
    docs = cargar_pdfs()
    if not docs:
        print("No hay documentos para buscar.")
        return None, None

    # 2. Dividir en chunks con TU splitter (1000 / 200)
    chunks = dividir_documentos(docs)

    # 3. Crear el modelo que convierte texto a números (embeddings)
    # Es gratis y corre en tu PC, no necesita internet después de descargarlo
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    # 4. Abrir ChromaDB y guardarlo en data/chroma_db para que no se borre
    client = chromadb.PersistentClient(path=CARPETA_CHROMA)
    coleccion = client.get_or_create_collection(
        name=NOMBRE_COLECCION,
        embedding_function=embedding_fn
    )

    # 5. Guardar solo si está vacía, para no duplicar
    if coleccion.count() == 0:
        print("Guardando chunks en ChromaDB...")
        coleccion.add(
            documents=[c.page_content for c in chunks],
            metadatas=[c.metadata for c in chunks],
            ids=[f"chunk-{i}" for i in range(len(chunks))]
        )
        print(f"Guardados {len(chunks)} chunks.")
    else:
        print(f"La colección ya tenía {coleccion.count()} chunks, no se duplicó.")

    return coleccion, embedding_fn

def preguntar(coleccion, pregunta):
    print(f"\nPregunta: {pregunta}\n")
    resultados = coleccion.query(
        query_texts=[pregunta],
        n_results=3
    )
    for i in range(len(resultados["documents"][0])):
        texto = resultados["documents"][0][i]
        meta = resultados["metadatas"][0][i]
        fuente = meta.get("source", "desconocido")
        pagina = meta.get("page", 0) + 1
        print(f"--- Resultado {i+1} | Fuente: {fuente} | Página: {pagina} ---")
        print(texto[:600])
        print()

if __name__ == "__main__":
    coleccion, _ = crear_base()
    if coleccion:
        preguntar(coleccion, "¿Qué tipo de actividad es la Fase 2?")