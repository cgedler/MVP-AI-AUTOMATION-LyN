# Requisitos y casos de uso del MVP AI Automation LyN

## Resumen

El MVP demuestra automatización de procesos comerciales,
procesamiento de documentos y consulta ejecutiva para una empresa simulada de
reformas. Su núcleo es una API FastAPI; n8n coordina los workflows y las
definiciones de WF-01, WF-02 y WF-03 integran Gemini.

## Casos de uso implementados o definidos

| ID | Caso de uso real | Estado observado |
| :--- | :--- | :--- |
| CU-01 | Captar solicitud comercial, registrar contacto/interacción y crear oportunidad | WF-01 está definido. |
| CU-02 | Calcular Lead Scoring, clasificar oportunidad y registrar notificación | Backend implementado. |
| CU-03 | Recibir PDF, extraer datos y actualizar documento | WF-02 definido. |
| CU-04 | Administrar proyectos y tareas | Endpoints y servicios presentes en FastAPI. |
| CU-05 | Registrar y consultar solicitudes/ejecuciones y gestionar errores | API implementada; WF-04 define watchdog y clasificación. |
| CU-06 | Consultar datos y generar reporte ejecutivo con IA | WF-03 definido. |
| CU-07 | Consultar estado de salud de FastAPI | `GET /health` implementado. |

## Requerimientos funcionales

| ID | Necesidad funcional | Estado observado |
| :--- | :--- | :--- |
| RF-01 | Recibir solicitudes comerciales mediante webhook y API | Workflow definido |
| RF-02 | Gestionar contactos, prospectos, clientes e interacciones evitando duplicados conforme a las reglas actuales | Implementado parcialmente; duplicidad de contactos controlada por email, no por teléfono |
| RF-03 | Crear y administrar oportunidades | Implementado |
| RF-04 | Extraer información comercial mediante IA | Definido en workflow |
| RF-05 | Calcular Lead Scoring | Implementado y probado |
| RF-06 | Registrar notificaciones para oportunidades prioritarias | Registro API implementado; entrega externa no demostrada |
| RF-07 | Recibir documentos PDF | Webhook definido en workflow |
| RF-08 | Extraer datos de facturas y presupuestos | Definido en workflow |
| RF-09 | Validar y almacenar datos documentales | API implementada; flujo n8n |
| RF-10 | Consultar proyectos y administrar tareas | Implementado |
| RF-11 | Generar reportes mediante IA | Definido en workflow |
| RF-12 | Evitar solicitudes de procesamiento duplicadas | Implementado por `evento_externo_id`; deduplicación de mensajes WhatsApp no confirmada |
| RF-13 | Registrar, consultar y actualizar solicitudes y ejecuciones | Endpoints implementados, incluido `GET /api/v1/procesamientos/ejecuciones` |
| RF-14 | Reprocesar operaciones fallidas de forma controlada | Parcial: actualiza estados |

## Requerimientos no funcionales

| ID | Categoría | Estado observado |
| :--- | :--- | :--- |
| RNF-01 | Modularidad | Separación API/servicios/repositorios/modelos/esquemas presente |
| RNF-02 | Integridad | Control de evento duplicado presente; carrera concurrente |
| RNF-03 | Seguridad de credenciales | Marcadores de posición en JSON; configuración real pendiente de validar. No se observa autenticación API |
| RNF-04 | Trazabilidad | UUID de solicitud/ejecución y correlation IDs presentes; propagación completa pendiente |
| RNF-05 | Recuperación | Clasificación y estados de error presentes; reejecución no confirmada |
| RNF-06 | Portabilidad | No se encontró manifiesto Docker Compose |
| RNF-07 | Calidad y pruebas | Pruebas backend presentes; E2E con PostgreSQL y workflows no acreditado |
| RNF-08 | Documentación y mantenimiento | Documentación presente |

## Límites importantes

- WhatsApp se representa mediante webhook; no se observa integración con la API
  oficial.
- La validación de `rol` en WF-03 no equivale a autenticación ni autorización.
- El archivo PDF se prepara y se registra su ruta, pero el código revisado no
  demuestra conservación del binario.
- FastAPI expone `GET /health`.
