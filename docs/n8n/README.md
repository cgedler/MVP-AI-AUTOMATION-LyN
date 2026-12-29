# Guía de Pruebas End-to-End — Workflows n8n + FastAPI + Gemini IA (Grupo LyN)

Este documento describe cómo importar, configurar y ejecutar las pruebas de integración de los **4 flujos de automatización (`WF-01` a `WF-04`)** desarrollados en **n8n**, conectados al backend **FastAPI / PostgreSQL** y potenciados con **Google Gemini (`gemini-3.5-flash-lite`)**.

---

## 📋 Prerrequisitos

1. **Backend FastAPI activo** escuchando en todas las interfaces para ser accesible desde Docker:
   ```bash
   fastapi dev app/main.py --host 0.0.0.0 --port 8000
   ```
2. **n8n activo en Docker** (puerto `5678`) con los 4 workflows importados desde la carpeta `n8n/`:
   * `wf-01-whatsapp-lead-scoring.json`
   * `wf-02-pdf-extraccion-ia.json`
   * `wf-03-agente-direccion.json`
   * `wf-04-error-handler.json`
3. **Configuración en n8n antes de probar:**
   * En los nodos HTTP Request hacia Gemini (`WF-01`, `WF-02`, `WF-03`), reemplazar `TU_GEMINI_API_KEY` por una API Key válida de Google AI Studio.
   * **Publicar/Activar (`Publish`)** los 4 workflows en el panel principal de n8n.
   * Verificar que en `Settings -> Error Workflow` de `WF-01`, `WF-02` y `WF-03` esté asignado `wf-04-error-handler`.

> **Nota sobre URLs de Webhook:**  
> * Si los workflows están **Publicados (`Active`)**, utilizar la ruta `/webhook/<path>`.  
> * Si se prueban manualmente desde el editor (*Test workflow*), utilizar `/webhook-test/<path>`.

---

## 🧪 1. WF-01: Captación WhatsApp → CRM + Gemini IA + Scoring + Ventas

Recibe un mensaje entrante de WhatsApp, normaliza datos, genera llave de deduplicación (`wa:<message_id>`), registra o recupera el contacto/prospecto, guarda la interacción, extrae parámetros con Gemini, evalúa el scoring determinista en FastAPI (`POST /api/v1/oportunidades/evaluar`), crea la oportunidad y dispara notificación automática si resulta `CALIFICADA`.

### Comando de prueba (`curl`)

```bash
curl -X POST http://localhost:5678/webhook-test/webhook/wa-reforma \
  -H "Content-Type: application/json" \
  -d '{
    "message_id": "wa-001",
    "name": "Ana Pérez",
    "phone": "+584120000000",
    "message": "Reforma integral piso 85m2, urge presupuesto"
  }'
```

### Respuesta esperada (`200 OK`)

```json
{
  "status": "ok",
  "correlation_id": "21",
  "id_contacto": "c2983ea1-aaed-445f-8f9c-9d746bef9a04",
  "id_oportunidad": "1ab42bbd-8442-4db2-b937-9dc225302ac1",
  "puntuacion": 100,
  "prioridad": "ALTA",
  "estado": "CALIFICADA",
  "notificacion_enviada": true
}
```
> *Guarda el `id_oportunidad` devuelto para asociar documentos en la prueba del `WF-02`.*

---

## 📄 2. WF-02: Extracción Multimodal de Presupuestos/Facturas PDF → IA → BD

Recibe un archivo binario PDF vía `multipart/form-data`, crea auditoría de solicitud y ejecución (`running`), registra el documento en FastAPI (`POST /api/v1/documentos/`), procesa el PDF en Base64 directamente con **Gemini Multimodal**, valida coherencia matemática de totales/impuestos, persiste los datos estructurados y cierra la ejecución (`completed` o `failed` en caso de error).

### Paso 2.1: Generar PDF de prueba (opcional)

```bash
python3 -c '
from reportlab.pdfgen import canvas
c = canvas.Canvas("presupuesto_prueba.pdf")
c.drawString(50, 750, "PRESUPUESTO NRO: PRE-2026-001")
c.drawString(50, 730, "Emisor: Reformas Integrales Caracas C.A.")
c.drawString(50, 710, "Cliente: Ana Perez | Fecha: 2026-12-28")
c.drawString(50, 680, "1. Demolicion y desescombro 85m2 - 1500.00")
c.drawString(50, 660, "2. Instalacion electrica y fontaneria - 3500.00")
c.drawString(50, 620, "Base Imponible: 5000.00 | IVA (16%): 800.00 | TOTAL: 5800.00 USD")
c.save()
'
```

### Paso 2.2: Comando de prueba (`curl`)
*(Reemplaza `id_oportunidad` por un UUID válido existente en la base de datos).*

```bash
curl -X POST http://localhost:5678/webhook-test/webhook/doc-pdf \
  -F "data=@/path/presupuesto_prueba.pdf;type=application/pdf" \
  -F "tipo_documento=presupuesto" \
  -F "id_oportunidad=1ab42bbd-8442-4db2-b937-9dc225302ac1" \
  -F "idempotency_key=pdf-test-001"
```

### Respuesta esperada (`200 OK`)

```json
{
  "status": "ok",
  "id_solicitud": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "id_ejecucion": "8b91c2d0-1122-4455-99aa-bcdef0123456",
  "id_documento": "047c1599-712e-4fb8-84f2-d514fb1de824",
  "estado_documento": "procesado",
  "total": 5800,
  "requiere_revision": false
}
```

### Prueba de rama de fallo (`422` / sin proyecto ni oportunidad)

```bash
curl -X POST http://localhost:5678/webhook-test/webhook/doc-pdf \
  -F "data=@presupuesto_prueba.pdf;type=application/pdf" \
  -F "tipo_documento=presupuesto" \
  -F "idempotency_key=pdf-test-error-001"
```
*El flujo captura el `422` de FastAPI, actualiza `registros_ejecucion` a `failed`, marca `solicitudes_procesamiento` como `error` y retorna HTTP `500` controlado.*

---

## 📊 3. WF-03: Agente Ejecutivo de Dirección (RAG Acotado + Citas)

Valida el rol del solicitante (`direccion`, `gerencia`, `admin`), consulta en paralelo y de forma acotada los endpoints `GET /proyectos/`, `GET /documentos/` y `GET /oportunidades/`, sintetiza un reporte ejecutivo con Gemini citando explícitamente los UUIDs auditados y señalando datos faltantes sin alucinaciones.

### Paso 3.1: Cargar datos semilla de demostración (opcional)

```bash
psql -U <usuario_pg> -d <base_datos> -f seed_demo_lyn.sql
```

### Paso 3.2: Comando de prueba (`curl`)

```bash
curl -X POST http://localhost:5678/webhook-test/webhook/agente-direccion \
  -H "Content-Type: application/json" \
  -d '{
    "pregunta": "Genera un reporte ejecutivo de las oportunidades calificadas y documentos procesados hasta la fecha.",
    "rol": "direccion",
    "rango_fechas": {
      "desde": "2026-12-01",
      "hasta": "2026-12-31"
    }
  }'
```

### Respuesta esperada (`200 OK`)

```json
{
  "status": "ok",
  "agente": "wf-03-agente-direccion",
  "rol_solicitante": "direccion",
  "pregunta": "Genera un reporte ejecutivo de las oportunidades calificadas y documentos procesados hasta la fecha.",
  "reporte_ejecutivo": {
    "resumen_ejecutivo": "Se presenta el reporte ejecutivo con un total de 5 oportunidades registradas y 5 documentos procesados en el sistema para Grupo LyN.",
    "hallazgos_clave": [
      "Existen 3 oportunidades en estado CALIFICADA asociadas a los IDs [id_oportunidad: 1ab42bbd-8442-4db2-b937-9dc225302ac1]...",
      "Existen 2 oportunidades en estado GANADA asociadas a los IDs [id_oportunidad: 55555555-5555-5555-5555-555555555501]..."
    ],
    "metricas_resumen": {
      "total_oportunidades": 5,
      "oportunidades_calificadas": 3,
      "oportunidades_ganadas": 2,
      "total_documentos": 5,
      "documentos_procesados": 4,
      "documentos_revision_manual": 1
    },
    "citas_utilizadas": [
      "id_oportunidad: 1ab42bbd-8442-4db2-b937-9dc225302ac1",
      "id_documento: 047c1599-712e-4fb8-84f2-d514fb1de824"
    ],
    "datos_faltantes": []
  },
  "fuentes_auditadas": {
    "proyectos": ["66666666-6666-6666-6666-666666666601", "66666666-6666-6666-6666-666666666602"],
    "documentos": ["047c1599-712e-4fb8-84f2-d514fb1de824", "..."],
    "oportunidades": ["1ab42bbd-8442-4db2-b937-9dc225302ac1", "..."]
  },
  "generado_en": "2026-12-28T22:49:21.514Z"
}
```

---

## 🛡️ 4. WF-04: Resiliencia, Error Handler Global y Watchdog (`wf-04-error-handler`)

Opera en dos carriles independientes sin Webhook HTTP:

1. **Carril Reactivo (`Error Trigger`):** Captura excepciones no controladas en `WF-01`, `WF-02` o `WF-03`, clasifica el código HTTP y marca la solicitud en FastAPI como `pendiente_reintento` (solo en errores transitorios `429`, `5xx`, `timeout`) o `error_definitivo` (en `400`/`422`).
2. **Carril Watchdog (`Schedule Trigger` cada 5 min):** Verifica disponibilidad en `GET /api/v1/health`, consulta `GET /api/v1/procesamientos/ejecuciones` y recupera ejecuciones interrumpidas en estado `running` por más de 5 minutos.

### Prueba manual del Watchdog (Simulación de ejecución zombi)

1. Insertar una ejecución atascada en PostgreSQL:
   ```sql
   INSERT INTO solicitudes_procesamiento (id_solicitud, evento_externo_id, tipo_evento, origen, estado)
   VALUES ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'test-zombi-001', 'extraccion_pdf', 'n8n-wf-02', 'procesando');

   INSERT INTO registros_ejecucion (id_ejecucion, id_solicitud, numero_intento, estado, fecha_inicio)
   VALUES ('cccccccc-cccc-cccc-cccc-cccccccccccc', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 1, 'running', NOW() - INTERVAL '20 minutes');
   ```
2. Ejecutar manualmente `wf-04-error-handler` desde n8n (*Test workflow*) o esperar el ciclo de 5 minutos.
3. Verificar vía `GET /api/v1/procesamientos/ejecuciones` que `cccccccc-cccc-cccc-cccc-cccccccccccc` pasó a `estado: "failed"` y su solicitud asociada pasó a `estado: "pendiente_reintento"`.
