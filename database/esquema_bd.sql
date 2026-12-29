BEGIN;

CREATE TABLE alembic_version (
    version_num VARCHAR(32) NOT NULL, 
    CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);

-- Running upgrade  -> 5f9da1d6acb6

CREATE TABLE contactos (
    id_contacto UUID NOT NULL, 
    nombre VARCHAR(150) NOT NULL, 
    telefono VARCHAR(50), 
    email VARCHAR(150), 
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_contacto)
);

CREATE UNIQUE INDEX ix_contactos_email ON contactos (email);

CREATE TABLE solicitudes_procesamiento (
    id_solicitud UUID NOT NULL, 
    evento_externo_id VARCHAR(150) NOT NULL, 
    tipo_evento VARCHAR(100) NOT NULL, 
    origen VARCHAR(100) NOT NULL, 
    estado VARCHAR(50) NOT NULL, 
    fecha_recepcion TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_solicitud), 
    UNIQUE (evento_externo_id)
);

CREATE TABLE clientes (
    id_cliente UUID NOT NULL, 
    id_contacto UUID NOT NULL, 
    fecha_alta TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    estado VARCHAR(50) NOT NULL, 
    PRIMARY KEY (id_cliente), 
    FOREIGN KEY(id_contacto) REFERENCES contactos (id_contacto), 
    UNIQUE (id_contacto)
);

CREATE TABLE interacciones (
    id_interaccion UUID NOT NULL, 
    id_contacto UUID NOT NULL, 
    canal VARCHAR(50) NOT NULL, 
    mensaje TEXT NOT NULL, 
    fecha TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_interaccion), 
    FOREIGN KEY(id_contacto) REFERENCES contactos (id_contacto)
);

CREATE TABLE oportunidades_comerciales (
    id_oportunidad UUID NOT NULL, 
    id_contacto UUID NOT NULL, 
    id_solicitud UUID, 
    descripcion TEXT, 
    tipo_reforma VARCHAR(100), 
    presupuesto_estimado NUMERIC(12, 2), 
    puntuacion INTEGER, 
    prioridad VARCHAR(50), 
    estado VARCHAR(50) NOT NULL, 
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_oportunidad), 
    FOREIGN KEY(id_contacto) REFERENCES contactos (id_contacto), 
    FOREIGN KEY(id_solicitud) REFERENCES solicitudes_procesamiento (id_solicitud), 
    UNIQUE (id_solicitud)
);

CREATE TABLE prospectos (
    id_prospecto UUID NOT NULL, 
    id_contacto UUID NOT NULL, 
    fecha_alta TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    estado VARCHAR(50) NOT NULL, 
    PRIMARY KEY (id_prospecto), 
    FOREIGN KEY(id_contacto) REFERENCES contactos (id_contacto), 
    UNIQUE (id_contacto)
);

CREATE TABLE registros_ejecucion (
    id_ejecucion UUID NOT NULL, 
    id_solicitud UUID NOT NULL, 
    numero_intento INTEGER NOT NULL, 
    estado VARCHAR(50) NOT NULL, 
    mensaje_error TEXT, 
    fecha_inicio TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    fecha_fin TIMESTAMP WITH TIME ZONE, 
    PRIMARY KEY (id_ejecucion), 
    FOREIGN KEY(id_solicitud) REFERENCES solicitudes_procesamiento (id_solicitud)
);

CREATE TABLE notificaciones (
    id_notificacion UUID NOT NULL, 
    id_oportunidad UUID NOT NULL, 
    canal VARCHAR(50) NOT NULL, 
    destinatario VARCHAR(150) NOT NULL, 
    estado VARCHAR(50) NOT NULL, 
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_notificacion), 
    FOREIGN KEY(id_oportunidad) REFERENCES oportunidades_comerciales (id_oportunidad), 
    CONSTRAINT uq_notificacion_contenido UNIQUE (id_oportunidad, canal, destinatario, estado)
);

CREATE TABLE proyectos (
    id_proyecto UUID NOT NULL, 
    id_cliente UUID NOT NULL, 
    id_oportunidad UUID NOT NULL, 
    nombre VARCHAR(150) NOT NULL, 
    descripcion TEXT, 
    estado VARCHAR(50) NOT NULL, 
    fecha_inicio DATE, 
    fecha_fin DATE, 
    PRIMARY KEY (id_proyecto), 
    FOREIGN KEY(id_cliente) REFERENCES clientes (id_cliente), 
    FOREIGN KEY(id_oportunidad) REFERENCES oportunidades_comerciales (id_oportunidad), 
    UNIQUE (id_oportunidad)
);

CREATE TABLE documentos (
    id_documento UUID NOT NULL, 
    id_proyecto UUID, 
    id_oportunidad UUID, 
    tipo VARCHAR(50) NOT NULL, 
    nombre_archivo VARCHAR(255) NOT NULL, 
    ruta_archivo VARCHAR(500) NOT NULL, 
    hash_archivo VARCHAR(128), 
    estado_procesamiento VARCHAR(50) NOT NULL, 
    fecha_carga TIMESTAMP WITH TIME ZONE DEFAULT now() NOT NULL, 
    PRIMARY KEY (id_documento), 
    FOREIGN KEY(id_oportunidad) REFERENCES oportunidades_comerciales (id_oportunidad), 
    FOREIGN KEY(id_proyecto) REFERENCES proyectos (id_proyecto)
);

CREATE UNIQUE INDEX ix_documentos_hash_archivo ON documentos (hash_archivo);

CREATE TABLE tareas_proyecto (
    id_tarea UUID NOT NULL, 
    id_proyecto UUID NOT NULL, 
    titulo VARCHAR(150) NOT NULL, 
    descripcion TEXT, 
    estado VARCHAR(50) NOT NULL, 
    fecha_limite DATE, 
    PRIMARY KEY (id_tarea), 
    FOREIGN KEY(id_proyecto) REFERENCES proyectos (id_proyecto)
);

CREATE TABLE datos_documento (
    id_dato UUID NOT NULL, 
    id_documento UUID NOT NULL, 
    numero_documento VARCHAR(100), 
    emisor VARCHAR(150), 
    fecha_emision DATE, 
    base_imponible NUMERIC(12, 2), 
    impuestos NUMERIC(12, 2), 
    total NUMERIC(12, 2), 
    datos_extraidos JSONB, 
    PRIMARY KEY (id_dato), 
    FOREIGN KEY(id_documento) REFERENCES documentos (id_documento), 
    UNIQUE (id_documento)
);

INSERT INTO alembic_version (version_num) VALUES ('5f9da1d6acb6') RETURNING alembic_version.version_num;

-- Running upgrade 5f9da1d6acb6 -> a7c2d8e4f1b3

ALTER TABLE notificaciones ADD CONSTRAINT uq_notificacion_contenido UNIQUE (id_oportunidad, canal, destinatario, estado);

UPDATE alembic_version SET version_num='a7c2d8e4f1b3' WHERE alembic_version.version_num = '5f9da1d6acb6';

COMMIT;

