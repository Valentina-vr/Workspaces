from src.builders.workspace_builder import WorkspaceBuilder
import json


class FinanceBuilder(WorkspaceBuilder):
    """
    Builder concreto para crear un workspace de Finance.
    Implementa todos los métodos abstractos del WorkspaceBuilder.
    """
    
    def set_role(self):
        """Establece el rol como Finance"""
        self.workspace.role = "finance"
        return self
    
    def set_operating_system(self):
        """Establece Windows como sistema operativo"""
        self.workspace.operating_system = "Windows 11 Enterprise"
        return self
    
    def set_resources(self):
        """Establece recursos de hardware para finanzas"""
        self.workspace.ram = "16GB"
        self.workspace.cpu = "6 cores"
        self.workspace.storage = "512GB SSD"
        return self
    
    def install_tools(self):
        """Instala herramientas financieras"""
        self.workspace.tools = [
            "Microsoft Excel (Advanced)",
            "Power BI Desktop",
            "SAP ERP",
            "QuickBooks Enterprise",
            "Tableau",
            "SQL Server Management Studio",
            "Bloomberg Terminal",
            "Oracle Financial Services",
            "Microsoft Access",
            "Adobe Acrobat Pro",
            "Python (Anaconda - for financial analysis)",
            "R Studio"
        ]
        return self
    
    def configure_permissions(self):
        """Configura permisos de acceso para finanzas"""
        self.workspace.access_permissions = [
            "Financial databases (read/write)",
            "ERP system (full access)",
            "Banking platforms",
            "Accounting software (admin)",
            "Payroll systems",
            "Budget management tools",
            "Financial reporting systems",
            "Audit logs (read-only)",
            "Treasury management system",
            "Tax software"
        ]
        return self
    
    def set_environment_variables(self):
        """Establece variables de entorno para finanzas"""
        self.workspace.environment_variables = {
            "FISCAL_YEAR": "2024",
            "COMPANY_CURRENCY": "USD",
            "TAX_JURISDICTION": "US",
            "ACCOUNTING_METHOD": "Accrual",
            "DB_CONNECTION": "sqlserver://finance-db:1433",
            "REPORT_TIMEZONE": "America/New_York",
            "ENCRYPTION_LEVEL": "AES-256",
            "AUDIT_MODE": "enabled"
        }
        return self
    
    def apply_configurations(self):
        """Aplica configuraciones específicas para finanzas"""
        self.workspace.configurations = {
            "Security": "Multi-factor authentication enabled",
            "Encryption": "Full disk encryption (BitLocker)",
            "VPN": "Always-on corporate VPN",
            "Excel macros": "Enabled with security warnings",
            "Default file format": "Excel .xlsm (macro-enabled)",
            "Backup": "Automated daily backups",
            "Screen privacy": "Privacy filter required",
            "Session timeout": "15 minutes",
            "Data loss prevention": "Enabled",
            "Network access": "Restricted to corporate network"
        }
        return self
    
    def generate_files(self):
        """Genera los archivos de configuración físicos"""
        if not self.workspace.workspace_path:
            return self
        
        base_path = self.workspace.workspace_path
        
        # 1. Generar README.md
        readme_path = base_path / "README.md"
        readme_content = f"""# Finance Workspace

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
        finance_{self.workspace.user_name}_{self.workspace.user_id}/
        ├── reports/           # Reportes financieros
        ├── databases/         # Bases de datos y consultas
        ├── templates/         # Plantillas de Excel y documentos
        ├── config/            # Archivos de configuración
        └── docs/              # Documentación y procedimientos
        ```

        ## Variables de Entorno

        Ver archivo `config/.env` para las configuraciones de seguridad y conexiones.

        ## Permisos de Acceso

        {self._format_permissions_list()}

        ## Seguridad

        Este workspace tiene configuraciones de seguridad avanzadas:
        - Autenticación multifactor habilitada
        - Encriptación completa de disco
        - VPN corporativa siempre activa
        - Tiempo de sesión de 15 minutos
        - Prevención de pérdida de datos habilitada
        """
        self._write_file(readme_path, readme_content)
        
        # 2. Generar .env
        env_path = base_path / "config" / ".env"
        env_content = self._generate_env_content()
        self._write_file(env_path, env_content)
        
        # 3. Generar finance-config.json
        config_path = base_path / "config" / "finance-config.json"
        config_content = json.dumps({
            "tools": self.workspace.tools,
            "configurations": self.workspace.configurations,
            "security": {
                "mfa_enabled": True,
                "encryption": "AES-256",
                "session_timeout_minutes": 15,
                "vpn_required": True
            },
            "fiscal_info": {
                "fiscal_year": self.workspace.environment_variables.get("FISCAL_YEAR"),
                "currency": self.workspace.environment_variables.get("COMPANY_CURRENCY"),
                "tax_jurisdiction": self.workspace.environment_variables.get("TAX_JURISDICTION")
            }
        }, indent=4)
        self._write_file(config_path, config_content)
        
        # 4. Generar report-template.md
        report_template_path = base_path / "templates" / "monthly-report-template.md"
        report_template_content = """# Monthly Financial Report Template

        ## Período
        - **Mes:**
        - **Año:**
        - **Fecha de Generación:**

        ## Resumen Ejecutivo
        [Resumen de los principales hallazgos financieros del mes]

        ## Ingresos
        - **Ingresos Totales:**
        - **Ingresos por Producto/Servicio:**
        - **Variación vs Mes Anterior:**
        - **Variación vs Presupuesto:**

        ## Gastos
        - **Gastos Operativos:**
        - **Gastos Administrativos:**
        - **Gastos de Ventas:**
        - **Otros Gastos:**
        - **Total Gastos:**

        ## Utilidad
        - **Utilidad Bruta:**
        - **Utilidad Operativa:**
        - **Utilidad Neta:**
        - **Margen de Utilidad:**

        ## Estado de Flujo de Efectivo
        - **Efectivo Inicial:**
        - **Entradas de Efectivo:**
        - **Salidas de Efectivo:**
        - **Efectivo Final:**

        ## Análisis
        [Análisis detallado de las variaciones y tendencias]

        ## Recomendaciones
        [Recomendaciones basadas en el análisis]
        """
        self._write_file(report_template_path, report_template_content)
        
        # 5. Generar budget-template.md
        budget_template_path = base_path / "templates" / "budget-template.md"
        budget_template_content = """# Budget Template

        ## Información General
        - **Departamento:**
        - **Período:**
        - **Responsable:**

        ## Presupuesto de Ingresos
        | Concepto | Enero | Febrero | Marzo | Q1 Total |
        |----------|-------|---------|-------|----------|
        |          |       |         |       |          |

        ## Presupuesto de Gastos
        | Concepto | Enero | Febrero | Marzo | Q1 Total |
        |----------|-------|---------|-------|----------|
        |          |       |         |       |          |

        ## Análisis de Variaciones
        [Comparación con períodos anteriores]

        ## Notas
        """
        self._write_file(budget_template_path, budget_template_content)
        
        # 6. Generar security-guidelines.md
        security_path = base_path / "docs" / "security-guidelines.md"
        security_content = """# Security Guidelines

        ## Políticas de Seguridad

        ### Autenticación
        - MFA habilitada para todos los accesos
        - Cambio de contraseña cada 90 días
        - Contraseñas de mínimo 12 caracteres

        ### Acceso a Datos
        - Acceso basado en roles
        - Registro de todas las actividades
        - Revisión trimestral de permisos

        ### Manejo de Información
        - Toda información financiera debe estar encriptada
        - No compartir credenciales
        - Usar solo canales seguros para transferencia de datos

        ### Respaldo de Información
        - Respaldo automático diario
        - Respaldo semanal en sitio externo
        - Pruebas de restauración mensuales

        ### Incidentes de Seguridad
        En caso de incidente, contactar inmediatamente a:
        - Security Operations Center (SOC)
        - Gerente de Seguridad de la Información
        - Auditoría Interna
        """
        self._write_file(security_path, security_content)
        
        return self
    
    def _generate_env_content(self):
        """Genera el contenido del archivo .env"""
        lines = ["# Finance Environment Variables (CONFIDENTIAL)\n"]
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