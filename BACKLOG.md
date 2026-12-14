# Product Backlog — Assistantfy

**Proyecto Intermodular (0492) — 2º DAM · Sesión 7 · Práctica 3.1**

**Equipo:** JR Intelligence (Raúl Torres Cortés y Francisco Javier Pérez Pastor) **Fecha:** 12/12/2026

**Product Owner:** Francisco Javier Pérez Pastor **Acuerdos de trabajo y Definición de Hecho:** el trabajo se organiza con las [issues del repositorio de GitHub](https://github.com/javiperezdev/assistantfy-android/issues) y nos comunicamos de forma continua. Una tarea está hecha cuando tiene una PR enlazada o evidencia verificable (pruebas, demostración o documento) y su responsable sabe explicarla sin ayuda de IA.

*(Este fichero se guarda como `BACKLOG.md` en la raíz del repositorio. Las historias se ordenan de mayor a menor prioridad.)*

## 1. Resumen del backlog

| ID | Historia (título breve) | Prioridad (MoSCoW) | Puntos | Origen (caso de uso / requisito) |
|---|---|---|---|---|
| HU-01 | Preparar la base del proyecto | Must | 2 | Sin caso de uso (estructura técnica) · H1 · ya hecha |
| HU-02 | Iniciar y cerrar sesión | Must | 8 | CU-01, CU-04 · H2 · #8, #10, #11 |
| HU-03 | Que solo yo vea los datos de mi negocio | Must | 5 | CU-01 · H2 · #7, #9, #12 |
| HU-04 | Configurar los datos del negocio | Must | 3 | CU-06 · H3 · #13, #18 |
| HU-05 | Gestionar los servicios | Must | 5 | CU-07 · H3 · #14, #19 |
| HU-06 | Gestionar trabajadores y sus servicios | Must | 8 | CU-08 · H3 · #15, #16, #20 |
| HU-07 | Configurar los horarios | Must | 5 | CU-02 · H3 · #17, #20 |
| HU-08 | Consultar la agenda de citas | Must | 5 | CU-09 · H3 · #25, #26, #28 |
| HU-09 | Crear una cita a mano | Must | 8 | CU-10, CU-12 · H3 · #21, #22, #24, #27 |
| HU-10 | Cambiar el estado de una cita | Must | 3 | CU-11 · H3 · #23, #28 |
| HU-11 | Reservar una cita por WhatsApp | Must | 13 | CU-03, CU-12 · H5 · #31, #33, #37, #38, #41 |
| HU-12 | Cancelar mi cita por WhatsApp | Must | 3 | CU-11 · H5 · #37, #38 |
| HU-13 | Consultar servicios y huecos libres por WhatsApp | Must | 3 | CU-13 · H5 · #37, #38 |
| HU-14 | Usar la app en mi móvil con el sistema desplegado | Must | 13 | Sin caso de uso (despliegue) · H6 · #43, #45, #46 |
| HU-15 | Que el asistente me hable en mi idioma | Should | 5 | CU-13 · H5 · #40 |
| HU-16 | Recuperar mi contraseña | Should | 3 | CU-05 · H2 · #10 |
| HU-17 | Ver si mi WhatsApp está conectado | Should | 3 | CU-06 · H4 · #30, #34 |

## 2. Historias de usuario

### HU-01 — Preparar la base del proyecto

**Como** equipo de desarrollo, **quiero** tener el repositorio con la estructura base del backend y de la app Android **para** poder desarrollar el resto de funcionalidades sobre una base común.

**Criterios de aceptación:**

- **Dado** que clono el repositorio, **cuando** miro su estructura, **entonces** encuentro las carpetas android/, backend/, supabase/ y docs/ en un mismo repositorio.
- **Dado** que arranco el backend, **cuando** llamo a GET /health, **entonces** responde {"status": "ok"}.
- **Dado** que abro la carpeta android/ en Android Studio, **cuando** ejecuto la app, **entonces** se muestra la pantalla inicial «Assistantfy».
- **Dado** que quiero subir un cambio, **cuando** abro una PR, **entonces** sigo las normas de Git/PR acordadas y la tarea aparece en el tablero.

**Prioridad:** Must **Puntos:** 2 **Origen:** Sin caso de uso (estructura técnica) · H1 · ya hecha

### HU-02 — Iniciar y cerrar sesión

**Como** propietario del negocio, **quiero** iniciar sesión con mi correo y contraseña **para** poder gestionar mi negocio desde la app.

**Criterios de aceptación:**

- **Dado** que tengo una cuenta, **cuando** introduzco mi correo y contraseña correctos, **entonces** entro en la pantalla principal de la app.
- **Dado** que introduzco unas credenciales incorrectas, **cuando** pulso «Sign in», **entonces** la app muestra un mensaje de error y me deja volver a intentarlo.
- **Dado** que ya he iniciado sesión, **cuando** cierro la app y la vuelvo a abrir, **entonces** sigo con la sesión iniciada.
- **Dado** que tengo la sesión iniciada, **cuando** cierro sesión, **entonces** vuelvo a la pantalla de inicio de sesión.

**Prioridad:** Must **Puntos:** 8 **Origen:** CU-01 (Iniciar sesión), CU-04 (Cerrar sesión) · H2 · #8, #10, #11

### HU-03 — Que solo yo vea los datos de mi negocio

**Como** propietario del negocio, **quiero** que solo yo pueda ver y cambiar los datos de mi negocio **para** que la información de mis clientes y mis citas esté protegida.

**Criterios de aceptación:**

- **Dado** que he iniciado sesión, **cuando** consulto servicios, trabajadores o citas, **entonces** solo veo los de mi negocio.
- **Dado** que alguien intenta leer o modificar datos de otro negocio, **cuando** hace la petición, **entonces** el sistema se la deniega.
- **Dado** que mi sesión ha caducado o se ha revocado, **cuando** intento hacer una operación, **entonces** el sistema no me deja.

**Prioridad:** Must **Puntos:** 5 **Origen:** CU-01 (Iniciar sesión) · H2 · #7, #9, #12

### HU-04 — Configurar los datos del negocio

**Como** propietario del negocio, **quiero** consultar y editar los datos de mi negocio **para** que la app y el asistente trabajen con información correcta.

**Criterios de aceptación:**

- **Dado** que he iniciado sesión, **cuando** abro los ajustes, **entonces** veo el nombre, el idioma, la zona horaria y el horario básico de mi negocio.
- **Dado** que cambio algún dato válido, **cuando** guardo, **entonces** se guarda y la app lo confirma.
- **Dado** que algún dato no es válido, **cuando** intento guardar, **entonces** la app muestra el error y no guarda nada.

**Prioridad:** Must **Puntos:** 3 **Origen:** CU-06 (Consultar y modificar datos del negocio) · H3 · #13, #18

### HU-05 — Gestionar los servicios

**Como** propietario del negocio, **quiero** crear, editar y desactivar los servicios que ofrezco **para** que solo se puedan reservar los que están disponibles.

**Criterios de aceptación:**

- **Dado** que estoy en la pantalla de servicios, **cuando** creo un servicio con nombre, precio y duración, **entonces** aparece en la lista.
- **Dado** que pongo un precio o una duración no válidos, **cuando** intento guardar, **entonces** la app me indica el error y no guarda el servicio.
- **Dado** que quiero desactivar un servicio, **cuando** lo confirmo, **entonces** el servicio se desactiva y ya no se puede reservar.

**Prioridad:** Must **Puntos:** 5 **Origen:** CU-07 (Gestionar servicios) · H3 · #14, #19

### HU-06 — Gestionar trabajadores y sus servicios

**Como** propietario del negocio, **quiero** dar de alta a mis trabajadores y asignarles los servicios que hacen **para** que cada cita se reserve con alguien que sepa hacer ese servicio.

**Criterios de aceptación:**

- **Dado** que estoy en la pantalla de trabajadores, **cuando** creo un trabajador, **entonces** aparece en la lista sin necesidad de crearle una cuenta.
- **Dado** que asigno servicios a un trabajador, **cuando** guardo, **entonces** solo se le pueden reservar citas de esos servicios.
- **Dado** que desactivo a un trabajador, **cuando** se consulta la disponibilidad, **entonces** ya no aparece para nuevas citas.

**Prioridad:** Must **Puntos:** 8 **Origen:** CU-08 (Gestionar trabajadores) · H3 · #15, #16, #20

### HU-07 — Configurar los horarios

**Como** propietario del negocio, **quiero** definir el horario semanal del negocio y de cada trabajador **para** que solo se reserven citas cuando se puede atender.

**Criterios de aceptación:**

- **Dado** que estoy en la pantalla de horarios, **cuando** añado una franja a un día y guardo, **entonces** el horario se guarda.
- **Dado** que una franja no es válida o se solapa con otra, **cuando** intento guardar, **entonces** la app muestra un error y no la guarda.
- **Dado** que un día está cerrado, **cuando** se consulta la disponibilidad de ese día, **entonces** no aparece ningún hueco.

**Prioridad:** Must **Puntos:** 5 **Origen:** CU-02 (Configurar horarios) · H3 · #17, #20

### HU-08 — Consultar la agenda de citas

**Como** propietario del negocio, **quiero** ver las citas de cada día **para** saber qué trabajo tengo.

**Criterios de aceptación:**

- **Dado** que he iniciado sesión, **cuando** abro la agenda, **entonces** veo una tarjeta por cada cita del día.
- **Dado** que estoy viendo un día, **cuando** cambio de día, **entonces** veo las citas de ese otro día.
- **Dado** que filtro por fecha, trabajador o estado, **cuando** aplico el filtro, **entonces** solo veo las citas que lo cumplen.
- **Dado** que un día no tiene citas o falla la carga, **cuando** lo abro, **entonces** la app muestra el estado vacío o el error.

**Prioridad:** Must **Puntos:** 5 **Origen:** CU-09 (Consultar citas) · H3 · #25, #26, #28

### HU-09 — Crear una cita a mano

**Como** propietario del negocio, **quiero** crear una cita desde la app **para** apuntar a los clientes que no reservan por WhatsApp.

**Criterios de aceptación:**

- **Dado** que elijo servicio, trabajador, fecha y cliente, **cuando** voy a elegir la hora, **entonces** la app me muestra los huecos libres que calcula el backend.
- **Dado** que he elegido un hueco libre, **cuando** confirmo, **entonces** la cita se crea y la app muestra la confirmación.
- **Dado** que ese hueco se ha ocupado mientras tanto, **cuando** confirmo, **entonces** la app me avisa y no se crea una cita duplicada.

**Prioridad:** Must **Puntos:** 8 **Origen:** CU-10 (Crear cita manualmente), CU-12 (Consultar disponibilidad) · H3 · #21, #22, #24, #27

### HU-10 — Cambiar el estado de una cita

**Como** propietario del negocio, **quiero** marcar una cita como completada, no presentada o cancelada **para** tener la agenda al día.

**Criterios de aceptación:**

- **Dado** que una cita está reservada, **cuando** la marco como completada o no presentada, **entonces** cambia su estado y la agenda se actualiza.
- **Dado** que cancelo una cita, **cuando** se consulta la disponibilidad, **entonces** ese hueco vuelve a estar libre.
- **Dado** que el cambio de estado no está permitido, **cuando** lo intento, **entonces** la app muestra un error y la cita no cambia.

**Prioridad:** Must **Puntos:** 3 **Origen:** CU-11 (Cancelar cita) · H3 · #23, #28

### HU-11 — Reservar una cita por WhatsApp

**Como** cliente, **quiero** pedir una cita por WhatsApp **para** reservar sin tener que llamar ni descargar ninguna app.

**Criterios de aceptación:**

- **Dado** que pido una cita por WhatsApp, **cuando** el asistente consulta la disponibilidad, **entonces** me propone huecos libres.
- **Dado** que elijo uno de los huecos, **cuando** se registra la cita, **entonces** recibo la confirmación por WhatsApp y el propietario la ve en la agenda de la app.
- **Dado** que el hueco ya no está libre o falla el registro, **cuando** el sistema lo detecta, **entonces** el asistente no me confirma la cita.

**Prioridad:** Must **Puntos:** 13 **Origen:** CU-03 (Reservar una cita), CU-12 (Consultar disponibilidad) · H5 · #31, #33, #37, #38, #41

### HU-12 — Cancelar mi cita por WhatsApp

**Como** cliente, **quiero** cancelar mi cita por WhatsApp **para** liberar el hueco si no puedo ir.

**Criterios de aceptación:**

- **Dado** que tengo una cita reservada, **cuando** le pido al asistente que la cancele, **entonces** la cita pasa a cancelada y recibo la confirmación.
- **Dado** que he cancelado una cita, **cuando** el propietario abre la agenda, **entonces** la ve como cancelada.

**Prioridad:** Must **Puntos:** 3 **Origen:** CU-11 (Cancelar cita) · H5 · #37, #38

### HU-13 — Consultar servicios y huecos libres por WhatsApp

**Como** cliente, **quiero** preguntar por WhatsApp qué servicios hay y cuándo hay huecos **para** decidir si reservo.

**Criterios de aceptación:**

- **Dado** que pregunto por los servicios, **cuando** el asistente responde, **entonces** me da los servicios activos del negocio.
- **Dado** que pregunto por huecos para un servicio y un día, **cuando** el asistente responde, **entonces** me da los huecos libres reales de ese día.

**Prioridad:** Must **Puntos:** 3 **Origen:** CU-13 (Consultar información del negocio) · H5 · #37, #38

### HU-14 — Usar la app en mi móvil con el sistema desplegado

**Como** propietario del negocio, **quiero** instalar la app en mi móvil y que funcione contra el servidor publicado **para** poder usarla en mi negocio de verdad, no solo en local.

**Criterios de aceptación:**

- **Dado** que instalo la APK, **cuando** la abro en un dispositivo o emulador, **entonces** funciona sin configurar nada a mano.
- **Dado** que el backend está desplegado, **cuando** la app o WhatsApp le hacen peticiones, **entonces** responde por HTTPS y /health devuelve ok.
- **Dado** que se revisan los registros del servidor, **cuando** se consultan, **entonces** no aparecen contraseñas, tokens ni mensajes completos innecesarios.

**Prioridad:** Must **Puntos:** 13 **Origen:** Sin caso de uso (despliegue) · H6 · #43, #45, #46

### HU-15 — Que el asistente me hable en mi idioma

**Como** cliente, **quiero** que el asistente me responda en español o en inglés **para** entenderle bien.

**Criterios de aceptación:**

- **Dado** que escribo en español, **cuando** el asistente responde, **entonces** lo hace en español.
- **Dado** que escribo en inglés, **cuando** el asistente responde, **entonces** lo hace en inglés.

**Prioridad:** Should **Puntos:** 5 **Origen:** CU-13 (Consultar información del negocio) · H5 · #40

### HU-16 — Recuperar mi contraseña

**Como** propietario del negocio, **quiero** recuperar mi contraseña **para** poder volver a entrar si la olvido.

**Criterios de aceptación:**

- **Dado** que he olvidado la contraseña, **cuando** pido recuperarla con mi correo, **entonces** la app me muestra que se ha enviado la recuperación.
- **Dado** que el correo no tiene un formato válido, **cuando** envío el formulario, **entonces** la app me indica el error.

**Prioridad:** Should **Puntos:** 3 **Origen:** CU-05 (Recuperar contraseña) · H2 · #10

### HU-17 — Ver si mi WhatsApp está conectado

**Como** propietario del negocio, **quiero** ver en los ajustes si el número de WhatsApp de mi negocio está conectado **para** saber si el asistente está atendiendo a mis clientes.

**Criterios de aceptación:**

- **Dado** que mi número está vinculado, **cuando** abro los ajustes, **entonces** veo el número como conectado.
- **Dado** que hay un error con WhatsApp, **cuando** abro los ajustes, **entonces** veo el error sin que se muestre ninguna credencial.

**Prioridad:** Should **Puntos:** 3 **Origen:** CU-06 (Consultar y modificar datos del negocio) · H4 · #30, #34

## 3. Registro de la estimación (Planning Poker)

Anotar solo las historias en las que hubo una diferencia grande entre estimaciones.

| ID | Estimaciones iniciales | Estimación final | Qué se descubrió en la discusión |
|---|---|---|---|
| HU-09 | Raúl: 5 · Javi: 13 | 8 | Raúl solo había pensado en el formulario, pero Javi tuvo en cuenta que detrás hay que calcular los huecos libres y evitar que dos citas se pisen. Lo dejamos en 8. |
| HU-11 | Raúl: 8 · Javi: 21 | 13 | Es la más larga porque hay que conectar WhatsApp, montar el agente y probarlo todo junto. La dejamos en 13 y, si se nos hace muy grande, la partimos en dos. |
| HU-12 | Raúl: 8 · Javi: 3 | 3 | Raúl la puso alta, pero cuando esté hecha la HU-11, cancelar es poco más que añadirle otra función al agente. Nos quedamos con 3. |
| HU-13 | Raúl: 13 · Javi: 3 | 3 | Raúl había metido aquí el montaje del agente, pero eso ya va en la HU-11. Consultar servicios y huecos aprovecha lo que ya está hecho, así que 3. |
| HU-15 | Raúl: 8 · Javi: 2 | 5 | Casi todo es configurar el agente para que conteste en el idioma del cliente, pero hay que probarlo en español y en inglés. Acordamos 5. |
| HU-16 | Raúl: 5 · Javi: 2 | 3 | Supabase ya manda el correo de recuperación; solo falta hacer la pantalla y comprobar que funciona. Acordamos 3. |

## 4. Historias divididas

| Épica o historia original | Se divide en |
|---|---|
| H1 — Preparación | HU-01 |
| H2 — Autenticación | HU-02, HU-03, HU-16 |
| H3 — Gestión de reservas | HU-04, HU-05, HU-06, HU-07, HU-08, HU-09, HU-10 |
| H4 — Integración WhatsApp | HU-17 |
| H5 — Agente IA integrado | HU-11, HU-12, HU-13, HU-15 |
| H6 — Entrega final | HU-14 (la memoria, los diagramas y la defensa no son historias) |

## 5. Comprobación INVEST

| Criterio | ¿Se cumple en todas las historias? | Historias que hay que revisar |
|---|---|---|
| Independiente | Parcial | HU-11, HU-12 y HU-13 dependen de HU-05, HU-06 y HU-07 (sin servicios ni horarios no hay nada que reservar). Todas dependen de HU-01, ya hecha. |
| Negociable | Sí | — |
| Valiosa | Sí | HU-01 y HU-03 son más técnicas: HU-01 deja lista la base sobre la que se construye todo y HU-03 protege los datos del propietario. |
| Estimable | Parcial | HU-11 depende del framework de IA, que aún está por elegir (#36). |
| Pequeña | Parcial | HU-11 es la más grande; si en el Planning Poker sale muy alta, se puede dividir en «el asistente entiende la petición» y «el sistema registra y confirma la cita». |
| Comprobable | Sí | Todas tienen criterios Dado / Cuando / Entonces. |
