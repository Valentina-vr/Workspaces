# Sistema de Generación de Workspaces Virtuales - Patrón Builder

Sistema backend en Python que implementa el **patrón de diseño Builder** para generar espacios de trabajo virtuales configurados automáticamente según el rol del usuario (Developer, Marketing, Finance).

## Tabla de Contenidos
- [Descripción del Problema](#descripción-del-problema)
- [Solución Implementada](#solución-implementada)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Patrón Builder - Implementación](#patrón-builder---implementación)
- [Flujo de Ejecución](#flujo-de-ejecución)
- [Diagrama de Arquitectura](#diagrama-de-arquitectura)


---

## Descripción del Problema

Se requiere un sistema que genere espacios de trabajo virtuales configurados automáticamente según el rol del usuario. Cada workspace debe:

- Tener configuraciones específicas según el rol (Developer, Marketing, Finance)
- Construirse paso a paso de manera incremental
- Generar estructura de carpetas y archivos de configuración reales
- Ser único por usuario (identificado por nombre e ID)

---

## Solución Implementada

Se implementó el **patrón de diseño creacional Builder** que permite:

1. **Construcción paso a paso**: Cada workspace se construye incrementalmente
2. **Flexibilidad**: Diferentes configuraciones según el rol sin código duplicado
3. **Reutilización**: El mismo proceso de construcción genera diferentes workspaces
4. **Separación de responsabilidades**: La lógica de construcción está separada del producto final

---

### Descripción de Carpetas

#### `src/models/`
Contiene el **producto final** que será construido. La clase `Workspace` representa el espacio de trabajo virtual con todos sus atributos (rol, sistema operativo, herramientas, permisos, etc.).

#### `src/builders/`
Contiene la **lógica de construcción**:
- **`workspace_builder.py`**: Clase abstracta que define los pasos obligatorios que todo builder debe implementar
- **`developer_builder.py`**: Implementación concreta para construir workspaces de desarrolladores
- **`marketing_builder.py`**: Implementación concreta para construir workspaces de marketing
- **`finance_builder.py`**: Implementación concreta para construir workspaces de finanzas

#### `src/director/`
Contiene el **Director** que orquesta el proceso de construcción. Define el orden en que se ejecutan los pasos y coordina al builder para generar el workspace completo.

#### `src/utils/`
Contiene **utilidades y configuraciones** como la ruta base donde se generarán los workspaces y funciones auxiliares para crear la estructura de carpetas.

---

## Patrón Builder - Implementación

### Componentes del Patrón
```
┌─────────────┐
│   Cliente   │ (main.py)
│   (main.py) │
└──────┬──────┘
       │
       │ 1. Crea builder
       │ 2. Pasa al director
       ▼
┌─────────────────┐
│    Director     │
│  (Orquestador)  │
└────────┬────────┘
         │
         │ Ejecuta pasos
         │ en orden
         ▼
┌──────────────────────┐
│  WorkspaceBuilder    │ (Abstracto)
│  ────────────────    │
│  + set_role()        │
│  + set_resources()   │
│  + install_tools()   │
│  + generate_files()  │
└──────────┬───────────┘
           │
    ┌──────┴──────┬──────────────┐
    │             │              │
    ▼             ▼              ▼
┌─────────┐  ┌─────────┐  ┌─────────┐
│Developer│  │Marketing│  │ Finance │
│ Builder │  │ Builder │  │ Builder │
└────┬────┘  └────┬────┘  └────┬────┘
     │            │             │
     └────────────┴─────────────┘
                  │
                  ▼
          ┌──────────────┐
          │  Workspace   │ (Producto)
          └──────────────┘
```

### Ventajas de usar Builder en este proyecto

1. **Construcción compleja simplificada**: El workspace tiene muchos atributos y configuraciones, Builder permite construirlo paso a paso
2. **Diferentes representaciones**: Mismo proceso de construcción, diferentes resultados (Developer, Marketing, Finance)
3. **Código limpio**: Evita constructores con muchos parámetros
4. **Flexibilidad**: Fácil agregar nuevos roles sin modificar código existente
5. **Control del proceso**: El Director controla el orden de construcción

---
## Flujo de Ejecución
```mermaid
sequenceDiagram
    participant U as Usuario
    participant M as Main
    participant D as Director
    participant B as Builder (Developer/Marketing/Finance)
    participant FS as Sistema de Archivos

    U->>M: Selecciona rol (ej: Developer)
    U->>M: Ingresa nombre e ID
    
    M->>B: Crea Builder específico
    M->>D: Crea Director con Builder
    M->>D: build_full_workspace(nombre, id)
    
    Note over D,B: Proceso de construcción paso a paso
    
    D->>B: 1. set_role()
    D->>B: 2. set_user_info()
    D->>B: 3. create_physical_structure()
    B->>FS: Crear carpetas
    
    D->>B: 4. set_operating_system()
    D->>B: 5. set_resources()
    D->>B: 6. install_tools()
    D->>B: 7. configure_permissions()
    D->>B: 8. set_environment_variables()
    D->>B: 9. apply_configurations()
    
    D->>B: 10. generate_files()
    B->>FS: Crear archivos (README, .env, configs)
    
    D->>B: get_workspace()
    B-->>M: Workspace completo
    
    M->>U: Mostrar resumen del workspace creado
    
    Note over U,FS: ✅ Workspace creado exitosamente
```

## Diagrama de Arquitectura

### Diagrama de Clases (Patrón Builder)
```mermaid
classDiagram
    class Workspace {
        -role: str
        -operating_system: str
        -tools: list
        -ram: str
        -cpu: str
        -storage: str
        -access_permissions: list
        -environment_variables: dict
        -configurations: dict
        -user_name: str
        -user_id: str
        -workspace_path: Path
        -created_files: list
        +display_summary()
    }

    class WorkspaceBuilder {
        <<abstract>>
        #workspace: Workspace
        +set_role()*
        +set_user_info(name, id)
        +create_physical_structure()
        +set_operating_system()*
        +set_resources()*
        +install_tools()*
        +configure_permissions()*
        +set_environment_variables()*
        +apply_configurations()*
        +generate_files()*
        +get_workspace(): Workspace
    }

    class DeveloperBuilder {
        +set_role()
        +set_operating_system()
        +set_resources()
        +install_tools()
        +configure_permissions()
        +set_environment_variables()
        +apply_configurations()
        +generate_files()
    }

    class MarketingBuilder {
        +set_role()
        +set_operating_system()
        +set_resources()
        +install_tools()
        +configure_permissions()
        +set_environment_variables()
        +apply_configurations()
        +generate_files()
    }

    class FinanceBuilder {
        +set_role()
        +set_operating_system()
        +set_resources()
        +install_tools()
        +configure_permissions()
        +set_environment_variables()
        +apply_configurations()
        +generate_files()
    }

    class WorkspaceDirector {
        -builder: WorkspaceBuilder
        +build_full_workspace(name, id): Workspace
        +build_minimal_workspace(name, id): Workspace
    }

    WorkspaceBuilder <|-- DeveloperBuilder
    WorkspaceBuilder <|-- MarketingBuilder
    WorkspaceBuilder <|-- FinanceBuilder
    WorkspaceBuilder --> Workspace : construye
    WorkspaceDirector o-- WorkspaceBuilder : usa
```


## Autor

**Valentina Villada Rendón**  
Politécnico Colombiano Jaime Isaza Cadavid  
Curso: Diseño de Software

---

## Licencia

Este proyecto es un ejercicio académico para la implementación del patrón de diseño Builder.