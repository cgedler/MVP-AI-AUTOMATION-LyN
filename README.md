# MVP AI Automation LyN

Plataforma demostrativa de automatización empresarial para una empresa
simulada de reformas y arquitectura. Integra una API REST con workflows de
n8n, persistencia en PostgreSQL y flujos de análisis con IA generativa.

> **Estado:** Las rutas del backend y los archivos de workflows están en el repositorio.

## Objetivo

Mostrar, en un alcance acotado, cómo coordinar procesos comerciales y
operativos mediante:

- API REST modular con Python y FastAPI.
- Persistencia relacional en PostgreSQL.
- Automatizaciones e integración de servicios con n8n.
- Uso de Google Gemini en workflows de análisis de solicitudes, extracción de
  documentos y generación de reportes.
- Registro de solicitudes y ejecuciones para apoyar la trazabilidad y el
  manejo de errores.

## Arquitectura

![Diagrama conceptual de infraestructura del MVP](docs/diagrams/infrastructure.jpeg)

El diagrama ilustra la arquitectura objetivo del MVP; no representa una
garantía de que todas las integraciones externas estén desplegadas. En
particular, el canal de WhatsApp se simula mediante un webhook y no se integra
la API oficial.

| Componente | Responsabilidad |
| :--- | :--- |
| **FastAPI** | Endpoints REST, validaciones y lógica de negocio. |
| **n8n** | Orquestación de los workflows y comunicación con la API. |
| **PostgreSQL** | Persistencia de contactos, oportunidades, proyectos, documentos y ejecuciones. |
| **Gemini** | Análisis de texto y documentos, y generación de reportes desde los workflows que lo integran. |

## Funcionalidades principales

### Gestión comercial

- Crear y consultar contactos, prospectos, clientes e interacciones.
- Registrar y administrar oportunidades comerciales.
- Calcular Lead Scoring determinista y asignar prioridad/estado.
- Registrar notificaciones asociadas a oportunidades.

### Documentos

- Administrar metadatos de documentos y asociarlos a oportunidades o proyectos.
- Guardar datos estructurados extraídos de documentos.
- WF-02 define recepción de PDF, extracción con Gemini y validación de datos.

### Proyectos y procesamiento

- Administrar proyectos y tareas relacionadas.
- Registrar solicitudes de procesamiento y ejecuciones.
- Consultar ejecuciones, actualizar estados y detectar ejecuciones prolongadas
  mediante el workflow de manejo de errores.

## Workflows n8n

Los archivos de workflow están en [`n8n/`](n8n/). El estado mostrado es el valor
`active` incluido en cada JSON del repositorio; puede diferir del estado de una
instancia n8n después de importarlos.

| Workflow | Propósito | Estado en el JSON |
| :--- | :--- | :--- |
| `wf-01-whatsapp-lead-scoring.json` | Recibir una solicitud comercial, analizarla y crear una oportunidad. | Inactivo (`active: false`) |
| `wf-02-pdf-extraccion.json` | Recibir un PDF, extraer datos y registrar el resultado. | Inactivo (`active: false`) |
| `wf-03-agente-direccion.json` | Consultar datos y generar un reporte ejecutivo. | Inactivo (`active: false`) |
| `wf-04-error-handler.json` | Clasificar fallos y supervisar ejecuciones. | Activo según el JSON (`active: true`) |

Los workflows que llaman a Gemini contienen un marcador de posición para la
clave. Configura las credenciales en el entorno n8n antes de probarlos.

## API

La API está versionada bajo `/api/v1`. Sus módulos principales son:

| Recurso | Ruta base |
| :--- | :--- |
| Contactos, prospectos y clientes | `/api/v1/contactos` |
| Oportunidades y notificaciones | `/api/v1/oportunidades` |
| Documentos y datos extraídos | `/api/v1/documentos` |
| Proyectos y tareas | `/api/v1/proyectos` |
| Solicitudes y ejecuciones | `/api/v1/procesamientos` |
| Estado del servicio | `GET /health` |

Al iniciar el backend, la documentación OpenAPI está disponible en
[`http://localhost:8000/docs`](http://localhost:8000/docs).

## Tecnologías

- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy y Alembic.
- **Base de datos:** PostgreSQL.
- **Automatización:** n8n.
- **IA generativa:** Google Gemini desde workflows n8n.
- **Pruebas:** pytest.

## Ejecución local del backend

### Requisitos

- Python y pip.
- Una instancia PostgreSQL con una base de datos creada.
- Las dependencias listadas en [`backend/requirements.txt`](backend/requirements.txt).

### Instalación y configuración

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows PowerShell, activa el entorno con
`.venv\Scripts\Activate.ps1` en lugar de `source`.

Crea `backend/.env` (no lo subas al repositorio) y configura la conexión:

```dotenv
DATABASE_URL=postgresql+psycopg://usuario:contraseña@localhost:5432/mvp_ai_automation_lyn
```

Aplica las migraciones e inicia la API desde el directorio `backend/`:

```bash
alembic upgrade head
fastapi dev app/main.py --host 0.0.0.0 --port 8000
```

Verifica el servicio en `http://localhost:8000/health` y abre
`http://localhost:8000/docs` para consultar la API.

### Pruebas

Desde la raíz del repositorio, después de instalar las dependencias en
`backend/.venv`:

```bash
cd backend && .venv/bin/python -m pytest
```

Las pruebas cubren esquemas, repositorios, servicios y algunas rutas HTTP; la
guía de pruebas del backend detalla su alcance.

## Ejecución de workflows

Importa los archivos JSON de [`n8n/`](n8n/) en una instancia n8n y configura
una URL de FastAPI accesible desde esa instancia. Los workflows usan una URL de
backend preconfigurada para un entorno de contenedores, por lo que puede ser
necesario ajustarla según la red local.

La guía de integración está en [`docs/n8n/README.md`](docs/n8n/README.md). Antes
de seguirla, verifica que nombres de archivo, rutas y configuración coincidan
con los artefactos actuales del repositorio.

## Alcance y limitaciones conocidas

- La entrada tipo WhatsApp es una simulación por webhook; no usa la API oficial.
- La detección de contactos duplicados del backend se basa en email.
- El backend registra notificaciones.
- WF-02 registra metadatos y una ruta de archivo.
- WF-04 puede actualizar estados a `pendiente_reintento`.

## Documentación

- [Resumen de requisitos y casos de uso](docs/analisis/README.md)
- [Guía de pruebas del backend](backend/docs/pruebas_backend.md)
- [Guía de workflows n8n](docs/n8n/README.md)
- [Modelo entidad-relación](docs/diagrams/er-modelo.svg)
- [Diagrama de infraestructura](docs/diagrams/infrastructure.jpeg)

## Estructura del repositorio

```text
backend/         API FastAPI, modelos, servicios, migraciones y pruebas
n8n/             Definiciones JSON de workflows y archivos de prueba
database/        Esquema SQL de referencia
docs/            Arquitectura, análisis, pruebas y diagramas
```
