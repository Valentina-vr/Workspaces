from abc import ABC, abstractmethod
from src.models.workspace import Workspace
from src.utils.config import ensure_base_directory, get_workspace_path, create_workspace_structure


class WorkspaceBuilder(ABC):
    """
    Clase abstracta que define los pasos para construir un Workspace.
    Todos los builders concretos deben implementar estos métodos.
    """
    
    def __init__(self):
        self.workspace = Workspace()
    
    def set_user_info(self, user_name, user_id):
        """
        Establece la información del usuario y crea la estructura base
        
        Args:
            user_name: Nombre del usuario
            user_id: Identificación del usuario
        """
        self.workspace.user_name = user_name
        self.workspace.user_id = user_id
        
        # Asegurar que existe el directorio base
        ensure_base_directory()
        
        # Obtener la ruta del workspace
        workspace_path = get_workspace_path(
            self.workspace.role if self.workspace.role else "unknown",
            user_name,
            user_id
        )
        self.workspace.workspace_path = workspace_path
        
        return self
    
    def create_physical_structure(self):
        """Crea la estructura física de carpetas del workspace"""
        if self.workspace.workspace_path and self.workspace.role:
            create_workspace_structure(self.workspace.workspace_path, self.workspace.role)
        return self
    
    @abstractmethod
    def set_role(self):
        """Establece el rol del workspace"""
        pass
    
    @abstractmethod
    def set_operating_system(self):
        """Establece el sistema operativo"""
        pass
    
    @abstractmethod
    def set_resources(self):
        """Establece los recursos de hardware (RAM, CPU, Almacenamiento)"""
        pass
    
    @abstractmethod
    def install_tools(self):
        """Instala las herramientas necesarias según el rol"""
        pass
    
    @abstractmethod
    def configure_permissions(self):
        """Configura los permisos de acceso"""
        pass
    
    @abstractmethod
    def set_environment_variables(self):
        """Establece las variables de entorno"""
        pass
    
    @abstractmethod
    def apply_configurations(self):
        """Aplica configuraciones específicas"""
        pass
    
    @abstractmethod
    def generate_files(self):
        """Genera los archivos de configuración físicos"""
        pass
    
    def reset(self):
        """Reinicia el workspace para comenzar una nueva construcción"""
        self.workspace = Workspace()
    
    def get_workspace(self):
        """Retorna el workspace construido"""
        workspace = self.workspace
        self.reset()
        return workspace