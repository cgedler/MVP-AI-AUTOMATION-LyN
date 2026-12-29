# Matriz de casos de prueba del backend

Casos derivados de la implementación visible en `app/schemas`, `app/repositories`,
`app/services` y `app/api`. Cada función de prueba incluye su ID en el nombre y
en su docstring.

| ID | Tipo | Descripción | Entrada | Resultado esperado |
| :--- | :--- | :--- | :--- | :--- |
| SCH-CON-01 | Límite | Valida ContactoCreate con longitudes mínimas y máximas admitidas. | nombre de 1 carácter, teléfono de 50 caracteres y correo válido. | Esquema válido; conserva los valores. |
| SCH-CON-02 | Inválido | Rechaza nombre vacío y correo con formato inválido. | `nombre=""` y `email="no-es-correo"`. | Pydantic lanza `ValidationError`. |
| SCH-DOC-01 | Normal / Inválido | Acepta documento ligado a oportunidad y rechaza documento sin asociación. | Documento con `id_oportunidad` UUID; después ninguno de los UUIDs de asociación. | El primero se crea; el segundo produce error de validación. |
| SCH-OPP-01 | Normal | Normaliza espacios en campos de texto de la oportunidad. | `tipo_reforma="  Cocina  "`, `estado=" NUEVA "`. | Valores recortados a `Cocina` y `NUEVA`. |
| SCH-OPP-02 | Límite / Inválido | Verifica puntuación máxima y presupuestos no negativos. | Puntuación 100 válida; puntuación 101 y presupuesto -0.01 inválidos. | Admite el borde y rechaza los valores fuera de rango. |
| SCH-PRO-01 | Límite / Inválido | Comprueba igualdad y orden cronológico de fechas de proyecto. | Inicio y fin iguales; luego fin anterior al inicio. | Acepta fechas iguales y rechaza el orden invertido. |
| SCH-PROC-01 | Límite / Inválido | Verifica intento mínimo de ejecución y cadena requerida de solicitud. | `numero_intento=1` válido; cero y `evento_externo_id=""` inválidos. | Acepta 1 y rechaza ambos datos inválidos. |
| MOD-01 | Normal | Comprueba unicidad declarada para identificadores de relación y contenido. | Metadata SQLAlchemy de contacto, prospecto, oportunidad, proyecto, documento, datos extraídos y notificación. | Columnas y restricción compuesta exponen las reglas únicas definidas en los modelos. |
| SCR-01 | Límite | Evalúa los umbrales de puntos por presupuesto. | 0, 0.01, 9,999.99, 10,000, 19,999.99, 20,000, 39,999.99 y 40,000. | Puntos respectivos: 0, 10, 10, 20, 20, 30, 30 y 40. |
| SCR-02 | Normal / Extremo | Comprueba prioridad/estado, palabras clave, longitud de descripción y tope de puntaje. | Sin atributos; oportunidad completa urgente con presupuesto alto y descripción larga. | Puntaje bajo produce `BAJA/NUEVA`; combinación máxima se limita a 100 y produce `ALTA/CALIFICADA`. |
| REPO-01 | Normal / Límite | Ejecuta create/get/get_multi con SQLite en memoria. | Dos registros, consulta con `skip=1`, `limit=1`. | Se recupera el registro creado y la página contiene un elemento. |
| REPO-02 | Normal / Extremo | Actualiza solo campos enviados y omite claves inexistentes. | Patch parcial con un campo existente y uno desconocido. | Cambia únicamente el campo existente. |
| REPO-03 | Normal / Extremo | Elimina registro existente y solicita eliminación de ID ausente. | ID presente y luego ID no existente. | Devuelve el objeto eliminado y `None`, respectivamente. |
| SVC-CON-01 | Normal | Crea contacto cuando el correo aún no está registrado. | Contacto válido y repositorio sin coincidencia por email. | Llama al repositorio de creación y devuelve su resultado. |
| SVC-CON-02 | Inválido | Evita crear contacto con email duplicado y reporta contacto inexistente. | Email ya encontrado; luego UUID sin registro. | Lanza `ConflictError` y `NotFoundError`, respectivamente. |
| SVC-DOC-01 | Normal | Crea documento con asociación existente a oportunidad y hash libre. | Documento ligado a oportunidad existente; repositorio no encuentra hash. | Se invoca creación del repositorio con el esquema recibido. |
| SVC-DOC-02 | Inválido | Rechaza asociaciones proyecto/oportunidad no relacionadas y hash duplicado. | IDs existentes pero `proyecto.id_oportunidad` distinto; luego hash ya usado. | Lanza `ConflictError` en cada escenario y no crea documento. |
| SVC-OPP-01 | Normal | Crea oportunidad si el contacto referenciado existe. | `OportunidadCreate` válida y contacto encontrado por `db.get`. | Se invoca el repositorio y se devuelve la oportunidad. |
| SVC-OPP-02 | Inválido | Rechaza crear oportunidad cuyo contacto no existe. | UUID de contacto ausente. | Lanza `NotFoundError`; no se crea oportunidad. |
| SVC-OPP-03 | Normal / Extremo | Clasifica oportunidad y persiste los campos del cálculo. | Oportunidad de alto presupuesto con descripción integral urgente. | Actualiza puntuación limitada a 100, prioridad `ALTA`, estado `CALIFICADA`, y ejecuta `add/flush/refresh`. |
| SVC-PROC-01 | Normal / Inválido | Registra una solicitud nueva y evita duplicar el mismo evento externo. | Evento no encontrado y evento ya encontrado. | El evento nuevo se crea; el duplicado produce `ConflictError`. |
| SVC-PROC-02 | Inválido | Impide registrar ejecución asociada a solicitud inexistente. | `EjecucionCreate` con UUID que el repositorio no encuentra. | Lanza `NotFoundError` sin crear ejecución. |
| SVC-PROY-01 | Normal | Crea proyecto con cliente y oportunidad del mismo contacto. | Cliente y oportunidad existentes con igual `id_contacto`, sin proyecto previo. | Repositorio de proyecto crea y devuelve el resultado. |
| SVC-PROY-02 | Inválido | Rechaza proyecto cuyos cliente y oportunidad pertenecen a contactos distintos. | IDs válidos con `id_contacto` diferentes. | Lanza `ConflictError` y no crea proyecto. |
| SVC-PROY-03 | Inválido | Rechaza crear tarea para proyecto inexistente. | `TareaCreate` referida a UUID que no existe. | Lanza `NotFoundError`; no se crea tarea. |
| API-01 | Normal | Consulta el endpoint de salud. | `GET /health`. | HTTP 200 y cuerpo `{"status":"ok"}`. |
| API-02 | Normal | Ejecuta Lead Scoring a través del endpoint HTTP. | `POST /api/v1/oportunidades/evaluar` con presupuesto de 40,000 y tipo de reforma. | HTTP 200 con 55 puntos, prioridad `MEDIA` y estado `CALIFICADA`. |
| API-03 | Inválido | Valida el límite inferior del parámetro `limit` de contactos. | `GET /api/v1/contactos/?limit=0`. | HTTP 422 de validación de FastAPI. |
| API-04 | Inválido | Mapea `NotFoundError` lanzado por servicio a respuesta HTTP. | `GET /api/v1/contactos/{uuid}` con servicio simulado que no encuentra el contacto. | HTTP 404 y detalle `Contacto no encontrado`. |

## Alcance y supuestos

- Los schemas y reglas de puntuación se prueban directamente contra Pydantic y
  las funciones de servicio, no se infieren reglas de negocio adicionales.
- `BaseRepository` se ejecuta con una entidad declarada exclusivamente en las
  pruebas y SQLite en memoria. Los modelos de producción usan tipos específicos
  de PostgreSQL (`UUID`, `JSONB`), por lo que las pruebas no crean su metadata en
  SQLite ni requieren un servidor PostgreSQL.
- Las pruebas de servicio usan dobles simples para `Session` y repositorios;
  verifican decisiones de servicio y llamadas esperadas, sin simular el motor
  PostgreSQL ni sus restricciones.
- Las pruebas HTTP cubren salud, evaluación sin persistencia, validación de
  parámetros y el manejador de `NotFoundError`. No se ejercita una ruta de
  escritura contra base de datos. No hay integración de APIs externas visible
  que requiera mock.
