
import os
from pathlib import Path

BASE_PATH = Path(r"C:\Users\vvillada\Desktop\DisenioSoftware\workspaces")

def ensure_base_directory():
    """Crea el directorio base si no existe"""
    BASE_PATH.mkdir(parents=True, exist_ok=True)
    print(f"Directorio base: {BASE_PATH}")
    return BASE_PATH

def get_workspace_path(role, user_name, user_id):
    """
    Genera la ruta única para un workspace
    
    Args:
        role: Rol del workspace (developer, marketing, finance)
        user_name: Nombre del usuario
        user_id: Identificación del usuario
    
    Returns:
        Path: Ruta completa del workspace
    """
    # Normalizar nombre (quitar espacios, convertir a minúsculas)
    normalized_name = user_name.lower().replace(" ", "_")
    workspace_name = f"{role}_{normalized_name}_{user_id}"
    
    return BASE_PATH / workspace_name

def create_workspace_structure(workspace_path, role):
    """
    Crea la estructura de carpetas base para un workspace
    
    Args:
        workspace_path: Ruta del workspace
        role: Rol del workspace
    """
    workspace_path.mkdir(parents=True, exist_ok=True)
    
    # Carpetas comunes a todos los roles
    common_folders = ["config", "docs"]
    
    # Carpetas específicas por rol
    role_folders = {
        "developer": ["projects", "docker", "scripts"],
        "marketing": ["campaigns", "assets", "reports"],
        "finance": ["reports", "databases", "templates"]
    }
    
    # Crear carpetas comunes
    for folder in common_folders:
        (workspace_path / folder).mkdir(exist_ok=True)
    
    # Crear carpetas específicas del rol
    if role in role_folders:
        for folder in role_folders[role]:
            (workspace_path / folder).mkdir(exist_ok=True)
    
    print(f"Estructura de carpetas creada en: {workspace_path}")