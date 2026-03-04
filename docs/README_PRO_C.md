# 🎨 GESTOR DE REDES SOCIALES PRO C

**Plataforma profesional de gestión de redes sociales con publicación automática, auditoría completa y gestión de equipos.**

**Versión:** 1.0.0  
**Precio:** $8,000  
**Estado:** Listo para vender ✅

---

## 📋 CONTENIDO

1. [Características](#características)
2. [Requisitos](#requisitos)
3. [Instalación Local](#instalación-local)
4. [Configuración](#configuración)
5. [Deploy en Railway](#deploy-en-railway)
6. [Estructura de Carpetas](#estructura)
7. [Endpoints API](#endpoints)
8. [Guía Rápida](#guía-rápida)
9. [Troubleshooting](#troubleshooting)
10. [Próximos Pasos](#próximos-pasos)

---

## ✨ CARACTERÍSTICAS {#características}

### 🎯 CORE
- ✅ Login/Registro de usuarios
- ✅ Dashboard profesional con estadísticas
- ✅ Crear posts en múltiples redes sociales
- ✅ Programación automática de publicaciones
- ✅ Calendario visual de posts

### 🔗 REDES SOCIALES
- ✅ **Facebook** - Publicación automática con API Graph
- ✅ **Instagram** - Integración con Facebook (mismo token)
- ✅ **TikTok** - Publicación automática de videos
- ✅ **Twitter/X** - Publicación de tweets automática

### 👥 GESTIÓN DE EQUIPOS
- ✅ Sistema de usuarios empresa (trabajadores)
- ✅ Roles: Admin, Editor, Visualizador
- ✅ Generación automática de contraseñas
- ✅ Permisos granulares por rol
- ✅ Agregar/eliminar miembros

### 🔐 SEGURIDAD
- ✅ Autenticación JWT
- ✅ Encriptación de tokens OAuth
- ✅ Contraseñas hasheadas con Werkzeug
- ✅ Validación de permisos en cada endpoint
- ✅ HTTPS en producción

### 📋 AUDITORÍA
- ✅ Registro de TODAS las acciones
- ✅ Quién hizo qué, cuándo y dónde
- ✅ Panel de auditoría con filtros avanzados
- ✅ Historial completo (máx 100 últimas acciones)
- ✅ Exportable para investigaciones

### 🚀 ESCALABILIDAD
- ✅ SQLite para desarrollo (fácil de migrar)
- ✅ Diseño compatible con PostgreSQL/MySQL
- ✅ Deploy en Railway (hosting en la nube)
- ✅ Auto-escalado según demanda
- ✅ Backups automáticos

---

## 📦 REQUISITOS {#requisitos}

### Desarrollo Local
- **Python:** 3.9 o superior
- **pip:** Gestor de paquetes Python
- **Git:** Control de versiones (opcional)

### Instalación
```bash
python --version  # Verificar versión
pip --version     # Verificar pip
```

### Producción (Railway)
- Cuenta en **https://railway.app** (gratis)
- Código en **GitHub** (gratis)
- Dominio (opcional, Railway proporciona uno)

---

## 🚀 INSTALACIÓN LOCAL {#instalación-local}

### PASO 1: Clonar/Descargar el Proyecto

```bash
# Si usas Git
git clone <tu-repo>
cd gestor-redes-pro-c

# Si descargaste ZIP
unzip gestor-redes-pro-c.zip
cd gestor-redes-pro-c
```

### PASO 2: Crear Carpeta de Templates

```bash
mkdir -p templates
```

### PASO 3: Instalar Dependencias

```bash
pip install -r requirements_pro_c.txt
```

**Esto instala:**
- Flask (framework web)
- PyJWT (autenticación)
- cryptography (encriptación)
- requests (llamadas a APIs)
- python-dotenv (variables de entorno)

### PASO 4: Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Abrir .env en tu editor
code .env
# O editar manualmente los valores
```

Edita `.env` y completa:

```
SECRET_KEY=tu-clave-secreta-aqui
ENCRYPTION_KEY=tu-clave-encriptacion-aqui
FACEBOOK_APP_ID=xxx
FACEBOOK_APP_SECRET=xxx
FACEBOOK_PAGE_ACCESS_TOKEN=xxx
FACEBOOK_PAGE_ID=xxx
INSTAGRAM_BUSINESS_ACCOUNT_ID=xxx
TIKTOK_CLIENT_KEY=xxx
TIKTOK_CLIENT_SECRET=xxx
TIKTOK_ACCESS_TOKEN=xxx
TWITTER_API_KEY=xxx
TWITTER_API_SECRET=xxx
TWITTER_BEARER_TOKEN=xxx
TWITTER_ACCESS_TOKEN=xxx
TWITTER_ACCESS_TOKEN_SECRET=xxx
```

### PASO 5: Generar Claves Seguras

**Generar SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

**Generar ENCRYPTION_KEY:**
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Copia los resultados en `.env`

### PASO 6: Correr la Aplicación

```bash
python app_pro_c.py
```

**Verás:**
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### PASO 7: Acceder en Navegador

```
http://localhost:5000
```

✅ Verás la página de login

---

## ⚙️ CONFIGURACIÓN {#configuración}

### Estructura de Archivos

```
gestor-redes-pro-c/
├── app_pro_c.py                    ← Backend principal
├── requirements_pro_c.txt          ← Dependencias
├── .env                            ← Variables de entorno (NO subir a GitHub)
├── .env.example                    ← Template de .env
├── .gitignore                      ← Archivos a ignorar en Git
├── data/
│   └── backups/                    ← Backups automáticos
├── templates/
│   ├── login_pro.html              ← Página de login
│   ├── dashboard_pro_c.html        ← Dashboard principal
│   ├── conexiones.html             ← Panel de conexiones
│   └── admin_auditoria.html        ← Panel de auditoría
├── docs/
│   ├── GUIA_SETUP_META_TIKTOK.md   ← Cómo configurar Meta/TikTok
│   ├── GUIA_CLIENTE.md             ← Manual para cliente final
│   └── README_PRO_C.md             ← Este archivo
└── ek_soluciones_pro_c.db          ← BD SQLite (creada automáticamente)
```

### Variables de Entorno Importantes

```bash
SECRET_KEY                  # Clave para JWT (CAMBIAR EN PRODUCCIÓN)
ENCRYPTION_KEY             # Clave para encriptar tokens OAuth
FACEBOOK_APP_SECRET        # ⚠️ NUNCA COMPARTIR
TWITTER_BEARER_TOKEN       # ⚠️ NUNCA COMPARTIR
DEBUG                      # False en producción
PORT                       # Puerto (default 5000)
```

### Obtener Credenciales

Ver: `GUIA_SETUP_META_TIKTOK.md`

---

## 🌍 DEPLOY EN RAILWAY {#deploy-en-railway}

Railway es hosting GRATIS y profesional. Aquí está cómo deployar:

### PASO 1: Crear Cuenta Railway

1. Ve a **https://railway.app**
2. Click **"Start Project"**
3. Sign up con GitHub o email

### PASO 2: Conectar GitHub

1. En Railway, click **"New"** → **"Project"**
2. Click **"Deploy from GitHub"**
3. Autoriza Railway con tu GitHub
4. Selecciona tu repositorio `gestor-redes-pro-c`

### PASO 3: Configurar Variables de Entorno

1. En Railway, ve a tu proyecto
2. Click **"Variables"**
3. Agrega TODAS las variables de tu `.env`:

```
SECRET_KEY=xxx
ENCRYPTION_KEY=xxx
FACEBOOK_APP_ID=xxx
FACEBOOK_APP_SECRET=xxx
... etc
```

### PASO 4: Deploy Automático

1. Railway detecta `app_pro_c.py` automáticamente
2. Lee `requirements_pro_c.txt` e instala dependencias
3. Ejecuta la app
4. En 2-5 minutos estará en vivo

**Tu URL:** `https://gestor-redes-pro-c-production.up.railway.app`

### PASO 5: Actualizar Variables de OAUTH

En tu `.env` de `.env.example` (para local) cambiar:

```bash
# LOCAL
FACEBOOK_REDIRECT_URI=http://localhost:5000/auth/facebook/callback

# PRODUCCIÓN (Railway)
FACEBOOK_REDIRECT_URI=https://gestor-redes-pro-c-production.up.railway.app/auth/facebook/callback
```

Agregar esta URL en:
- Meta Developers
- TikTok Developer
- Twitter Developer

### PASO 6: Verificar Deploy

1. Abre tu URL de Railway
2. Intenta login
3. Crea un post de prueba
4. Verifica auditoría

✅ **¡Listo en producción!**

---

## 📁 ESTRUCTURA DE CARPETAS {#estructura}

### app_pro_c.py

```python
# AUTENTICACIÓN
/api/registro       - Registrar nuevo usuario
/api/login          - Login con email/contraseña

# USUARIOS EMPRESA
/api/equipos        - GET/POST/DELETE miembros del equipo

# REDES SOCIALES
/api/redes-conectadas    - GET redes conectadas
/api/conectar-red/<red>  - POST conectar red con token

# POSTS
/api/posts          - GET/POST posts
/api/posts/<id>     - DELETE post

# AUDITORÍA
/api/auditoria      - GET historial de auditorías

# PÁGINAS
/               - Login
/dashboard      - Panel principal
/conexiones     - Panel de conexiones
/auditoria      - Panel de auditoría
```

### Base de Datos (SQLite)

**Tablas:**
```sql
usuarios                -- Usuarios principales (Admin)
usuarios_empresa        -- Trabajadores con roles
redes_conectadas        -- Tokens encriptados de redes
posts_usuario          -- Posts creados
auditoria              -- Registro de todas las acciones
equipos                -- Compatibilidad con versiones anteriores
```

---

## 🔌 ENDPOINTS API {#endpoints}

### Autenticación

```
POST /api/registro
Body: {
  "email": "user@example.com",
  "password": "password123",
  "nombre": "Juan Pérez",
  "empresa": "Mi Empresa"
}
Response: {
  "exito": true,
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "usuario_id": 1
}
```

```
POST /api/login
Body: {
  "email": "user@example.com",
  "password": "password123"
}
Response: {
  "exito": true,
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "usuario_id": 1,
  "nombre": "Juan Pérez",
  "tipo": "admin"
}
```

### Equipos

```
GET /api/equipos
Headers: Authorization: Bearer {token}
Response: {
  "exito": true,
  "equipos": [
    {
      "id": 1,
      "nombre": "Carlos López",
      "email": "carlos@empresa.com",
      "rol": "editor",
      "permiso_lectura": 1,
      "permiso_escritura": 1
    }
  ]
}
```

```
POST /api/equipos
Headers: Authorization: Bearer {token}
Body: {
  "nombre": "Carlos López",
  "email": "carlos@empresa.com",
  "rol": "editor"
}
Response: {
  "exito": true,
  "mensaje": "Miembro agregado",
  "usuario": "Carlos López",
  "email": "carlos@empresa.com",
  "password_temp": "abc123XYZ"
}
```

```
DELETE /api/equipos/{id}
Headers: Authorization: Bearer {token}
Response: {"exito": true}
```

### Redes

```
GET /api/redes-conectadas
Headers: Authorization: Bearer {token}
Response: {
  "exito": true,
  "redes": [
    {
      "id": 1,
      "red_social": "facebook",
      "usuario_red": "@mi_pagina",
      "conectado": 1
    }
  ]
}
```

```
POST /api/conectar-red/facebook
Headers: Authorization: Bearer {token}
Body: {
  "token": "abc123token...",
  "usuario_red": "@mi_pagina"
}
Response: {
  "exito": true,
  "mensaje": "facebook conectado exitosamente"
}
```

### Posts

```
POST /api/posts
Headers: Authorization: Bearer {token}
Body: {
  "marca": "General",
  "titulo": "Mi primer post",
  "contenido": "Contenido del post...",
  "fecha_programada": "2024-03-15",
  "hora_programada": "14:30",
  "estado": "publicado",
  "redes_seleccionadas": ["facebook", "instagram"]
}
Response: {
  "exito": true,
  "id": 1
}
```

```
GET /api/posts
Headers: Authorization: Bearer {token}
Response: {
  "exito": true,
  "posts": [...]
}
```

```
DELETE /api/posts/{id}
Headers: Authorization: Bearer {token}
Response: {"exito": true}
```

### Auditoría

```
GET /api/auditoria
Headers: Authorization: Bearer {token}
Response: {
  "exito": true,
  "auditoria": [
    {
      "id": 1,
      "nombre_usuario": "Juan Pérez",
      "accion": "CREAR_POST",
      "descripcion": "Post creado",
      "resultado": "éxito",
      "fecha": "2024-03-04 14:30:00"
    }
  ]
}
```

---

## 🎯 GUÍA RÁPIDA {#guía-rápida}

### Para Desarrollador

```bash
# 1. Setup local
git clone <repo>
cd gestor-redes-pro-c
pip install -r requirements_pro_c.txt

# 2. Configurar .env
cp .env.example .env
# Editar .env con tus valores

# 3. Correr local
python app_pro_c.py

# 4. Verificar
curl http://localhost:5000/
```

### Para Cliente

```
1. Recibe URL de la plataforma
2. Registrarse (crear cuenta)
3. Ir a "🔗 Conectar Redes"
4. Pegar tokens de Facebook, TikTok, etc.
5. Ir a Dashboard
6. Click "➕ Crear Post"
7. Llenar formulario
8. Click "Guardar"
9. ✅ Post publicado automáticamente
```

### Para Admin (Tú)

```
1. Login como admin
2. Ir a "👥 Equipo"
3. Click "➕ Agregar Miembro"
4. Llenar datos
5. Copiar contraseña temporal
6. Enviar al miembro
7. En "📋 Auditoría" ver todas sus acciones
```

---

## 🆘 TROUBLESHOOTING {#troubleshooting}

### "ModuleNotFoundError: No module named 'flask'"

```bash
pip install -r requirements_pro_c.txt
```

### "Invalid OAuth Redirect URI"

Verifica que en Meta/TikTok/Twitter Developer configuraste:
```
http://localhost:5000/auth/[red]/callback
```

En producción (Railway):
```
https://tu-dominio.up.railway.app/auth/[red]/callback
```

### "database is locked"

Reinicia el servidor:
```bash
Ctrl + C
python app_pro_c.py
```

### "Token inválido"

El JWT expiró (30 días). El usuario debe hacer login de nuevo.

### "Connection refused" en Railway

Espera 2-3 minutos después de hacer push. Railway está instalando dependencias.

### Posts no se publican automáticamente

1. Verifica en "🔗 Conectar Redes" que la red esté conectada
2. Revisa "📋 Auditoría" para ver el error
3. Verifica que el token no expiró

---

## 🚀 PRÓXIMOS PASOS {#próximos-pasos}

### Fase 1: LANZAMIENTO (HOY)

- [x] Código listo
- [x] Deploy en Railway
- [x] Documentación completa
- [ ] **Crea 3 apps en Meta Developers, TikTok, Twitter**
- [ ] **Completa `.env` con credenciales reales**
- [ ] **Prueba local**: Crea un post y verifica
- [ ] **Prueba producción**: Deploy en Railway y prueba
- [ ] **Entrega al cliente**: Proporciona URL + manual

### Fase 2: PRIMEROS CLIENTES (SEMANA 1-2)

- [ ] Lanza a 5 clientes piloto
- [ ] Recibe feedback
- [ ] Ajusta según feedback
- [ ] Crea casos de éxito
- [ ] Empieza a vender en redes sociales

### Fase 3: ESCALA (MES 2-3)

- [ ] 10+ clientes activos
- [ ] $1000+/mes en ingresos
- [ ] Sistema automático de onboarding
- [ ] Mejorar documentación basado en preguntas

### Mejoras Futuras

- [ ] Integración con Google Analytics
- [ ] Análisis de sentimiento en comentarios
- [ ] Publicación automática en grupos de Facebook
- [ ] Integración con LinkedIn
- [ ] Dashboard de estadísticas avanzadas
- [ ] API pública para partners
- [ ] Aplicación móvil
- [ ] Más idiomas

---

## 📞 SOPORTE TÉCNICO

**Para problemas técnicos:**

1. Revisa `GUIA_SETUP_META_TIKTOK.md`
2. Revisa la sección Troubleshooting
3. Revisa logs en `logs/app.log`
4. Contacta: soporte@gestoredespro.com

---

## 📄 LICENCIA

**Propietario:** [Tu nombre]  
**Precio:** $8,000 (versión completa)  
**Soporte incluido:** Sí (30 días)

---

## ✅ CHECKLIST PRE-VENTA

Antes de vender a un cliente:

- [ ] `.env` completamente lleno (SIN valores por defecto)
- [ ] Deploy en Railway probado
- [ ] Login/Registro funcionando
- [ ] Conexión de redes probada
- [ ] Creación de posts probada
- [ ] Auditoría registrando acciones
- [ ] Gestión de equipo probada
- [ ] Manual (GUIA_CLIENTE.md) entregado
- [ ] Acceso a plataforma confirmado
- [ ] Primera sesión de capacitación completada

---

## 🎉 ¡LISTO PARA VENDER!

Tu plataforma está lista. El código es profesional, seguro y escalable.

**Próximos pasos:**
1. Configura credenciales de Meta, TikTok, Twitter
2. Prueba en local
3. Deploy en Railway
4. Vende por $8,000 por cliente

**Ganancias estimadas:**
- 5 clientes: $40,000
- 10 clientes: $80,000
- 20 clientes: $160,000

**¡Éxito!** 🚀

