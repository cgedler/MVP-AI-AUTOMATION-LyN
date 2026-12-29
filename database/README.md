# Relaciones principales

| Relación | Cardinalidad |
| :--- | :--- |
| Contacto → Prospecto | 1 a 0..1 |
| Contacto → Cliente | 1 a 0..1 |
| Contacto → Interaccion | 1 a N |
| Contacto → OportunidadComercial | 1 a N |
| OportunidadComercial → Proyecto | 1 a 0..1 |
| Cliente → Proyecto | 1 a N |
| Proyecto → TareaProyecto | 1 a N |
| Proyecto → Documento | 1 a N |
| OportunidadComercial → Documento | 1 a N |
| Documento → DatoDocumento | 1 a 0..1 |
| SolicitudProcesamiento → RegistroEjecucion | 1 a N |
| SolicitudProcesamiento → OportunidadComercial | 1 a 0..1 |
| OportunidadComercial → Notificacion | 1 a N |