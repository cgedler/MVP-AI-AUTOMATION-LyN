BEGIN;

-- 1. CONTACTOS (3 registros)
INSERT INTO contactos (id_contacto, nombre, telefono, email, fecha_registro) VALUES
('11111111-1111-1111-1111-111111111101', 'Carlos Mendoza', '+584141112233', 'carlos.mendoza@ejemplo.com', '2026-12-02 10:15:00-04'),
('11111111-1111-1111-1111-111111111102', 'María Elena Rivas', '+584245556677', 'mrivas@inmobiliaria-sur.com', '2026-12-08 14:30:00-04'),
('11111111-1111-1111-1111-111111111103', 'Javier Torres', '+584129998877', 'jtorres@clinica-este.com', '2026-12-20 09:45:00-04')
ON CONFLICT (id_contacto) DO NOTHING;

-- 2. CLIENTES (2 convertidos a proyecto) y PROSPECTOS (1 en negociación)
INSERT INTO clientes (id_cliente, id_contacto, fecha_alta, estado) VALUES
('22222222-2222-2222-2222-222222222201', '11111111-1111-1111-1111-111111111101', '2026-12-05 11:00:00-04', 'ACTIVO'),
('22222222-2222-2222-2222-222222222202', '11111111-1111-1111-1111-111111111102', '2026-12-12 16:00:00-04', 'ACTIVO')
ON CONFLICT (id_cliente) DO NOTHING;

INSERT INTO prospectos (id_prospecto, id_contacto, fecha_alta, estado) VALUES
('33333333-3333-3333-3333-333333333303', '11111111-1111-1111-1111-111111111103', '2026-12-20 09:50:00-04', 'CALIFICADO')
ON CONFLICT (id_prospecto) DO NOTHING;

-- 3. INTERACCIONES (Historial multicanal)
INSERT INTO interacciones (id_interaccion, id_contacto, canal, mensaje, fecha) VALUES
('44444444-4444-4444-4444-444444444401', '11111111-1111-1111-1111-111111111101', 'whatsapp', 'Reforma integral apartamento 120m2 en Altamira, presupuesto aprobado 45000 USD.', '2026-12-02 10:16:00-04'),
('44444444-4444-4444-4444-444444444402', '11111111-1111-1111-1111-111111111102', 'whatsapp', 'Remodelación completa oficinas corporativas 210m2, urgente iniciar este mes.', '2026-12-08 14:32:00-04'),
('44444444-4444-4444-4444-444444444403', '11111111-1111-1111-1111-111111111103', 'whatsapp', 'Adecuación de 3 consultorios médicos 95m2, presupuesto estimado 28000 USD, urge.', '2026-12-20 09:46:00-04')
ON CONFLICT (id_interaccion) DO NOTHING;

-- 4. OPORTUNIDADES COMERCIALES (3 oportunidades con distinto scoring)
INSERT INTO oportunidades_comerciales (id_oportunidad, id_contacto, id_solicitud, descripcion, tipo_reforma, presupuesto_estimado, puntuacion, prioridad, estado, fecha_creacion) VALUES
('55555555-5555-5555-5555-555555555501', '11111111-1111-1111-1111-111111111101', NULL, 'Reforma integral apartamento 120m2 incluyendo cocina, baños y climatización.', 'Reforma Integral', 45000.00, 90, 'ALTA', 'GANADA', '2026-12-02 10:20:00-04'),
('55555555-5555-5555-5555-555555555502', '11111111-1111-1111-1111-111111111102', NULL, 'Remodelación completa oficinas corporativas 210m2 con tabiquería de vidrio y red eléctrica.', 'Reforma Integral', 68000.00, 100, 'ALTA', 'GANADA', '2026-12-08 14:40:00-04'),
('55555555-5555-5555-5555-555555555503', '11111111-1111-1111-1111-111111111103', NULL, 'Reforma parcial de consultorios médicos 95m2, instalaciones sanitarias e iluminación urgente.', 'Reforma Parcial', 28000.00, 80, 'ALTA', 'CALIFICADA', '2026-12-20 09:55:00-04')
ON CONFLICT (id_oportunidad) DO NOTHING;

-- 5. PROYECTOS (2 proyectos en ejecución)
INSERT INTO proyectos (id_proyecto, id_cliente, id_oportunidad, nombre, descripcion, estado, fecha_inicio, fecha_fin) VALUES
('66666666-6666-6666-6666-666666666601', '22222222-2222-2222-2222-222222222201', '55555555-5555-5555-5555-555555555501', 'Reforma Residencial Altamira 120m2', 'Ejecución integral de albañilería, carpintería y acabados de lujo.', 'EN_EJECUCION', '2026-12-06', '2027-02-15'),
('66666666-6666-6666-6666-666666666602', '22222222-2222-2222-2222-222222222202', '55555555-5555-5555-5555-555555555502', 'Adecuación Oficinas Torre Sur Piso 8', 'Obra civil, cableado estructurado, aire acondicionado central y luminarias.', 'EN_EJECUCION', '2026-12-14', '2027-03-01')
ON CONFLICT (id_proyecto) DO NOTHING;

-- 6. TAREAS DE PROYECTO (Para dar visibilidad operativa)
INSERT INTO tareas_proyecto (id_tarea, id_proyecto, titulo, descripcion, estado, fecha_limite) VALUES
('77777777-7777-7777-7777-777777777701', '66666666-6666-6666-6666-666666666601', 'Demolición y replanteo', 'Retiro de tabiques antiguos y limpieza de escombros.', 'COMPLETADA', '2026-12-15'),
('77777777-7777-7777-7777-777777777702', '66666666-6666-6666-6666-666666666601', 'Instalaciones sanitarias y eléctricas', 'Tendido de tuberías PPR y cableado THHN.', 'EN_PROGRESO', '2027-01-10'),
('77777777-7777-7777-7777-777777777703', '66666666-6666-6666-6666-666666666602', 'Montaje de perfilería y drywall', 'Divisiones internas de salas de reuniones.', 'EN_PROGRESO', '2027-01-18')
ON CONFLICT (id_tarea) DO NOTHING;

-- 7. DOCUMENTOS (Presupuestos y facturas asociados a proyectos y oportunidades)
INSERT INTO documentos (id_documento, id_proyecto, id_oportunidad, tipo, nombre_archivo, ruta_archivo, hash_archivo, estado_procesamiento, fecha_carga) VALUES
('88888888-8888-8888-8888-888888888801', '66666666-6666-6666-6666-666666666601', '55555555-5555-5555-5555-555555555501', 'presupuesto', 'presupuesto_altamira_v1.pdf', '/uploads/seed/presupuesto_altamira_v1.pdf', 'hash-seed-doc-001', 'procesado', '2026-12-04 15:00:00-04'),
('88888888-8888-8888-8888-888888888802', '66666666-6666-6666-6666-666666666601', '55555555-5555-5555-5555-555555555501', 'factura', 'factura_materiales_0142.pdf', '/uploads/seed/factura_materiales_0142.pdf', 'hash-seed-doc-002', 'procesado', '2026-12-16 11:20:00-04'),
('88888888-8888-8888-8888-888888888803', '66666666-6666-6666-6666-666666666602', '55555555-5555-5555-5555-555555555502', 'presupuesto', 'presupuesto_torre_sur.pdf', '/uploads/seed/presupuesto_torre_sur.pdf', 'hash-seed-doc-003', 'procesado', '2026-12-10 17:10:00-04'),
('88888888-8888-8888-8888-888888888804', NULL, '55555555-5555-5555-5555-555555555503', 'presupuesto', 'cotizacion_clinica_este.pdf', '/uploads/seed/cotizacion_clinica_este.pdf', 'hash-seed-doc-004', 'revision_manual', '2026-12-22 12:00:00-04')
ON CONFLICT (id_documento) DO NOTHING;

-- 8. DATOS EXTRAÍDOS DE DOCUMENTOS (JSONB + Totales fiscales)
INSERT INTO datos_documento (id_dato, id_documento, numero_documento, emisor, fecha_emision, base_imponible, impuestos, total, datos_extraidos) VALUES
('99999999-9999-9999-9999-999999999901', '88888888-8888-8888-8888-888888888801', 'PRE-2026-101', 'Grupo LyN Reformas C.A.', '2026-12-04', 38793.10, 6206.90, 45000.00, '{"moneda": "USD", "items": [{"descripcion": "Obra civil y albañilería", "subtotal": 20000}, {"descripcion": "Cocina y carpintería", "subtotal": 18793.10}], "validacion": {"requiere_revision": false, "confianza": 0.99}}'::jsonb),
('99999999-9999-9999-9999-999999999902', '88888888-8888-8888-8888-888888888802', 'FAC-000142', 'Suministros Eléctricos y Sanitarios S.A.', '2026-12-16', 8500.00, 1360.00, 9860.00, '{"moneda": "USD", "items": [{"descripcion": "Tubería PPR y grifería", "subtotal": 4200}, {"descripcion": "Cableado y tableros", "subtotal": 4300}], "validacion": {"requiere_revision": false, "confianza": 0.98}}'::jsonb),
('99999999-9999-9999-9999-999999999903', '88888888-8888-8888-8888-888888888803', 'PRE-2026-108', 'Grupo LyN Reformas C.A.', '2026-12-10', 58620.69, 9379.31, 68000.00, '{"moneda": "USD", "items": [{"descripcion": "Tabiquería vidrio templado", "subtotal": 32000}, {"descripcion": "Climatización y red eléctrica", "subtotal": 26620.69}], "validacion": {"requiere_revision": false, "confianza": 0.97}}'::jsonb),
('99999999-9999-9999-9999-999999999904', '88888888-8888-8888-8888-888888888804', 'PRE-2026-115', 'Grupo LyN Reformas C.A.', '2026-12-22', 24000.00, 3840.00, 28000.00, '{"moneda": "USD", "items": [{"descripcion": "Adecuación 3 consultorios", "subtotal": 24000}], "validacion": {"requiere_revision": true, "diff_total": 160.0, "confianza": 0.65}}'::jsonb)
ON CONFLICT (id_dato) DO NOTHING;

-- 9. NOTIFICACIONES
INSERT INTO notificaciones (id_notificacion, id_oportunidad, canal, destinatario, estado, fecha_creacion) VALUES
('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaa01', '55555555-5555-5555-5555-555555555503', 'whatsapp', 'ventas@grupolyn.com', 'ENVIADA', '2026-12-20 09:56:00-04')
ON CONFLICT (id_notificacion) DO NOTHING;

COMMIT;