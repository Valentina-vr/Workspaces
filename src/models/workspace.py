from pathlib import Path

class Workspace:
    """
    Clase que representa un espacio de trabajo virtual.
    Este es el producto complejo que será construido paso a paso.
    """
    
    def __init__(self):
        self.role = None
        self.operating_system = None
        self.tools = []
        self.ram = None
        self.cpu = None
        self.storage = None
        self.access_permissions = []
        self.environment_variables = {}
        self.configurations = {}
        
        # Nuevos atributos para el usuario
        self.user_name = None
        self.user_id = None
        self.workspace_path = None
        self.created_files = []
    
    def __str__(self):
        return f"""
        ╔══════════════════════════════════════════════════════════╗
        ║              WORKSPACE CONFIGURATION                     ║
        ╠══════════════════════════════════════════════════════════╣
        ║ Usuario:             {self.user_name} (ID: {self.user_id})
        ║ Role:                {self.role}
        ║ Operating System:    {self.operating_system}
        ║ RAM:                 {self.ram}
        ║ CPU:                 {self.cpu}
        ║ Storage:             {self.storage}
        ╠══════════════════════════════════════════════════════════╣
        ║ Workspace Path:      
        ║ {self.workspace_path}
        ╠══════════════════════════════════════════════════════════╣
        ║ Installed Tools:
        ║ {self._format_list(self.tools)}
        ╠══════════════════════════════════════════════════════════╣
        ║ Access Permissions:
        ║ {self._format_list(self.access_permissions)}
        ╠══════════════════════════════════════════════════════════╣
        ║ Environment Variables:
        ║ {self._format_dict(self.environment_variables)}
        ╠══════════════════════════════════════════════════════════╣
        ║ Configurations:
        ║ {self._format_dict(self.configurations)}
        ╠══════════════════════════════════════════════════════════╣
        ║ Created Files:
        ║ {self._format_list(self.created_files)}
        ╚══════════════════════════════════════════════════════════╝
        """
    
    def _format_list(self, items):
        """Formatea una lista para mostrarla"""
        if not items:
            return "  - None"
        return "\n║ ".join([f"  - {item}" for item in items])
    
    def _format_dict(self, items):
        """Formatea un diccionario para mostrarlo"""
        if not items:
            return "  - None"
        return "\n║ ".join([f"  - {key}: {value}" for key, value in items.items()])
    
    def display_summary(self):
        """Muestra un resumen del workspace"""
        print(self)