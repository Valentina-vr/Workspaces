
class WorkspaceDirector:
    """
    Director que orquesta el proceso de construcción de un Workspace.
    Define el orden en que se ejecutan los pasos de construcción.
    """
    
    def __init__(self, builder):
        """
        Inicializa el director con un builder específico.
        
        Args:
            builder: Instancia de un WorkspaceBuilder concreto
        """
        self._builder = builder
    
    @property
    def builder(self):
        """Obtiene el builder actual"""
        return self._builder
    
    @builder.setter
    def builder(self, builder):
        """Establece un nuevo builder"""
        self._builder = builder
    
    def build_full_workspace(self, user_name, user_id):
        """
        Construye un workspace completo ejecutando todos los pasos
        en el orden correcto.
        
        Args:
            user_name: Nombre del usuario
            user_id: Identificación del usuario
        
        Returns:
            Workspace: El workspace completamente configurado
        """
        print("Iniciando construcción del workspace...")
        print("=" * 60)
        
        # Paso 1: Establecer rol
        print("Paso 1/9: Estableciendo rol...")
        self._builder.set_role()
        
        # Paso 2: Establecer información del usuario
        print("Paso 2/9: Configurando información del usuario...")
        self._builder.set_user_info(user_name, user_id)
        
        # Paso 3: Crear estructura física
        print("Paso 3/9: Creando estructura de carpetas...")
        self._builder.create_physical_structure()
        
        # Paso 4: Configurar sistema operativo
        print("Paso 4/9: Configurando sistema operativo...")
        self._builder.set_operating_system()
        
        # Paso 5: Asignar recursos
        print("Paso 5/9: Asignando recursos de hardware...")
        self._builder.set_resources()
        
        # Paso 6: Instalar herramientas
        print("Paso 6/9: Instalando herramientas...")
        self._builder.install_tools()
        
        # Paso 7: Configurar permisos
        print("Paso 7/9: Configurando permisos de acceso...")
        self._builder.configure_permissions()
        
        # Paso 8: Establecer variables de entorno
        print("Paso 8/9: Estableciendo variables de entorno...")
        self._builder.set_environment_variables()
        
        # Paso 9: Aplicar configuraciones
        print("Paso 9/9: Aplicando configuraciones finales...")
        self._builder.apply_configurations()
        
        # Generar archivos
        print("Generando archivos de configuración...")
        self._builder.generate_files()
        
        print("=" * 60)
        print("✅ Workspace construido exitosamente!\n")
        
        # Retornar el workspace completo
        return self._builder.get_workspace()
    
    def build_minimal_workspace(self, user_name, user_id):
        """
        Construye un workspace con configuración mínima (solo lo esencial).
        
        Args:
            user_name: Nombre del usuario
            user_id: Identificación del usuario
        
        Returns:
            Workspace: El workspace con configuración básica
        """
        print("Iniciando construcción del workspace (modo mínimo)...")
        print("=" * 60)
        
        print("Estableciendo rol...")
        self._builder.set_role()
        
        print("Configurando información del usuario...")
        self._builder.set_user_info(user_name, user_id)
        
        print("Creando estructura de carpetas...")
        self._builder.create_physical_structure()
        
        print("Configurando sistema operativo...")
        self._builder.set_operating_system()
        
        print("Asignando recursos de hardware...")
        self._builder.set_resources()
        
        print("=" * 60)
        print("Workspace mínimo construido!\n")
        
        return self._builder.get_workspace()