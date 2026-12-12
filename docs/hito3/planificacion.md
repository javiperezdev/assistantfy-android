# Assistantfy — Desglose de tareas y planificación (práctica 3.2)

Equipo: Assistantfy (Javi Pérez y Raúl) | Fecha: 12/12/2026. Propuesta para validar con el equipo. Fuente: issues y dependencias de GitHub, y backlog de 17 historias. Horas de esfuerzo pendiente (T07 cerrada, 0 h restantes).

## 1. EDT

| ID | Tarea | Historia | Horas | Resp. | Pred. | Recursos y logística |
| --- | --- | --- | --- | --- | --- | --- |
| T01 | Verificar repo, entorno FastAPI y Supabase | HU-01 | 1 | Javi | — | Python, FastAPI, Supabase |
| T02 | Verificar repo, Android Studio y emulador | HU-01 | 1 | Raúl | — | Android Studio, emulador |
| T07 (CC) | Modelar propietarios, negocios y entidades multiempresa (#7) [hecha] | HU-03 | 0 | Javi | — | Python, FastAPI, Supabase |
| T08 (CC) | Verificar JWT de Supabase Auth en FastAPI (#8) | HU-02 | 4 | Javi | T07 | Python, FastAPI, Supabase |
| T09 (CC) | Aplicar aislamiento por negocio a operaciones privadas (#9) | HU-03 | 5 | Javi | T08 | Python, FastAPI, Supabase |
| T10 | Implementar pantallas Compose de inicio y recuperación de sesión (#10) | HU-02 / HU-16 | 5 | Raúl | T02 | Android Studio, emulador |
| T11 | Integrar Supabase Auth y sesión Android (#11) | HU-02 | 6 | Raúl | T10, T08 | Android Studio, emulador |
| T12 | Probar autenticación y separación de negocios (#12) | HU-02 / HU-03 | 4 | Javi | T09, T11 | Python, FastAPI, Supabase |
| T13 (CC) | Crear API de configuración del negocio (#13) | HU-04 | 4 | Javi | T09 | Python, FastAPI, Supabase |
| T14 | Crear CRUD de servicios (#14) | HU-05 | 5 | Javi | T09 | Python, FastAPI, Supabase |
| T15 | Crear CRUD de empleados sin cuentas (#15) | HU-06 | 4 | Javi | T09 | Python, FastAPI, Supabase |
| T16 | Asignar servicios a empleados compatibles (#16) | HU-06 | 4 | Javi | T14, T15 | Python, FastAPI, Supabase |
| T17 (CC) | Implementar horarios semanales de negocio y empleados (#17) | HU-07 | 6 | Javi | T13, T15 | Python, FastAPI, Supabase |
| T18 | Pantalla de ajustes del negocio en Android (#18) | HU-04 | 5 | Raúl | T11, T13 | Android Studio, emulador |
| T19 | Pantalla de catálogo y edición de servicios (#19) | HU-05 | 6 | Raúl | T11, T14 | Android Studio, emulador |
| T20 | Pantallas de empleados, asignaciones y horarios (#20) | HU-06 / HU-07 | 8 | Raúl | T15, T16, T17 | Android Studio, emulador |
| T21 (CC) | Implementar motor único de disponibilidad (#21) | HU-09 / HU-13 | 8 | Javi | T16, T17 | Python, FastAPI, Supabase |
| T22 (CC) | Impedir reservas concurrentes solapadas (#22) | HU-09 | 6 | Javi | T21 | Python, FastAPI, Supabase |
| T23 (CC) | Crear API de citas y transiciones de estado (#23) | HU-08 / HU-10 / HU-12 | 6 | Javi | T22 | Python, FastAPI, Supabase |
| T24 | Implementar gestión básica de clientes (#24) | HU-09 | 4 | Javi | T09 | Python, FastAPI, Supabase |
| T25 | Construir agenda Compose con datos simulados (#25) | HU-08 | 5 | Raúl | T02 | Android Studio, emulador |
| T26 (CC) | Conectar agenda Android con FastAPI (#26) | HU-08 | 6 | Raúl | T25, T23 | Android Studio, emulador |
| T27 (CC) | Crear formulario Compose de reserva manual (#27) | HU-09 | 8 | Raúl | T26, T24 | Android Studio, emulador |
| T28 | Crear detalle, filtros y estados de citas en Android (#28) | HU-08 / HU-10 | 6 | Raúl | T26, T23 | Android Studio, emulador |
| T29 (CC) | Automatizar pruebas de reservas y flujo Android (#29) | HU-08 / HU-09 / HU-10 | 5 | Javi | T23, T27 | Python, FastAPI, Supabase |
| T30 | Vincular manualmente número de Meta a negocio (#30) | HU-11 / HU-17 | 4 | Javi | T07 | Meta Cloud API, número de prueba |
| T31 | Implementar webhook Meta con verificación de firma (#31) | HU-11 / HU-12 / HU-13 | 6 | Javi | T30 | Meta Cloud API, número de prueba |
| T32 | Deduplicar y procesar mensajes de manera fiable (#32) | HU-11 / HU-12 / HU-13 | 6 | Javi | T31 | Meta Cloud API, número de prueba |
| T33 | Enviar respuestas WhatsApp y tratar estados (#33) | HU-11 / HU-12 / HU-13 | 4 | Javi | T31 | Meta Cloud API, número de prueba |
| T34 | Mostrar estado básico de WhatsApp en ajustes (#34) | HU-17 | 4 | Raúl | T18, T30 | Meta Cloud API, número de prueba |
| T35 | Probar recepción y envío Meta de extremo a extremo (#35) | HU-11 / HU-12 / HU-13 | 4 | Javi | T32, T33 | Meta Cloud API, número de prueba |
| T36 | Evaluar framework y proveedor del agente de IA (#36) | HU-11 / HU-12 / HU-13 | 5 | Javi | T01 | API IA, datos de prueba |
| T37 | Definir herramientas tipadas y permisos del agente (#37) | HU-11 / HU-12 / HU-13 | 5 | Javi | T36, T23 | API IA, datos de prueba |
| T38 | Conectar herramientas con casos de uso de reservas (#38) | HU-11 / HU-12 / HU-13 | 6 | Javi | T37, T21 | API IA, datos de prueba |
| T39 | Persistir contexto conversacional aislado por negocio (#39) | HU-11 / HU-12 / HU-13 | 5 | Javi | T36, T32 | API IA, datos de prueba |
| T40 | Preparar prompts ES/EN, errores y límites de coste (#40) | HU-15 | 5 | Javi | T38, T39 | API IA, datos de prueba |
| T41 (CC) | Validar WhatsApp → agente → reserva → Android (#41) | HU-11 / HU-12 / HU-13 | 5 | Javi | T35, T40, T26, T29, T28 | API IA, datos de prueba |
| T42 | Probar Android y flujos críticos (#42) | HU-14 | 5 | Raúl | T28, T11 | Android Studio, emulador |
| T43 | Revisar privacidad, seguridad y observabilidad (#43) | HU-14 | 5 | Javi | T32, T41 | Python, FastAPI, Supabase |
| T44 | Documentar backups y recuperación de PostgreSQL (#44) | HU-14 | 3 | Javi | T07 | Python, FastAPI, Supabase |
| T45 (CC) | Desplegar FastAPI en HTTPS con configuración segura (#45) | HU-14 | 6 | Javi | T41 | Python, FastAPI, Supabase |
| T46 | Generar APK reproducible de demostración (#46) | HU-14 | 4 | Raúl | T42 | Android Studio, emulador |
| T47 | Ejecutar demostración E2E y recoger evidencias (#47) | HU-14 | 4 | Raúl | T46, T45, T43, T56 | Android Studio, emulador |
| T53 | Redactar requisitos y casos de uso del proyecto (#53) | Transv. | 4 | Javi | T01 | GitHub, documentación |
| T54 | Crear diagramas de arquitectura, datos y flujos (#54) | Transv. | 5 | Javi | T07, T23 | GitHub, documentación |
| T55 (CC) | Redactar y consolidar la memoria técnica (#55) | Transv. | 6 | Raúl | T53, T54, T58 | GitHub, documentación |
| T56 | Preparar demo reproducible y plan B ante Meta (#56) | Transv. | 4 | Javi | T41 | GitHub, documentación |
| T57 (CC) | Preparar presentación, defensa y paquete final (#57) | Transv. | 5 | Raúl | T55, T56, T47 | GitHub, documentación |
| T58 (CC) | Redactar manual de instalación y uso | Transv. | 4 | Raúl | T46, T45 | GitHub, documentación |

T01, T02 y T58 son propuestas documentadas, no issues existentes. Todas las tareas tienen ≤ 8 h. CC = camino crítico. Las dependencias de GitHub se complementan con verificaciones y dependencias de cierre.

## 2. Camino crítico

T07 → T08 → T09 → T13 → T17 → T21 → T22 → T23 → T26 → T27 → T29 → T41 → T45 → T58 → T55 → T57

84 h = 21 jornadas equivalentes de 4 h de trabajo; cálculo por precedencias, sin colas de recursos ni esperas externas. Fin previsto 22/03/2027; margen hasta 18/04/2027 (fecha orientativa).

## 3. Dependencias de terceros

| Tarea | Servicio o permiso | Margen y alternativa |
| --- | --- | --- |
| T01, T08–T12 | Supabase: proyecto, usuarios de prueba, acceso | 1–2 días; entorno local si falla |
| T30–T35 | Meta: cuenta de desarrollo, número de prueba y permisos | 5–10 días hábiles; simulador de mensajes |
| T36–T41 | Proveedor IA: clave y cuota | 2–3 días; proveedor simulado |
| T45–T47 | Hosting HTTPS, dispositivo y red | 2–3 días; demo local |

## 4. Carga de trabajo

Sin sobrecarga dentro de la capacidad neta propuesta. Javi concentra backend/IA: se adelantan pantallas con datos simulados y documentación en paralelo. Desde enero, 15 h netas por persona y semana (12 h en semana del 19/03). Las primeras cuatro semanas activas excluyen vacaciones del 25/12 al 10/01.

| Persona | 14/12 | 21/12 | 11/01 | 18/01 | Total |
| --- | --- | --- | --- | --- | --- |
| Javi | 5 | 9 | 15 | 15 | 44 |
| Raúl | 6 | 6 | 14 | 5 | 31 |
| Total equipo | 11 | 15 | 29 | 20 | 75 |

### Calendario completo (horas asignadas)

| Semana desde | Javi | Raúl | Total |
| --- | --- | --- | --- |
| 14/12/2026 | 5 | 6 | 11 |
| 21/12/2026 | 9 | 6 | 15 |
| 28/12/2026 | 0 | 0 | 0 |
| 04/01/2027 | 0 | 0 | 0 |
| 11/01/2027 | 15 | 14 | 29 |
| 18/01/2027 | 15 | 5 | 20 |
| 25/01/2027 | 15 | 5 | 20 |
| 01/02/2027 | 15 | 12 | 27 |
| 08/02/2027 | 15 | 15 | 30 |
| 15/02/2027 | 15 | 6 | 21 |
| 22/02/2027 | 15 | 0 | 15 |
| 01/03/2027 | 15 | 0 | 15 |
| 08/03/2027 | 14 | 7 | 21 |
| 15/03/2027 | 0 | 10 | 10 |
| 22/03/2027 | 0 | 2 | 2 |

Total pendiente: Javi 148 h, Raúl 88 h, equipo 236 h.

## 5. Estimación de coste

| Concepto | Cantidad | Coste unitario | Total |
| --- | --- | --- | --- |
| Horas de trabajo | 236 h | 10 €/h (valoración académica) | 2.360 € |
| Nube / dominio / cuentas | 1 bolsa | 30 € | 30 € |
| API IA / pruebas | 1 bolsa | 10 € | 10 € |
| Licencias | Herramientas gratuitas | 0 € | 0 € |
| Total estimado |  |  | 2.400 € |

Importes orientativos, no facturas; desembolso presupuestado 40 €, sujeto a tarifas reales.

## 6. Diagrama de Gantt

```mermaid
gantt
    title Assistantfy Android - planificación de desarrollo
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    excludes weekends
    section Base
    Base y modelo (ya terminado #7) :milestone, t07, 2026-12-12, 0d
    T01 Verificar repo entorno FastAPI y Supabase (Javi) :t01, 2026-12-14, 2026-12-15
    T02 Verificar repo Android Studio y emulador (Raúl) :t02, 2026-12-14, 2026-12-15
    section Autenticación y aislamiento
    T08 Verificar JWT de Supabase Auth en FastAPI (Javi) :crit, t08, 2026-12-14, 2026-12-19
    T09 Aplicar aislamiento por negocio a operaciones privadas (Javi) :crit, t09, 2026-12-21, 2026-12-23
    T10 Implementar pantallas Compose de inicio y recuperación de sesión (Raúl) :t10, 2026-12-16, 2026-12-19
    T11 Integrar Supabase Auth y sesión Android (Raúl) :t11, 2026-12-21, 2026-12-23
    T12 Probar autenticación y separación de negocios (Javi) :t12, 2026-12-23, 2026-12-25
    section Configuración y reservas
    T13 Crear API de configuración del negocio (Javi) :crit, t13, 2027-01-11, 2027-01-13
    T14 Crear CRUD de servicios (Javi) :t14, 2027-01-12, 2027-01-14
    T15 Crear CRUD de empleados sin cuentas (Javi) :t15, 2027-01-14, 2027-01-16
    T16 Asignar servicios a empleados compatibles (Javi) :t16, 2027-01-18, 2027-01-20
    T17 Implementar horarios semanales de negocio y empleados (Javi) :crit, t17, 2027-01-19, 2027-01-22
    T18 Pantalla de ajustes del negocio en Android (Raúl) :t18, 2027-01-13, 2027-01-15
    T19 Pantalla de catálogo y edición de servicios (Raúl) :t19, 2027-01-14, 2027-01-19
    T20 Pantallas de empleados asignaciones y horarios (Raúl) :t20, 2027-01-22, 2027-01-27
    T21 Implementar motor único de disponibilidad (Javi) :crit, t21, 2027-01-22, 2027-01-27
    T22 Impedir reservas concurrentes solapadas (Javi) :crit, t22, 2027-01-27, 2027-01-29
    T23 Crear API de citas y transiciones de estado (Javi) :crit, t23, 2027-01-29, 2027-02-02
    T24 Implementar gestión básica de clientes (Javi) :t24, 2027-01-15, 2027-01-22
    T25 Construir agenda Compose con datos simulados (Raúl) :t25, 2027-01-11, 2027-01-13
    T26 Conectar agenda Android con FastAPI (Raúl) :crit, t26, 2027-02-02, 2027-02-04
    T27 Crear formulario Compose de reserva manual (Raúl) :crit, t27, 2027-02-04, 2027-02-09
    T28 Crear detalle filtros y estados de citas en Android (Raúl) :t28, 2027-02-08, 2027-02-11
    T29 Automatizar pruebas de reservas y flujo Android (Javi) :crit, t29, 2027-02-09, 2027-02-11
    section WhatsApp
    T30 Vincular manualmente número de Meta a negocio (Javi) :t30, 2027-01-26, 2027-02-03
    T31 Implementar webhook Meta con verificación de firma (Javi) :t31, 2027-02-03, 2027-02-05
    T32 Deduplicar y procesar mensajes de manera fiable (Javi) :t32, 2027-02-05, 2027-02-09
    T33 Enviar respuestas WhatsApp y tratar estados (Javi) :t33, 2027-02-10, 2027-02-12
    T34 Mostrar estado básico de WhatsApp en ajustes (Raúl) :t34, 2027-02-10, 2027-02-12
    T35 Probar recepción y envío Meta de extremo a extremo (Javi) :t35, 2027-02-12, 2027-02-16
    section Agente IA
    T36 Evaluar framework y proveedor del agente de IA (Javi) :t36, 2027-02-15, 2027-02-17
    T37 Definir herramientas tipadas y permisos del agente (Javi) :t37, 2027-02-17, 2027-02-19
    T38 Conectar herramientas con casos de uso de reservas (Javi) :t38, 2027-02-19, 2027-02-23
    T39 Persistir contexto conversacional aislado por negocio (Javi) :t39, 2027-02-18, 2027-02-25
    T40 Preparar prompts ES/EN errores y límites de coste (Javi) :t40, 2027-02-25, 2027-02-27
    T41 Validar WhatsApp → agente → reserva → Android (Javi) :crit, t41, 2027-03-01, 2027-03-03
    section Entrega y defensa
    T42 Probar Android y flujos críticos (Raúl) :t42, 2027-02-12, 2027-02-16
    T43 Revisar privacidad seguridad y observabilidad (Javi) :t43, 2027-03-03, 2027-03-05
    T44 Documentar backups y recuperación de PostgreSQL (Javi) :t44, 2027-02-24, 2027-02-27
    T45 Desplegar FastAPI en HTTPS con configuración segura (Javi) :crit, t45, 2027-03-04, 2027-03-09
    T46 Generar APK reproducible de demostración (Raúl) :t46, 2027-02-16, 2027-02-18
    T47 Ejecutar demostración E2E y recoger evidencias (Raúl) :t47, 2027-03-15, 2027-03-17
    T53 Redactar requisitos y casos de uso del proyecto (Javi) :t53, 2027-03-02, 2027-03-10
    T54 Crear diagramas de arquitectura datos y flujos (Javi) :t54, 2027-03-09, 2027-03-12
    T55 Redactar y consolidar la memoria técnica (Raúl) :crit, t55, 2027-03-12, 2027-03-18
    T56 Preparar demo reproducible y plan B ante Meta (Javi) :t56, 2027-03-11, 2027-03-13
    T57 Preparar presentación defensa y paquete final (Raúl) :crit, t57, 2027-03-18, 2027-03-23
    T58 Redactar manual de instalación y uso (Raúl) :crit, t58, 2027-03-09, 2027-03-11
    section Hitos
    Fin sprint 1 :milestone, s1, 2026-12-27, 0d
    Fin desarrollo estimado :milestone, fin, 2027-03-22, 0d
    Entrega provisional :milestone, entrega, 2027-04-18, 0d
```
