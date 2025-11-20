# src/builders/marketing_builder.py

from src.builders.workspace_builder import WorkspaceBuilder
import json


class MarketingBuilder(WorkspaceBuilder):
    """
    Builder concreto para crear un workspace de Marketing.
    Implementa todos los métodos abstractos del WorkspaceBuilder.
    """
    
    def set_role(self):
        """Establece el rol como Marketing"""
        self.workspace.role = "marketing"
        return self
    
    def set_operating_system(self):
        """Establece Windows como sistema operativo"""
        self.workspace.operating_system = "Windows 11 Pro"
        return self
    
    def set_resources(self):
        """Establece recursos de hardware para marketing"""
        self.workspace.ram = "8GB"
        self.workspace.cpu = "4 cores"
        self.workspace.storage = "256GB SSD"
        return self
    
    def install_tools(self):
        """Instala herramientas de marketing"""
        self.workspace.tools = [
            "Adobe Creative Cloud",
            "Canva Pro",
            "Google Analytics",
            "Google Ads Manager",
            "HubSpot CRM",
            "Mailchimp",
            "Hootsuite",
            "SEMrush",
            "Microsoft Office 365",
            "Zoom",
            "Slack",
            "Trello"
        ]
        return self
    
    def configure_permissions(self):
        """Configura permisos de acceso para marketing"""
        self.workspace.access_permissions = [
            "Google Analytics dashboard",
            "Social media accounts (Facebook, Instagram, LinkedIn, Twitter)",
            "Email marketing platforms",
            "CRM system (read/write)",
            "Advertising platforms (Google Ads, Facebook Ads)",
            "Content management system (CMS)",
            "Marketing automation tools",
            "Analytics and reporting tools"
        ]
        return self
    
    def set_environment_variables(self):
        """Establece variables de entorno para marketing"""
        self.workspace.environment_variables = {
            "GOOGLE_ANALYTICS_ID": "UA-XXXXXXXXX-X",
            "FACEBOOK_PIXEL_ID": "XXXXXXXXXXXX",
            "MAILCHIMP_API_KEY": "xxxxxxxxxxxxxxxxxxxxxxxx",
            "HUBSPOT_API_KEY": "xxxxxxxxxxxxxxxxxxxxxxxx",
            "TIMEZONE": "America/New_York",
            "CAMPAIGN_ENV": "production"
        }
        return self
    
    def apply_configurations(self):
        """Aplica configuraciones específicas para marketing"""
        self.workspace.configurations = {
            "Browser": "Google Chrome with marketing extensions",
            "Default apps": "Adobe Creative Suite, Canva",
            "Email client": "Outlook 365",
            "Calendar sync": "Google Calendar integration",
            "Social media tools": "Hootsuite, Buffer configured",
            "Analytics dashboards": "Pre-configured templates",
            "Collaboration": "Slack + Microsoft Teams",
            "File storage": "Google Drive + Dropbox"
        }
        return self
    
    def generate_files(self):
        """Genera los archivos de configuración físicos"""
        if not self.workspace.workspace_path:
            return self
        
        base_path = self.workspace.workspace_path
        
        # 1. Generar README.md
        readme_path = base_path / "README.md"
        readme_content = f"""# Marketing Workspace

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
        marketing_{self.workspace.user_name}_{self.workspace.user_id}/
        ├── campaigns/         # Campañas de marketing
        ├── assets/            # Recursos visuales y multimedia
        ├── reports/           # Reportes y análisis
        ├── config/            # Archivos de configuración
        └── docs/              # Documentación
        ```

        ## Variables de Entorno

        Ver archivo `config/.env` para las API keys y configuraciones.

        ## Permisos de Acceso

        {self._format_permissions_list()}

        ## Guía Rápida

        ### Campañas
        Usa la carpeta `campaigns/` para organizar tus campañas por trimestre o proyecto.

        ### Assets
        Almacena imágenes, videos y otros recursos en `assets/`.

        ### Reportes
        Genera y almacena reportes de rendimiento en `reports/`.
        """
        self._write_file(readme_path, readme_content)
        
        # 2. Generar .env
        env_path = base_path / "config" / ".env"
        env_content = self._generate_env_content()
        self._write_file(env_path, env_content)
        
        # 3. Generar marketing-config.json
        config_path = base_path / "config" / "marketing-config.json"
        config_content = json.dumps({
            "tools": self.workspace.tools,
            "configurations": self.workspace.configurations,
            "platforms": {
                "social_media": ["Facebook", "Instagram", "LinkedIn", "Twitter"],
                "analytics": ["Google Analytics", "SEMrush"],
                "email": ["Mailchimp", "HubSpot"]
            }
        }, indent=4)
        self._write_file(config_path, config_content)
        
        # 4. Generar campaign-template.md
        campaign_template_path = base_path / "campaigns" / "campaign-template.md"
        campaign_template_content = """# Campaign Template

            ## Información General
            - **Nombre de la Campaña:**
            - **Objetivo:**
            - **Fecha de Inicio:**
            - **Fecha de Finalización:**
            - **Presupuesto:**

            ## Target Audience
            - **Demografía:**
            - **Intereses:**
            - **Comportamiento:**

            ## Canales
            - [ ] Facebook Ads
            - [ ] Instagram Ads
            - [ ] Google Ads
            - [ ] Email Marketing
            - [ ] LinkedIn Ads

            ## KPIs
            - Impresiones:
            - Clicks:
            - Conversiones:
            - ROI:

            ## Notas
            """
        self._write_file(campaign_template_path, campaign_template_content)
        
        # 5. Generar social-media-schedule.md
        schedule_path = base_path / "docs" / "social-media-schedule.md"
        schedule_content = """# Social Media Schedule

            ## Semana 1

            ### Lunes
            - **Facebook:** 
            - **Instagram:** 
            - **LinkedIn:** 
            - **Twitter:** 

            ### Martes
            - **Facebook:** 
            - **Instagram:** 
            - **LinkedIn:** 
            - **Twitter:** 

            ### Miércoles
            - **Facebook:** 
            - **Instagram:** 
            - **LinkedIn:** 
            - **Twitter:** 

            ### Jueves
            - **Facebook:** 
            - **Instagram:** 
            - **LinkedIn:** 
            - **Twitter:** 

            ### Viernes
            - **Facebook:** 
            - **Instagram:** 
            - **LinkedIn:** 
            - **Twitter:** 
            """
        self._write_file(schedule_path, schedule_content)
        
        return self
    
    def _generate_env_content(self):
        """Genera el contenido del archivo .env"""
        lines = ["# Marketing Environment Variables\n"]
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