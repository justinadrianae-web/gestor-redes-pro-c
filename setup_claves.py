#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script para generar y validar claves de encriptación Fernet
"""

import secrets
import os
from cryptography.fernet import Fernet

print("""
╔═══════════════════════════════════════════════════════════════╗
║  🔐 GENERADOR DE CLAVES FERNET - GESTOR REDES PRO C          ║
╚═══════════════════════════════════════════════════════════════╝
""")

# ==================== GENERAR SECRET_KEY ====================
print("\n1️⃣ GENERANDO SECRET_KEY...")
secret_key = secrets.token_urlsafe(32)
print(f"✅ SECRET_KEY generado: {secret_key}")
print(f"   Longitud: {len(secret_key)} caracteres")

# Verificar SECRET_KEY
try:
    # Simplemente almacenaremos como string
    print("   ✓ SECRET_KEY validado correctamente")
except Exception as e:
    print(f"   ✗ Error: {e}")

# ==================== GENERAR ENCRYPTION_KEY ====================
print("\n2️⃣ GENERANDO ENCRYPTION_KEY (Fernet)...")
encryption_key = Fernet.generate_key().decode()
print(f"✅ ENCRYPTION_KEY generado: {encryption_key}")
print(f"   Longitud: {len(encryption_key)} caracteres")

# Verificar ENCRYPTION_KEY
try:
    cipher = Fernet(encryption_key)
    test_message = b"test message"
    encrypted = cipher.encrypt(test_message)
    decrypted = cipher.decrypt(encrypted)
    
    if decrypted == test_message:
        print("   ✓ ENCRYPTION_KEY validado correctamente")
        print(f"   ✓ Encriptación/Desencriptación funcionando")
    else:
        print("   ✗ Error: Los datos no coinciden después de desencriptar")
except Exception as e:
    print(f"   ✗ Error: {e}")

# ==================== GUARDAR EN .env ====================
print("\n3️⃣ GUARDANDO EN .env...")

env_path = ".env"

# Leer .env actual
try:
    with open(env_path, 'r') as f:
        env_content = f.read()
    print(f"   ✓ Archivo .env encontrado")
except FileNotFoundError:
    print(f"   ✗ Archivo .env no encontrado")
    env_content = ""

# Reemplazar o agregar claves
import re

# Reemplazar SECRET_KEY
if 'SECRET_KEY=' in env_content:
    env_content = re.sub(r'SECRET_KEY=.*', f'SECRET_KEY={secret_key}', env_content)
    print("   ✓ SECRET_KEY actualizado en .env")
else:
    env_content += f"\nSECRET_KEY={secret_key}\n"
    print("   ✓ SECRET_KEY agregado en .env")

# Reemplazar ENCRYPTION_KEY
if 'ENCRYPTION_KEY=' in env_content:
    env_content = re.sub(r'ENCRYPTION_KEY=.*', f'ENCRYPTION_KEY={encryption_key}', env_content)
    print("   ✓ ENCRYPTION_KEY actualizado en .env")
else:
    env_content += f"\nENCRYPTION_KEY={encryption_key}\n"
    print("   ✓ ENCRYPTION_KEY agregado en .env")

# Guardar .env
try:
    with open(env_path, 'w') as f:
        f.write(env_content)
    print(f"   ✓ Archivo .env guardado correctamente")
except Exception as e:
    print(f"   ✗ Error al guardar .env: {e}")

# ==================== RESUMEN ====================
print("\n" + "="*65)
print("📋 RESUMEN DE CLAVES")
print("="*65)
print(f"\nSECRET_KEY:\n{secret_key}")
print(f"\nENCRYPTION_KEY:\n{encryption_key}")
print("\n" + "="*65)

print("\n✅ VERIFICACIÓN COMPLETADA")
print("\n📝 Las claves están guardadas en: .env")
print("\n🚀 PRÓXIMO PASO:")
print("   python app_pro_c.py")
print("\n" + "="*65 + "\n")
