# Nexus Agent 🧠

Sistema multi-agente con IA sobre arquitectura Cell-Based para apoyo académico, programación y atención al usuario.

## ¿Qué es Nexus Agent?

Nexus Agent es un sistema donde un Agente Orquestador recibe la petición del usuario y la delega al agente especialista correcto. Cada agente vive aislado en su propia Cell, por lo que si una Cell falla, las demás siguen operando.

Esto garantiza alta disponibilidad, escalabilidad y aislamiento de errores, mismo principio usado por bancos y sistemas de gran escala.

## Arquitectura

Usuario -> Agente Orquestador
  ├── Cell Académica -> Agente Académico (RAG sobre documentos)
  ├── Cell Programación -> Agente Programador (explica y revisa código)
  └── Cell Negocio -> Agente de Negocio (atención y gestión)

## Agentes

1.  *Agente Académico:* Responde con base en guías, rúbricas y documentos oficiales usando RAG. Siempre cita la fuente.
2.  *Agente Programador:* Explica código, detecta errores y propone mejoras.
3.  *Agente de Negocio:* Simula atención al cliente, responde dudas y organiza información.

## Stack Tecnológico

*   *Lenguaje:* Python 3.11+
*   *Orquestación:* LangGraph
*   *LLM:* OpenAI API / Ollama (modelos locales)
*   *RAG:* ChromaDB + Embeddings
*   *API:* FastAPI
*   *Arquitectura:* Cell-Based Architecture

## Estado del Proyecto

- [x] Fase 0: Estructura y documentación
- [ ] Fase 1: Agente Académico con RAG
- [ ] Fase 2: Sistema Multi-Agente con LangGraph
- [ ] Fase 3: Aislamiento por Cells y pruebas de fallo
- [ ] Fase 4: Frontend y despliegue

## Autor

Jesús Harvey Bernal López - Ingeniería de Sistemas
Proyecto de grado y portafolio profesional.
