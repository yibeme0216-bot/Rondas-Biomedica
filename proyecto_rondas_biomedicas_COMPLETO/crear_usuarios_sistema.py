#!/usr/bin/env python
"""
Script para crear usuarios del sistema de gestión biomédica.
- 2 Administradores: pueden eliminar, reorganizar y exportar
- 4 Tecnólogos: solo pueden registrar rondas
"""
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_biomedica.settings')
django.setup()

from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from rondas.models import RoundEntry, DailySurgeryRecord

def crear_grupos_y_permisos():
    """Crea los grupos de permisos para el sistema."""
    
    # Obtener content types para los modelos
    ct_round = ContentType.objects.get_for_model(RoundEntry)
    ct_daily_surgery = ContentType.objects.get_for_model(DailySurgeryRecord)
    
    # Crear grupo de ADMINISTRADORES
    grupo_admin, created = Group.objects.get_or_create(name='Administradores')
    if created:
        print("[OK] Grupo 'Administradores' creado")
        
        # Permisos completos para RoundEntry
        permisos_admin = [
            Permission.objects.get(content_type=ct_round, codename='add_roundentry'),
            Permission.objects.get(content_type=ct_round, codename='change_roundentry'),
            Permission.objects.get(content_type=ct_round, codename='delete_roundentry'),
            Permission.objects.get(content_type=ct_round, codename='view_roundentry'),
            # Permisos para DailySurgeryRecord
            Permission.objects.get(content_type=ct_daily_surgery, codename='add_dailysurgeryrecord'),
            Permission.objects.get(content_type=ct_daily_surgery, codename='change_dailysurgeryrecord'),
            Permission.objects.get(content_type=ct_daily_surgery, codename='delete_dailysurgeryrecord'),
            Permission.objects.get(content_type=ct_daily_surgery, codename='view_dailysurgeryrecord'),
        ]
        grupo_admin.permissions.set(permisos_admin)
        print("   Permisos completos asignados (agregar, editar, eliminar, ver, exportar)")
    else:
        print("[INFO] Grupo 'Administradores' ya existe")
    
    # Crear grupo de TECNOLOGOS
    grupo_tecnologo, created = Group.objects.get_or_create(name='Tecnólogos')
    if created:
        print("[OK] Grupo 'Tecnólogos' creado")
    
    # Permisos: agregar, ver y EDITAR (pero NO eliminar ni exportar)
    permisos_tecnologo = [
        Permission.objects.get(content_type=ct_round, codename='add_roundentry'),
        Permission.objects.get(content_type=ct_round, codename='change_roundentry'),
        Permission.objects.get(content_type=ct_round, codename='view_roundentry'),
        Permission.objects.get(content_type=ct_daily_surgery, codename='add_dailysurgeryrecord'),
        Permission.objects.get(content_type=ct_daily_surgery, codename='change_dailysurgeryrecord'),
        Permission.objects.get(content_type=ct_daily_surgery, codename='view_dailysurgeryrecord'),
    ]
    grupo_tecnologo.permissions.set(permisos_tecnologo)
    print("   Permisos asignados: agregar, editar y ver (NO eliminar ni exportar)")
    
    if not created:
        print("[INFO] Grupo 'Tecnólogos' actualizado con nuevos permisos")
    
    return grupo_admin, grupo_tecnologo


def crear_usuarios():
    """Crea los usuarios del sistema."""
    
    print("\n" + "="*60)
    print("CREANDO GRUPOS Y PERMISOS")
    print("="*60)
    
    grupo_admin, grupo_tecnologo = crear_grupos_y_permisos()
    
    print("\n" + "="*60)
    print("CREANDO USUARIOS ADMINISTRADORES")
    print("="*60)
    
    # Crear 2 administradores
    admins = [
        {
            'username': 'admin.biomedica',
            'password': 'Admin2024!',
            'first_name': 'Administrador',
            'last_name': 'Biomédica',
            'email': 'admin.biomedica@hospital.com',
        },
        {
            'username': 'supervisor.husi',
            'password': 'Supervisor2024!',
            'first_name': 'Supervisor',
            'last_name': 'Hospital San Ignacio',
            'email': 'supervisor.husi@hospital.com',
        },
    ]
    
    for admin_data in admins:
        usuario, created = User.objects.get_or_create(
            username=admin_data['username'],
            defaults={
                'first_name': admin_data['first_name'],
                'last_name': admin_data['last_name'],
                'email': admin_data['email'],
                'is_staff': True,  # Puede acceder al admin de Django
            }
        )
        
        if created:
            usuario.set_password(admin_data['password'])
            usuario.save()
            usuario.groups.add(grupo_admin)
            print(f"[OK] Usuario '{usuario.username}' creado")
            print(f"   Nombre: {usuario.get_full_name()}")
            print(f"   Contraseña: {admin_data['password']}")
            print(f"   Grupo: Administradores")
            print(f"   Permisos: Eliminar, Reorganizar, Exportar")
        else:
            # Actualizar grupo y contraseña si ya existe
            usuario.set_password(admin_data['password'])
            usuario.save()
            usuario.groups.add(grupo_admin)
            print(f"[INFO] Usuario '{usuario.username}' ya existe (actualizado)")
    
    print("\n" + "="*60)
    print("CREANDO USUARIOS TECNÓLOGOS")
    print("="*60)
    
    # Crear 4 tecnólogos
    tecnologos = [
        {
            'username': 'tecnologo1',
            'password': 'tecno2024',
            'first_name': '',
            'last_name': '',
            'email': 'tecnologo1@hospital.com',
        },
        {
            'username': 'tecnologo2',
            'password': 'tecno2024',
            'first_name': '',
            'last_name': '',
            'email': 'tecnologo2@hospital.com',
        },
        {
            'username': 'tecnologo3',
            'password': 'tecno2024',
            'first_name': '',
            'last_name': '',
            'email': 'tecnologo3@hospital.com',
        },
        {
            'username': 'tecnologo4',
            'password': 'tecno2024',
            'first_name': '',
            'last_name': '',
            'email': 'tecnologo4@hospital.com',
        },
    ]
    
    for tec_data in tecnologos:
        usuario, created = User.objects.get_or_create(
            username=tec_data['username'],
            defaults={
                'first_name': tec_data['first_name'],
                'last_name': tec_data['last_name'],
                'email': tec_data['email'],
                'is_staff': False,  # NO puede acceder al admin de Django
            }
        )
        
        if created:
            usuario.set_password(tec_data['password'])
            usuario.save()
            usuario.groups.add(grupo_tecnologo)
            print(f"[OK] Usuario '{usuario.username}' creado")
            print(f"   Contraseña: {tec_data['password']}")
            print(f"   Grupo: Tecnólogos")
            print(f"   Permisos: Solo registrar rondas (NO eliminar ni exportar)")
        else:
            # Actualizar grupo y contraseña si ya existe
            usuario.set_password(tec_data['password'])
            usuario.save()
            usuario.groups.add(grupo_tecnologo)
            print(f"[INFO] Usuario '{usuario.username}' ya existe (actualizado)")
    
    print("\n" + "="*60)
    print("RESUMEN DE USUARIOS CREADOS")
    print("="*60)
    print("\nADMINISTRADORES (pueden eliminar, reorganizar y exportar):")
    print("   1. Usuario: admin.biomedica | Contraseña: Admin2024!")
    print("   2. Usuario: supervisor.husi | Contraseña: Supervisor2024!")
    
    print("\nTECNOLOGOS (solo pueden registrar rondas):")
    print("   1. Usuario: tecnologo1 | Contraseña: tecno2024")
    print("   2. Usuario: tecnologo2 | Contraseña: tecno2024")
    print("   3. Usuario: tecnologo3 | Contraseña: tecno2024")
    print("   4. Usuario: tecnologo4 | Contraseña: tecno2024")
    
    print("\n[OK] Sistema de usuarios configurado correctamente")
    print("="*60)


if __name__ == '__main__':
    crear_usuarios()
