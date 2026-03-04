# 🔧 GUÍA DE SETUP - Meta, TikTok y Twitter

## INTRODUCCIÓN

Esta guía te enseña cómo crear las aplicaciones necesarias en Meta, TikTok y Twitter para que tu Gestor de Redes PRO C funcione con publicación automática.

**Tiempo estimado: 30-45 minutos**

---

## 📘 PARTE 1: META (FACEBOOK E INSTAGRAM)

### PASO 1: Crear App en Meta Developers

1. Ve a **https://developers.facebook.com/**
2. Click en **"Mis Apps"** (arriba a la derecha)
3. Click en **"Crear Aplicación"**
4. Selecciona tipo: **"Otra cosa"** → **Siguiente**
5. Rellena:
   - **Nombre de la aplicación:** `Gestor Redes PRO`
   - **Email de contacto:** Tu email
   - **Propósito:** `Gestión de redes sociales`
6. Click **"Crear aplicación"**

### PASO 2: Obtener App ID y App Secret

1. En tu app, ve a **Configuración** → **Información básica**
2. Copia:
   - `App ID` → Guarda en `.env` como `FACEBOOK_APP_ID`
   - `Clave secreta` → Guarda en `.env` como `FACEBOOK_APP_SECRET`

### PASO 3: Configurar Credenciales de OAuth

1. Ve a **Configuración** → **Configuración básica**
2. En **URI de redirección válidos de OAuth**, agrega:
   ```
   http://localhost:5000/auth/facebook/callback
   ```
   (O tu URL si está en producción)

3. En **Dominios de aplicación**, agrega:
   ```
   localhost
   ```
   (O tu dominio en producción)

### PASO 4: Agregar Producto "Facebook Login"

1. En tu app, ve a **Productos** (panel izquierdo)
2. Busca **"Facebook Login"** → Click **"Configurar"**
3. Selecciona **"Web"**
4. En **URI de redirección válidos de OAuth**, agrega:
   ```
   http://localhost:5000/auth/facebook/callback
   ```
5. Click **"Guardar cambios"**

### PASO 5: Obtener Facebook Page Access Token

1. Ve a **Herramientas** → **Explorador de Graph API**
2. En el dropdown de arriba, selecciona tu app
3. En el campo de **Token de acceso**, click en el icono de la llave
4. Selecciona **"Obtener token de página"**
5. Selecciona tu página de Facebook
6. Copia el token → Guarda en `.env` como `FACEBOOK_PAGE_ACCESS_TOKEN`

### PASO 6: Obtener Facebook Page ID

1. En el Explorador de Graph API, en el campo de búsqueda, escribe:
   ```
   me?fields=id,name
   ```
2. Click **"Enviar"**
3. Copia el `id` → Guarda en `.env` como `FACEBOOK_PAGE_ID`

### PASO 7: Agregar Producto "Instagram Graph API"

1. En tu app, ve a **Productos**
2. Busca **"Instagram Graph API"** → Click **"Configurar"**
3. Ve a **Configuración** → **Básica**
4. Copia el **App ID** (mismo que Facebook)

### PASO 8: Obtener Instagram Business Account ID

1. En el Explorador de Graph API, escribe:
   ```
   {FACEBOOK_PAGE_ID}?fields=instagram_business_account
   ```
2. Reemplaza `{FACEBOOK_PAGE_ID}` con tu ID de página
3. Copia el `id` de instagram_business_account
4. Guarda en `.env` como `INSTAGRAM_BUSINESS_ACCOUNT_ID`

✅ **LISTO: Facebook e Instagram configurados**

---

## 🎵 PARTE 2: TIKTOK

### PASO 1: Crear Cuenta en TikTok Developers

1. Ve a **https://developers.tiktok.com/**
2. Click **"Sign Up"** (si no tienes cuenta)
3. Usa tu email o cuenta de TikTok
4. Verifica tu email

### PASO 2: Crear Aplicación

1. En el dashboard, click **"+ Create an app"**
2. Nombre: `Gestor Redes PRO`
3. Tipo: `Video Editing Tool` (o `Social Media Management`)
4. Click **"Create"**

### PASO 3: Obtener Client Key y Client Secret

1. En tu app, ve a **Development** → **Authentication**
2. Copia:
   - `Client Key` → Guarda en `.env` como `TIKTOK_CLIENT_KEY`
   - `Client Secret` → Guarda en `.env` como `TIKTOK_CLIENT_SECRET`

### PASO 4: Configurar Redirect URI

1. En **Authentication**, en **Redirect URIs**, agrega:
   ```
   http://localhost:5000/auth/tiktok/callback
   ```
2. Click **"Save"**

### PASO 5: Solicitar Acceso a APIs

1. Ve a **Products** → **Video Upload API**
2. Click **"Apply"**
3. Completa el formulario:
   - **Uso:** `Publicar videos en TikTok automáticamente`
   - **URL:** Tu dominio
4. Espera aprobación (24-48 horas)

### PASO 6: Obtener TikTok Access Token

Una vez aprobado:

1. Ve a **Development** → **Authentication**
2. En **Generate Access Token**, click en tu cuenta TikTok
3. Autoriza la app
4. Copia el token → Guarda en `.env` como `TIKTOK_ACCESS_TOKEN`

✅ **LISTO: TikTok configurado**

---

## 𝕏 PARTE 3: TWITTER/X

### PASO 1: Crear App en Twitter Developer

1. Ve a **https://developer.twitter.com/en/portal/dashboard**
2. Click **"+ Create App"**
3. Nombre: `Gestor Redes PRO`
4. Click **"Next"**

### PASO 2: Completar Formulario de Creación

1. **Use case:** `Publishing`
2. **Description:** `Gestión automática de redes sociales`
3. Acepta términos
4. Click **"Next"**

### PASO 3: Obtener API Keys

1. En tu app, ve a **Keys and Tokens**
2. En **API Key and Secret**, copia:
   - `API Key` → Guarda en `.env` como `TWITTER_API_KEY`
   - `API Secret Key` → Guarda en `.env` como `TWITTER_API_SECRET`

### PASO 4: Configurar OAuth 2.0

1. En **Keys and Tokens**, ve a **OAuth 2.0 Settings**
2. Click **"Edit"**
3. En **Callback URIs**, agrega:
   ```
   http://localhost:5000/auth/twitter/callback
   ```
4. En **Website URL**, agrega:
   ```
   http://localhost:5000
   ```
5. En **Terms of Service** y **Privacy Policy**, puedes agregar o dejar en blanco
6. Click **"Save"**

### PASO 5: Obtener Bearer Token

1. En **Keys and Tokens**, en **Bearer Token**, copia el token
2. Guarda en `.env` como `TWITTER_BEARER_TOKEN`

### PASO 6: Generar Access Token y Secret

1. En **Keys and Tokens**, ve a **Access Token & Secret**
2. Click **"Regenerate"** (si es necesario)
3. Copia:
   - `Access Token` → Guarda como `TWITTER_ACCESS_TOKEN`
   - `Access Token Secret` → Guarda como `TWITTER_ACCESS_TOKEN_SECRET`

✅ **LISTO: Twitter/X configurado**

---

## 🔐 CONFIGURACIÓN FINAL

### Generar Encryption Key

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Copia la salida en `.env` como `ENCRYPTION_KEY`

### Generar Secret Key

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copia la salida en `.env` como `SECRET_KEY`

### Verificar archivo .env

Tu `.env` debe tener TODAS estas variables:

```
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

SECRET_KEY=xxx
ENCRYPTION_KEY=xxx
```

---

## ✅ CHECKLIST FINAL

- [ ] App de Facebook creada
- [ ] App Secret obtenido
- [ ] Facebook Page Token obtenido
- [ ] Instagram Account ID obtenido
- [ ] App de TikTok creada (aprobada)
- [ ] TikTok Access Token obtenido
- [ ] App de Twitter creada
- [ ] Twitter Bearer Token obtenido
- [ ] Twitter Access Tokens obtenidos
- [ ] `.env` completamente lleno
- [ ] `ENCRYPTION_KEY` generada
- [ ] `SECRET_KEY` generada

✅ **¡LISTO PARA VENDER!**

---

## 🆘 TROUBLESHOOTING

### "Invalid OAuth Redirect URI"
- Verifica que la URL sea exactamente: `http://localhost:5000/auth/[red]/callback`
- En producción, cambia `localhost` por tu dominio

### "Invalid App Secret"
- Verifica que copiaste correctamente sin espacios
- No compartas tu `APP_SECRET` públicamente

### "TikTok approval pending"
- TikTok tarda 24-48 horas en aprobar
- Mientras tanto, puedes usar tokens manuales

### "Token expirado"
- Los access tokens de OAuth generalmente duran 60 días
- Implementa refresh token flow si es necesario

---

## 📞 SOPORTE

Si tienes problemas:
1. Verifica que copiaste los valores correctamente
2. Asegúrate de que la app está en **"Live"** (no Desarrollo)
3. Contacta a Meta, TikTok o Twitter support

