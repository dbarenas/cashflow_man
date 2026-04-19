# Cash Flow OS

**Cash Flow OS** es un framework basado en **Arquitectura Hexagonal** concebido para la inteligencia de liquidez de clase ejecutiva. Provee una infraestructura rigurosa para ingerir, normar, proyectar y gestionar los eventos que alteran el flujo de caja en cualquier negocio industrial, independientemente de qué fuente alimente la información.

## 🚀 La Filosofía Principal: Code-as-Prompt

Una particularidad del sistema es su capacidad de ejecución paralela. Los dominios clave del pipeline (como `D2: Normalización` y `D4: Inteligencia`) soportan interfaces duales:
1. **Puerto de Python Determinista:** Adaptadores que ejecutan código clásico sobre esquemas limpios y fiables (Ej. extraer data de un Excel de SAP).
2. **"Code as Prompt" (LLM Agent):** Usando el paradigma de que las reglas de negocio pueden modelarse simultáneamente como código o como *prompts* estandarizados. A través de un `Dispatcher`, la misma función ejecutada sobre datos desestructurados enruta la ejecución a un proxy gestionado por LLMs utilizando archivos explícitos versionados (Ej. `/prompts/intelligence_v1.md`).

---

## 🏗 Arquitectura de los 5 Dominios

El flujo de información atraviesa secuencialmente una cadena de 5 dominios interconectados, estandarizándose en un contrato base.

### 1. D1 · Ingesta (Ingestion)
La capa perimetral que recibe datos crudos, ya sean PDFs analizados con OCR, correos de proveedores, notificaciones de bancos o exportaciones `.csv` de un ERP tradicional. Filtra si es un "evento de caja" o ruido informático.

### 2. D2 · Normalización (Normalization)
Mapea el estrato sucio hacia un contrato Pydantic blindado y canónico llamado **`CFEntry`**.
Todo lo que cruza de forma limpia avanza a la inteligencia. Este modelo exige importes absolutos, dirección (entrada/salida), fechas rigurosas y contrapartes explícitas.

### 3. D3 · Motor (Engine)
Recibe secuencias históricas y futuras de `CFEntry`, evalúa las distancias matemáticas y crea la "Proyección". No se limita a una suma; calcula distancias estructurales (Runway), estrés de proveedores y desfases temporales.

### 4. D4 · Inteligencia (Intelligence)
La capa analítica. Ingiere el reporte del motor para levantar "Alertas Ejecutivas" (Peligros sobre gaps inminentes de cobertura de nóminas, oportunidades de *Confirming* u optimización de "Pronto Pago").

### 5. D5 · Visualización (Visualization)
El orquestador visual para el usuario final (C-levels, Directores de Finanzas). Un Backend apoyado en FastAPI renderiza un dashboard HTML/JS nativo. 

---

## 📁 Estructura del Directorio

```text
cashflow_os/
├── contracts/
│   └── models.py                 # Contrato Canónico Universal (CFEntry)
├── demo/
│   └── end_to_end_demo.py        # 🚀 Pipeline ejecutable desde terminal
├── domains/
│   ├── d1_ingestion/
│   ├── d2_normalization/
│   │   ├── ports.py              # Interfaz de Extracción (NormalizerPort)
│   │   ├── deterministic.py      # Adaptador nativo Python
│   │   ├── code_as_prompt.py     # Adaptador vía Mock/LLM
│   │   └── dispatcher.py         # Enrutador basado en calidad del dato
│   ├── d3_engine/
│   ├── d4_intelligence/
│   │   └── (... misma estructura dual Dispatcher/Port que el D2)
│   └── d5_visualization/
│       └── app.py                # Backend del Dashboard (FastAPI)
├── prompts/
│   ├── ingestion_v1.md
│   ├── normalizer_v1.md          # Reglas del adaptador LLM del D2
│   ├── engine_v1.md
│   ├── intelligence_v1.md        # Reglas matemáticas y ejecutivas D4
│   └── visualization_v1.md       
├── scripts/
│   ├── deploy.sh                 # Runner unificado
│   └── security_check.sh         # Análisis estático de Bandit
├── static/
│   └── index.html                # Interfaz de usuario (Dark GUI)
├── tests/
│   └── test_normalization.py     # Suite automatizada (Pytest)
└── requirements.txt              # Dependencias
```

---

## 🛠️ Cómo Inicializar el Entorno

El código ha sido configurado para ser plug-and-play. Contiene herramientas de pruebas estáticas para validación de arquitectura, un dashboard front-end reactivo y un script en consola de prueba para visualizar cómo interactúan las partes.

### Requisitos previos
- Tener instalado `python 3.9` o superior.

### 1. Activar el Entorno Local
Ingresa al directorio de Cash Flow OS y despliega las dependencias.

```bash
cd /ruta/hacia/cashflow_os
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=$(pwd)/..
```

### 2. Correr el Demo en Terminal (Recomendado)
Puedes presenciar toda la orquestación (Desde el Email Desestructurado -> Pydantic Models -> Motor Matemático -> Ejecución LLM Inteligente).
```bash
python demo/end_to_end_demo.py
```

### 3. Levantar las Pruebas Unitarias y Auditoría de Seguridad
Verifica que todo cumpla los estándares algorítmicos.
```bash
./scripts/deploy.sh
```

*(El sistema reportará resultados positivos del linter Pydantic y un análisis B104 verificado mediante Bandit sobre FastAPI).*

### 4. Lanzar la Visualización Frontend Intergenerativa (D5)
Inicia la capa gráfica donde puedes interactuar con el *Mockup* del panel ejecutivo interactivo y pasar Prompts directamente contra el orquestador principal D2.

```bash
cd domains/d5_visualization
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```
Abre en tu navegador favorito: `http://127.0.0.1:8000`.
