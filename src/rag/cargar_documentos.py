import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

CARPETA_DOCUMENTOS = "data/documentos"

def cargar_pdfs():
    documentos = []
    if not os.path.exists(CARPETA_DOCUMENTOS):
        os.makedirs(CARPETA_DOCUMENTOS)
        print("Se creo la carpeta data/documentos")
        print("Mete ahi un PDF de la UNAD y vuelve a correr.")
        return []
    archivos = [f for f in os.listdir(CARPETA_DOCUMENTOS) if f.endswith(".pdf")]
    if not archivos:
        print("No hay PDFs en data/documentos.")
        return []
    for archivo in archivos:
        ruta = os.path.join(CARPETA_DOCUMENTOS, archivo)
        print(f"Cargando: {archivo}...")
        loader = PyPDFLoader(ruta)
        docs = loader.load()
        documentos.extend(docs)
        print(f"  -> {len(docs)} paginas cargadas")
    return documentos

def dividir_documentos(documentos):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documentos)
    print(f"Total de pedazos: {len(chunks)}")
    return chunks
if __name__ == "__main__":
 print("=== Nexus-Agent - Cargador ===")
 docs = cargar_pdfs()
 if docs:
        chunks = dividir_documentos(docs)
        print("Primer pedazo:")
        print(chunks[0].page_content[:500])
        print("Listo! El RAG ya puede leer tus PDFs.")