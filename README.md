# MiSitio - Demo con Flask, Tailwind y SQLite

Características:
- Sitio web con páginas: Inicio, Registro, Login, Recuperar, Contáctanos, Ayuda, Mapa del sitio, Buzón, Chat, Admin.
- Validación: frontend (JS + HTML5), backend (WTForms), validación humana (admin aprueba usuarios).
- Plantillas con Tailwind (CDN).
- Base de datos SQLite y SQLAlchemy (OOP).
- Docker + docker-compose para levantar el servicio.

Instrucciones rápidas:

1. Construir y correr con Docker Compose:

```bash
docker-compose build
docker-compose up
```

2. Abrir http://localhost:5000

Notas:
- Para crear un administrador manualmente, ingresa en la base `site.db` y marca `is_admin = 1` en un usuario.
- Este proyecto es un esqueleto educativo y no está listo para producción sin mejoras de seguridad.
