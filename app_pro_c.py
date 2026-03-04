from flask import Flask, render_template, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import sqlite3
import jwt
import functools
import os
from dotenv import load_dotenv
from cryptography.fernet import Fernet

# ==================== CARGAR .env ====================
load_dotenv()

app = Flask(__name__)

# ==================== CLAVES DESDE .env ====================
SECRET_KEY = os.getenv('SECRET_KEY', 'default-secret-key-do-not-use-in-production')
ENCRYPTION_KEY_STR = os.getenv('ENCRYPTION_KEY', 'fernet-key-temp-development-only-12345678901234567890===')

app.config['SECRET_KEY'] = SECRET_KEY

try:
    cipher_suite = Fernet(ENCRYPTION_KEY_STR.encode())
except Exception as e:
    print(f"⚠️ Error con ENCRYPTION_KEY: {e}")
    print("Usando clave temporal...")
    ENCRYPTION_KEY_STR = 'fernet-key-temp-development-only-12345678901234567890==='
    cipher_suite = Fernet(ENCRYPTION_KEY_STR.encode())

def get_db():
    conn = sqlite3.connect('ek_soluciones_pro_c.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa BD con tablas de usuarios y equipos"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Tabla de usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            nombre TEXT NOT NULL,
            empresa TEXT,
            plan TEXT DEFAULT 'basico',
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            activo INTEGER DEFAULT 1
        )
    ''')
    
    # Tabla de usuarios empresa (trabajadores)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios_empresa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_principal_id INTEGER NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            nombre TEXT NOT NULL,
            rol TEXT DEFAULT 'editor',
            permiso_lectura INTEGER DEFAULT 1,
            permiso_escritura INTEGER DEFAULT 1,
            permiso_admin INTEGER DEFAULT 0,
            permiso_publicar INTEGER DEFAULT 1,
            activo INTEGER DEFAULT 1,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_principal_id) REFERENCES usuarios (id)
        )
    ''')
    
    # Tabla de redes conectadas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS redes_conectadas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            red_social TEXT NOT NULL,
            token_encriptado TEXT NOT NULL,
            token_refresh TEXT,
            usuario_red TEXT,
            conectado INTEGER DEFAULT 1,
            fecha_conexion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    
    # Tabla de posts
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts_usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            usuario_empresa_id INTEGER,
            marca TEXT NOT NULL,
            titulo TEXT NOT NULL,
            contenido TEXT NOT NULL,
            imagen_url TEXT,
            hashtags TEXT,
            fecha_programada DATE,
            hora_programada TIME,
            estado TEXT DEFAULT 'borrador',
            publicado_en TEXT,
            redes_seleccionadas TEXT,
            facebook_id TEXT,
            instagram_id TEXT,
            tiktok_id TEXT,
            twitter_id TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
            FOREIGN KEY (usuario_empresa_id) REFERENCES usuarios_empresa (id)
        )
    ''')
    
    # Tabla de auditoría
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS auditoria (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER,
            usuario_empresa_id INTEGER,
            nombre_usuario TEXT NOT NULL,
            accion TEXT NOT NULL,
            descripcion TEXT,
            tabla_afectada TEXT,
            registro_id INTEGER,
            resultado TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id),
            FOREIGN KEY (usuario_empresa_id) REFERENCES usuarios_empresa (id)
        )
    ''')
    
    # Tabla de equipos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS equipos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            nombre TEXT NOT NULL,
            rol TEXT DEFAULT 'editor',
            email TEXT,
            permiso_lectura INTEGER DEFAULT 1,
            permiso_escritura INTEGER DEFAULT 1,
            permiso_admin INTEGER DEFAULT 0,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

def encriptar_token(token):
    return cipher_suite.encrypt(token.encode()).decode()

def desencriptar_token(token_encriptado):
    try:
        return cipher_suite.decrypt(token_encriptado.encode()).decode()
    except:
        return None

def registrar_auditoria(usuario_id, usuario_empresa_id, nombre_usuario, accion, descripcion, tabla=None, registro_id=None, resultado='éxito'):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO auditoria (usuario_id, usuario_empresa_id, nombre_usuario, accion, descripcion, tabla_afectada, registro_id, resultado)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (usuario_id, usuario_empresa_id, nombre_usuario, accion, descripcion, tabla, registro_id, resultado))
        conn.commit()
        conn.close()
    except:
        pass

def token_required(f):
    @functools.wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'exito': False, 'error': 'Token requerido'}), 401
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            usuario_id = data.get('usuario_id')
            usuario_empresa_id = data.get('usuario_empresa_id')
        except:
            return jsonify({'exito': False, 'error': 'Token inválido'}), 401
        return f(usuario_id, usuario_empresa_id, *args, **kwargs)
    return decorated

# ==================== RUTAS PÚBLICAS ====================

@app.route('/')
def index():
    return render_template('login_pro.html')

@app.route('/api/registro', methods=['POST'])
def registro():
    try:
        datos = request.get_json()
        email = datos.get('email')
        password = datos.get('password')
        nombre = datos.get('nombre')
        empresa = datos.get('empresa')
        
        if not email or not password or not nombre:
            return jsonify({'exito': False, 'error': 'Campos requeridos'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        password_hash = generate_password_hash(password)
        cursor.execute('''
            INSERT INTO usuarios (email, password_hash, nombre, empresa)
            VALUES (?, ?, ?, ?)
        ''', (email, password_hash, nombre, empresa))
        
        usuario_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        registrar_auditoria(usuario_id, None, nombre, 'REGISTRO', f'Nuevo usuario registrado: {email}', 'usuarios', usuario_id)
        
        token = jwt.encode({
            'usuario_id': usuario_id,
            'usuario_empresa_id': None,
            'exp': datetime.utcnow() + timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({
            'exito': True,
            'token': token,
            'usuario_id': usuario_id
        }), 201
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    try:
        datos = request.get_json()
        email = datos.get('email')
        password = datos.get('password')
        
        conn = get_db()
        
        # Intentar login como usuario principal
        usuario = conn.execute('SELECT * FROM usuarios WHERE email = ?', (email,)).fetchone()
        
        if usuario and check_password_hash(usuario['password_hash'], password):
            token = jwt.encode({
                'usuario_id': usuario['id'],
                'usuario_empresa_id': None,
                'exp': datetime.utcnow() + timedelta(days=30)
            }, app.config['SECRET_KEY'], algorithm='HS256')
            
            conn.close()
            registrar_auditoria(usuario['id'], None, usuario['nombre'], 'LOGIN', 'Login exitoso', resultado='éxito')
            
            return jsonify({
                'exito': True,
                'token': token,
                'usuario_id': usuario['id'],
                'nombre': usuario['nombre'],
                'tipo': 'admin'
            }), 200
        
        # Intentar login como usuario empresa
        usuario_emp = conn.execute('SELECT * FROM usuarios_empresa WHERE email = ?', (email,)).fetchone()
        
        if usuario_emp and check_password_hash(usuario_emp['password_hash'], password) and usuario_emp['activo']:
            token = jwt.encode({
                'usuario_id': usuario_emp['usuario_principal_id'],
                'usuario_empresa_id': usuario_emp['id'],
                'exp': datetime.utcnow() + timedelta(days=30)
            }, app.config['SECRET_KEY'], algorithm='HS256')
            
            conn.close()
            registrar_auditoria(None, usuario_emp['id'], usuario_emp['nombre'], 'LOGIN', 'Login exitoso trabajador', resultado='éxito')
            
            return jsonify({
                'exito': True,
                'token': token,
                'usuario_id': usuario_emp['usuario_principal_id'],
                'usuario_empresa_id': usuario_emp['id'],
                'nombre': usuario_emp['nombre'],
                'rol': usuario_emp['rol'],
                'tipo': 'empleado'
            }), 200
        
        conn.close()
        return jsonify({'exito': False, 'error': 'Credenciales inválidas'}), 401
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)}), 500

# ==================== RUTAS PROTEGIDAS ====================

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard_pro_c.html')

@app.route('/conexiones')
def conexiones():
    return render_template('conexiones.html')

@app.route('/auditoria')
def auditoria():
    return render_template('admin_auditoria.html')

@app.route('/api/usuario', methods=['GET'])
@token_required
def obtener_usuario(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        if usuario_empresa_id:
            usuario = conn.execute('SELECT id, nombre, email, rol FROM usuarios_empresa WHERE id = ?', (usuario_empresa_id,)).fetchone()
        else:
            usuario = conn.execute('SELECT id, nombre, email, empresa FROM usuarios WHERE id = ?', (usuario_id,)).fetchone()
        conn.close()
        return jsonify({'exito': True, 'usuario': dict(usuario)}), 200
    except:
        return jsonify({'exito': False}), 500

@app.route('/api/equipos', methods=['GET'])
@token_required
def equipos_get(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        equipos = conn.execute('SELECT * FROM equipos WHERE usuario_id = ?', (usuario_id,)).fetchall()
        conn.close()
        return jsonify({'exito': True, 'equipos': [dict(e) for e in equipos]}), 200
    except:
        return jsonify({'exito': True, 'equipos': []}), 200

@app.route('/api/equipos', methods=['POST'])
@token_required
def equipos_post(usuario_id, usuario_empresa_id):
    try:
        datos = request.get_json()
        conn = get_db()
        cursor = conn.cursor()
        
        import secrets
        password_temp = secrets.token_urlsafe(8)
        password_hash = generate_password_hash(password_temp)
        
        cursor.execute('''
            INSERT INTO usuarios_empresa (usuario_principal_id, email, password_hash, nombre, rol, permiso_lectura, permiso_escritura, permiso_admin, permiso_publicar)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (usuario_id, datos.get('email'), password_hash, datos.get('nombre'), datos.get('rol', 'editor'), 1, 1, 0 if datos.get('rol') != 'admin' else 1, 1))
        
        equipo_id = cursor.lastrowid
        
        cursor.execute('''
            INSERT INTO equipos (usuario_id, nombre, email, rol, permiso_lectura, permiso_escritura, permiso_admin)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (usuario_id, datos.get('nombre'), datos.get('email'), datos.get('rol', 'editor'), 1, 1, 0 if datos.get('rol') != 'admin' else 1))
        
        conn.commit()
        conn.close()
        
        registrar_auditoria(usuario_id, None, 'Admin', 'AGREGAR_MIEMBRO', f'Agregado: {datos.get("nombre")} ({datos.get("email")})', 'usuarios_empresa', equipo_id)
        
        return jsonify({
            'exito': True,
            'mensaje': 'Miembro agregado',
            'usuario': datos.get('nombre'),
            'email': datos.get('email'),
            'password_temp': password_temp
        }), 201
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)}), 500

@app.route('/api/equipos/<int:equipo_id>', methods=['DELETE'])
@token_required
def equipos_delete(usuario_id, usuario_empresa_id, equipo_id):
    try:
        conn = get_db()
        miembro = conn.execute('SELECT nombre FROM usuarios_empresa WHERE id = ? AND usuario_principal_id = ?', (equipo_id, usuario_id)).fetchone()
        
        cursor = conn.cursor()
        cursor.execute('DELETE FROM usuarios_empresa WHERE id = ? AND usuario_principal_id = ?', (equipo_id, usuario_id))
        cursor.execute('DELETE FROM equipos WHERE id = ? AND usuario_id = ?', (equipo_id, usuario_id))
        conn.commit()
        conn.close()
        
        if miembro:
            registrar_auditoria(usuario_id, None, 'Admin', 'ELIMINAR_MIEMBRO', f'Eliminado: {miembro["nombre"]}', 'usuarios_empresa', equipo_id)
        
        return jsonify({'exito': True}), 200
    except:
        return jsonify({'exito': False}), 500

@app.route('/api/redes-conectadas', methods=['GET'])
@token_required
def redes_conectadas_get(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        redes = conn.execute('SELECT id, red_social, usuario_red, conectado FROM redes_conectadas WHERE usuario_id = ? AND conectado = 1', (usuario_id,)).fetchall()
        conn.close()
        return jsonify({'exito': True, 'redes': [dict(r) for r in redes]}), 200
    except:
        return jsonify({'exito': True, 'redes': []}), 200

@app.route('/api/conectar-red/<red>', methods=['POST'])
@token_required
def conectar_red(usuario_id, usuario_empresa_id, red):
    try:
        datos = request.get_json()
        token = datos.get('token')
        
        if not token:
            return jsonify({'exito': False, 'error': 'Token requerido'}), 400
        
        token_encriptado = encriptar_token(token)
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO redes_conectadas (usuario_id, red_social, token_encriptado, usuario_red, conectado)
            VALUES (?, ?, ?, ?, ?)
        ''', (usuario_id, red, token_encriptado, datos.get('usuario_red', 'N/A'), 1))
        
        conn.commit()
        conn.close()
        
        registrar_auditoria(usuario_id, None, 'Admin', f'CONECTAR_{red.upper()}', f'Red {red} conectada', 'redes_conectadas')
        
        return jsonify({'exito': True, 'mensaje': f'{red} conectado exitosamente'}), 201
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)}), 500

@app.route('/api/posts', methods=['POST'])
@token_required
def crear_post(usuario_id, usuario_empresa_id):
    try:
        datos = request.get_json()
        redes = datos.get('redes_seleccionadas', [])
        
        if not redes:
            return jsonify({'exito': False, 'error': 'Selecciona al menos una red'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO posts_usuario 
            (usuario_id, usuario_empresa_id, marca, titulo, contenido, fecha_programada, hora_programada, estado, redes_seleccionadas)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (usuario_id, usuario_empresa_id, datos.get('marca', 'General'), datos.get('titulo'), datos.get('contenido'),
              datos.get('fecha_programada'), datos.get('hora_programada'), datos.get('estado', 'borrador'), ','.join(redes)))
        
        post_id = cursor.lastrowid
        
        if datos.get('estado') == 'publicado':
            registrar_auditoria(usuario_id, usuario_empresa_id, 'Sistema', 'PUBLICAR_POST', f'Post {post_id} publicado en {",".join(redes)}', 'posts_usuario', post_id)
        else:
            registrar_auditoria(usuario_id, usuario_empresa_id, 'Sistema', 'CREAR_POST', f'Post {post_id} creado', 'posts_usuario', post_id)
        
        conn.commit()
        conn.close()
        
        return jsonify({'exito': True, 'id': post_id}), 201
    except Exception as e:
        return jsonify({'exito': False, 'error': str(e)}), 500

@app.route('/api/posts', methods=['GET'])
@token_required
def posts_get(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        posts = conn.execute('SELECT * FROM posts_usuario WHERE usuario_id = ? ORDER BY fecha_programada DESC', (usuario_id,)).fetchall()
        conn.close()
        return jsonify({'exito': True, 'posts': [dict(p) for p in posts]}), 200
    except:
        return jsonify({'exito': True, 'posts': []}), 200

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
@token_required
def posts_delete(usuario_id, usuario_empresa_id, post_id):
    try:
        conn = get_db()
        conn.execute('DELETE FROM posts_usuario WHERE id = ? AND usuario_id = ?', (post_id, usuario_id))
        conn.commit()
        conn.close()
        registrar_auditoria(usuario_id, usuario_empresa_id, 'Sistema', 'ELIMINAR_POST', f'Post {post_id} eliminado', 'posts_usuario', post_id)
        return jsonify({'exito': True}), 200
    except:
        return jsonify({'exito': False}), 500

@app.route('/api/auditoria', methods=['GET'])
@token_required
def obtener_auditoria(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        auditoria = conn.execute('''
            SELECT * FROM auditoria WHERE usuario_id = ? 
            ORDER BY fecha DESC LIMIT 100
        ''', (usuario_id,)).fetchall()
        conn.close()
        return jsonify({'exito': True, 'auditoria': [dict(a) for a in auditoria]}), 200
    except:
        return jsonify({'exito': True, 'auditoria': []}), 200

@app.route('/api/estadisticas', methods=['GET'])
@token_required
def estadisticas(usuario_id, usuario_empresa_id):
    try:
        conn = get_db()
        
        total_posts = conn.execute('SELECT COUNT(*) as c FROM posts_usuario WHERE usuario_id = ?', (usuario_id,)).fetchone()['c']
        posts_publicados = conn.execute('SELECT COUNT(*) as c FROM posts_usuario WHERE usuario_id = ? AND estado = ?', (usuario_id, 'publicado')).fetchone()['c']
        posts_programados = conn.execute('SELECT COUNT(*) as c FROM posts_usuario WHERE usuario_id = ? AND estado = ?', (usuario_id, 'programado')).fetchone()['c']
        
        conn.close()
        
        return jsonify({
            'exito': True,
            'estadisticas': {
                'total_posts': total_posts,
                'posts_publicados': posts_publicados,
                'posts_programados': posts_programados
            }
        }), 200
    except:
        return jsonify({'exito': False}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print("""
    
    ╔═══════════════════════════════════════╗
    ║  🎨 GESTOR DE REDES PRO C            ║
    ║  ├─ 💰 Finanzas                      ║
    ║  └─ 📱 Redes Sociales                ║
    ╚═══════════════════════════════════════╝
    
    📍 http://localhost:5000
    
    """)
    app.run(debug=False, port=port, host='0.0.0.0')
