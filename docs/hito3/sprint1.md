# Ficha de planificación del sprint 1 (práctica 3.3)

Equipo: Assistantfy (Javi Pérez y Raúl). Fecha: 12/12/2026. Propuesta para validar con el equipo.

## 1. Datos del sprint

| Campo | Respuesta |
| --- | --- |
| Fechas del sprint (inicio – fin) | 14/12/2026 – 27/12/2026 |
| Plataforma y enlace al tablero Kanban | https://github.com/users/javiperezdev/projects/4 |
| Scrum Master durante este sprint | Javi (propuesto; rotación siguiente sprint) |
| Objetivo del sprint (una frase) | Permitir al propietario iniciar, mantener y cerrar sesión, recuperar su contraseña y acceder solo a su negocio. |

## 2. Capacidad del equipo

| Persona | Horas disponibles | Observaciones |
| --- | --- | --- |
| Javi | 25 h | Exámenes y festivos; backend |
| Raúl | 25 h | Exámenes y festivos; Android |
| Total | 50 h |  |
| Margen de imprevistos (20 %) | 10 h | 5 h por persona |
| Capacidad real del sprint | 40 h | 20 h por persona |

## 3. Historias seleccionadas

| ID | Historia | Puntos | Tareas en GitHub / EDT | Horas | Responsable(s) |
| --- | --- | --- | --- | --- | --- |
| HU-02 | Iniciar y cerrar sesión | 8 | #8 (4 h), #10 login (3 h), #11 (6 h) | 13 | Javi / Raúl |
| HU-03 | Que solo yo vea los datos de mi negocio | 8 | #9 (5 h), #12 (4 h); #7 hecha | 9 | Javi |
| HU-16 | Recuperar mi contraseña | 5 | #10 recuperación (2 h), misma issue | 2 | Raúl |
| Transv. | Revisión entorno | — | T01 y T02 (1 h cada una) | 2 | Javi / Raúl |
| Total | 3 HU | 21 | 5 issues + 2 verificaciones | 26 | Javi 14 h / Raúl 12 h |

Sí: 26 h de 40 h netas. Javi 14/20 h, Raúl 12/20 h; quedan 6 h y 8 h netas libres. Se dejan fuera HU-04 a HU-15 y HU-17; HU-01 ya terminada. Puntos provisionales; no se cuentan dos veces las 5 h de #10.

## 4. Captura del tablero al inicio

Captura facilitada el 12/12/2026: #8–#12 en Backlog («Por hacer»); #7 en Done. Es el tablero general antes de filtrar el sprint. Estimate figura a 0: las estimaciones se documentan aquí, aún no están cargadas en el tablero.

![Tablero antes del sprint](tablero_inicio_sprint1.png)

## 5. Registro de riesgos

| Riesgo | Probabilidad | Impacto | Medida preventiva | Plan de contingencia |
| --- | --- | --- | --- | --- |
| Exámenes / vacaciones | Alta | Medio | Reducir alcance, margen 20 % | Pasar mejoras al siguiente sprint |
| JWT / sesión incorrectos | Media | Alto | Pruebas con token válido, caducado e inválido | Bloquear operaciones privadas y corregir |
| Fuga entre negocios | Media | Alto | Dos usuarios y pruebas de aislamiento | No cerrar H2 hasta corregir |
| Supabase / red no disponible | Media | Alto | Datos ficticios y entorno local | Simular pruebas y reintentar |
| Integración API / Android | Media | Medio | Contrato API y PR pequeñas | Simular respuestas mientras se corrige |

## 6. Permisos y autorizaciones

| Permiso | Tarea | Quién lo concede | Estado |
| --- | --- | --- | --- |
| Acceso a Supabase y proyecto de prueba | T01, #8–#12 | Owner Supabase (Javi) | Por verificar |
| Acceso docente al tablero privado | Seguimiento del sprint | Owner GitHub (Javi) | Pendiente de comprobar |

## 7. Comprobación final

| Comprobación | Sí / No |
| --- | --- |
| Todas las tareas del sprint tienen estimación en horas y persona asignada | Sí (en ficha) |
| Ninguna persona tiene más horas asignadas que su disponibilidad | Sí |
| Las tareas bloqueadas por un permiso están en la columna «Bloqueada» | No verificable; sin bloqueos confirmados |
| La docente tiene acceso al repositorio y al tablero | Por verificar (tablero privado) |
