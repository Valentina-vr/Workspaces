from src.builders.workspace_builder import WorkspaceBuilder
import json


class DeveloperBuilder(WorkspaceBuilder):
    """
    Builder concreto para crear un workspace de Developer.
    Implementa todos los métodos abstractos del WorkspaceBuilder.
    """
    
    def set_role(self):
        """Establece el rol como Developer"""
        self.workspace.role = "developer"
        return self
    
    def set_operating_system(self):
        """Establece Linux como sistema operativo"""
        self.workspace.operating_system = "Linux Ubuntu 22.04 LTS"
        return self
    
    def set_resources(self):
        """Establece recursos de hardware para desarrollo"""
        self.workspace.ram = "16GB"
        self.workspace.cpu = "8 cores"
        self.workspace.storage = "512GB SSD"
        return self
    
    def install_tools(self):
        """Instala herramientas de desarrollo"""
        self.workspace.tools = [
            "Visual Studio Code",
            "Git",
            "Docker",
            "Python 3.11",
            "Node.js v20",
            "PostgreSQL",
            "Postman",
            "Terminal (Zsh)",
            "Vim",
            "GitHub CLI"
        ]
        return self
    
    def configure_permissions(self):
        """Configura permisos de acceso para developers"""
        self.workspace.access_permissions = [
            "GitHub repositories (read/write)",
            "Development servers",
            "Staging environment",
            "Docker registry",
            "CI/CD pipelines",
            "Database development",
            "API documentation"
        ]
        return self
    
    def set_environment_variables(self):
        """Establece variables de entorno para desarrollo"""
        self.workspace.environment_variables = {
            "NODE_ENV": "development",
            "PYTHON_ENV": "development",
            "DEBUG": "True",
            "PORT": "3000",
            "DATABASE_URL": "postgresql://localhost:5432/dev_db",
            "API_BASE_URL": "http://localhost:8000"
        }
        return self
    
    def apply_configurations(self):
        """Aplica configuraciones específicas para developers"""
        self.workspace.configurations = {
            "Shell": "Zsh with Oh My Zsh",
            "Git config": "User configured with SSH keys",
            "Docker": "Docker Compose enabled",
            "Code editor theme": "Dark+ (default dark)",
            "Terminal theme": "Dracula",
            "Auto-save": "Enabled",
            "Linting": "ESLint, Pylint enabled",
            "Extensions": "Python, Docker, GitLens, Prettier"
        }
        return self
    
    def generate_files(self):
        """Genera los archivos de configuración físicos"""
        if not self.workspace.workspace_path:
            return self
        
        base_path = self.workspace.workspace_path
        
        # 1. Generar README.md
        readme_path = base_path / "README.md"
        readme_content = f"""# Developer Workspace

            **Usuario:** {self.workspace.user_name}  
            **ID:** {self.workspace.user_id}  
            **Fecha de creación:** {self._get_current_date()}

            ## Especificaciones

            - **Sistema Operativo:** {self.workspace.operating_system}
            - **RAM:** {self.workspace.ram}
            - **CPU:** {self.workspace.cpu}
            - **Almacenamiento:** {self.workspace.storage}

            ## Herramientas Instaladas

            {self._format_tools_list()}

            ## Estructura del Workspace
            ```
            developer_{self.workspace.user_name}_{self.workspace.user_id}/
            ├── projects/          # Tus proyectos de desarrollo
            ├── docker/            # Configuraciones de Docker
            ├── scripts/           # Scripts de automatización
            ├── config/            # Archivos de configuración
            └── docs/              # Documentación
            ```

            ## Variables de Entorno

            Ver archivo `config/.env` para las variables de entorno configuradas.

            ## Permisos de Acceso

{self._format_permissions_list()}
"""
        self._write_file(readme_path, readme_content)
        
        # 2. Generar .env
        env_path = base_path / "config" / ".env"
        env_content = self._generate_env_content()
        self._write_file(env_path, env_content)
        
        # 3. Generar settings.json
        settings_path = base_path / "config" / "settings.json"
        settings_content = json.dumps(self.workspace.configurations, indent=4)
        self._write_file(settings_path, settings_content)
        
        # 4. Generar docker-compose.yml
        docker_compose_path = base_path / "docker" / "docker-compose.yml"
        docker_compose_content = """version: '3.8'

        services:
        postgres:
            image: postgres:14
            container_name: dev_postgres
            environment:
            POSTGRES_DB: dev_db
            POSTGRES_USER: developer
            POSTGRES_PASSWORD: dev_password
            ports:
            - "5432:5432"
            volumes:
            - postgres_data:/var/lib/postgresql/data

        redis:
            image: redis:7
            container_name: dev_redis
            ports:
            - "6379:6379"

        volumes:
        postgres_data:
        """
        self._write_file(docker_compose_path, docker_compose_content)
        
        # 5. Generar setup.sh
        setup_script_path = base_path / "scripts" / "setup.sh"
        setup_script_content = """#!/bin/bash

        echo "Configurando workspace de Developer..."

        # Instalar herramientas básicas
        echo "Instalando Git..."
        sudo apt-get install -y git

        echo "Instalando Docker..."
        sudo apt-get install -y docker.io docker-compose

        echo "Instalando Python 3.11..."
        sudo apt-get install -y python3.11 python3-pip

        echo "Instalando Node.js..."
        curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
        sudo apt-get install -y nodejs

        echo "Configuración completada!"
        """
        self._write_file(setup_script_path, setup_script_content)
        
        return self
    
    def _generate_env_content(self):
        """Genera el contenido del archivo .env"""
        lines = ["# Environment Variables\n"]
        for key, value in self.workspace.environment_variables.items():
            lines.append(f"{key}={value}\n")
        return "".join(lines)
    
    def _format_tools_list(self):
        """Formatea la lista de herramientas para el README"""
        return "\n".join([f"- {tool}" for tool in self.workspace.tools])
    
    def _format_permissions_list(self):
        """Formatea la lista de permisos para el README"""
        return "\n".join([f"- {perm}" for perm in self.workspace.access_permissions])
    
    def _write_file(self, file_path, content):
        """Escribe contenido en un archivo y lo registra"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            self.workspace.created_files.append(str(file_path))
        except Exception as e:
            print(f"Error al crear archivo {file_path}: {e}")
    
    def _get_current_date(self):
        """Obtiene la fecha actual"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")