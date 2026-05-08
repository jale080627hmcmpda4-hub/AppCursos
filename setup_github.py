#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

# Configuración
project_dir = Path(__file__).parent
repo_name = "AppCursos"
github_user = "jale080627hmcmpda4-hub"
github_token = os.getenv("GITHUB_TOKEN", "")
if not github_token:
    print("ERROR: Se requiere la variable de entorno GITHUB_TOKEN")
    sys.exit(1)
github_url = f"https://{github_user}:{github_token}@github.com/{github_user}/{repo_name}.git"

def run_command(cmd, cwd=None):
    """Ejecutar comando en terminal"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error: {result.stderr}")
            return False
        print(result.stdout)
        return True
    except Exception as e:
        print(f"Excepción: {e}")
        return False

def main():
    os.chdir(project_dir)
    print(f"Trabajando en: {project_dir}")
    
    # Intentar encontrar Git
    git_paths = [
        r"C:\Users\ALUMNO-MATUTINO\AppData\Local\Temp\GitPortable\bin\git.exe",
        r"C:\Program Files\Git\bin\git.exe",
        r"C:\Program Files (x86)\Git\bin\git.exe",
        "git"
    ]
    
    git_cmd = None
    for path in git_paths:
        try:
            result = subprocess.run([path, "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                git_cmd = path
                print(f"Git encontrado en: {path}")
                break
        except:
            continue
    
    if not git_cmd:
        print("❌ Git no se encontró en el sistema")
        print("Por favor instala Git desde: https://git-scm.com/download/win")
        sys.exit(1)
    
    # Comandos a ejecutar
    commands = [
        f'"{git_cmd}" init',
        f'"{git_cmd}" config user.name "{github_user}"',
        f'"{git_cmd}" config user.email "user@example.com"',
        f'"{git_cmd}" add .',
        f'"{git_cmd}" commit -m "Initial commit"',
        f'"{git_cmd}" branch -M main',
        f'"{git_cmd}" remote add origin {github_url}',
        f'"{git_cmd}" push -u origin main'
    ]
    
    for i, cmd in enumerate(commands, 1):
        print(f"\n[{i}/{len(commands)}] Ejecutando: {cmd.replace(github_token, '***')}")
        if not run_command(cmd, cwd=project_dir):
            print(f"⚠️  Comando falló, continuando...")
    
    print("\n✅ Proceso completado!")

if __name__ == "__main__":
    main()
