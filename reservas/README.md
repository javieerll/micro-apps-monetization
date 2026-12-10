# Reservas · barberías y peluquerías (TRASNIA)

App de citas para barberías y peluquerías. Cada negocio tiene su enlace: `?n=<slug>` (demo: `?n=demo-barberia`). La app del negocio (agenda, avisos y ajustes) está en `/negocio/`, con su propio icono.

- Datos y seguridad: Supabase «trasnia app», tablas `res_*` y funciones `res_reservar`, `res_ocupado`, `res_mis_citas`, `res_anular`.
- Recordatorios por WhatsApp: flujo n8n «TRASNIA · Recordatorios de citas (barberías)».
- Instalable en el móvil (manifest + service worker).

## Publicar en Vercel (0 €)
Importa el repositorio, pon **Root Directory** en `reservas`, sin comando de build, y **Deploy**.
