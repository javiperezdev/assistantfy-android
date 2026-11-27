# Assistantfy

App móvil para que un negocio gestione las reservas de citas: los clientes reservan, cancelan citas y resuelven dudas, y el negocio administra su equipo y su agenda.

## Qué va a ser

Assistantfy es un asistente que gestiona las reservas de un negocio. Permite:

- **Cliente**: reservar y cancelar citas y resolver dudas sobre horarios y servicios.
- **Negocio**: configurar trabajadores, servicios y horarios, y consultar y cambiar el estado de las citas (reservada, completada, no presentada, cancelada).

Tecnologías: app Android en **Kotlin + Jetpack Compose**, API en **FastAPI**, base de datos **PostgreSQL en Supabase** y autenticación con **Supabase Auth**.

> Estado actual (M0): solo la estructura técnica base, sin lógica de negocio.

## Estructura

```
assistantfy-android/
├── android/    # App Android (Kotlin + Jetpack Compose)
├── backend/    # API Python (FastAPI)
├── supabase/   # Migraciones y configuración de Supabase (futuro)
├── docs/       # Documentación
└── .github/    # Plantillas y workflows (futuro)
```

## Backend (FastAPI)

Requisitos: Python 3.11+. Abre la carpeta `backend/` en VS Code y usa la terminal integrada:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```

El servidor queda en <http://127.0.0.1:8000>. Endpoint de salud: `GET /health` → `{"status": "ok"}`.

Ejecutar las pruebas:

```bash
cd backend
source .venv/bin/activate
python -m pytest
```

## Android (Jetpack Compose)

1. Abre Android Studio y selecciona **Open** → carpeta `android/`.
2. Deja que Gradle sincronice las dependencias.
3. Ejecuta la app en un emulador o dispositivo.

La pantalla inicial muestra "Assistantfy".

Compilar desde terminal:

```bash
cd android
./gradlew assembleDebug
```
