
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.builders.developer_builder import DeveloperBuilder
from src.builders.marketing_builder import MarketingBuilder
from src.builders.finance_builder import FinanceBuilder
from src.director.workspace_director import WorkspaceDirector


def print_menu():
    """Muestra el menú de opciones"""
    print("\n" + "="*60)
    print("SISTEMA DE GENERACIÓN DE WORKSPACES VIRTUALES")
    print("="*60)
    print("\nSeleccione el tipo de workspace a crear:")
    print("1. Developer Workspace")
    print("2. Marketing Workspace")
    print("3. Finance Workspace")
    print("4. Comparar todos los workspaces")
    print("5. Crear workspace mínimo (Developer)")
    print("0. Salir")
    print("="*60)


def get_user_info():
    """Solicita la información del usuario"""
    print("\n" + "-"*60)
    print("INFORMACIÓN DEL USUARIO")
    print("-"*60)
    user_name = input("Ingrese su nombre completo: ").strip()
    user_id = input("Ingrese su número de identificación: ").strip()
    
    if not user_name or not user_id:
        print("\nError: Debe ingresar nombre e identificación.")
        return None, None
    
    return user_name, user_id


def create_developer_workspace():
    """Crea un workspace para Developer"""
    user_name, user_id = get_user_info()
    if not user_name or not user_id:
        return None
    
    builder = DeveloperBuilder()
    director = WorkspaceDirector(builder)
    workspace = director.build_full_workspace(user_name, user_id)
    workspace.display_summary()
    return workspace


def create_marketing_workspace():
    """Crea un workspace para Marketing"""
    user_name, user_id = get_user_info()
    if not user_name or not user_id:
        return None
    
    builder = MarketingBuilder()
    director = WorkspaceDirector(builder)
    workspace = director.build_full_workspace(user_name, user_id)
    workspace.display_summary()
    return workspace


def create_finance_workspace():
    """Crea un workspace para Finance"""
    user_name, user_id = get_user_info()
    if not user_name or not user_id:
        return None
    
    builder = FinanceBuilder()
    director = WorkspaceDirector(builder)
    workspace = director.build_full_workspace(user_name, user_id)
    workspace.display_summary()
    return workspace


def compare_all_workspaces():
    """Crea y compara todos los tipos de workspaces"""
    print("\nCreando todos los workspaces para comparación...\n")
    
    user_name, user_id = get_user_info()
    if not user_name or not user_id:
        return
    
    # Developer
    print("\n" + "="*60)
    print("DEVELOPER WORKSPACE")
    print("="*60)
    dev_builder = DeveloperBuilder()
    dev_director = WorkspaceDirector(dev_builder)
    dev_workspace = dev_director.build_full_workspace(user_name, user_id)
    dev_workspace.display_summary()
    
    input("\nPresione Enter para continuar...")
    
    # Marketing
    print("\n" + "="*60)
    print("MARKETING WORKSPACE")
    print("="*60)
    mark_builder = MarketingBuilder()
    mark_director = WorkspaceDirector(mark_builder)
    mark_workspace = mark_director.build_full_workspace(user_name, user_id)
    mark_workspace.display_summary()
    
    input("\nPresione Enter para continuar...")
    
    # Finance
    print("\n" + "="*60)
    print("FINANCE WORKSPACE")
    print("="*60)
    fin_builder = FinanceBuilder()
    fin_director = WorkspaceDirector(fin_builder)
    fin_workspace = fin_director.build_full_workspace(user_name, user_id)
    fin_workspace.display_summary()


def create_minimal_workspace():
    """Crea un workspace mínimo (solo configuración básica)"""
    user_name, user_id = get_user_info()
    if not user_name or not user_id:
        return None
    
    builder = DeveloperBuilder()
    director = WorkspaceDirector(builder)
    workspace = director.build_minimal_workspace(user_name, user_id)
    workspace.display_summary()
    return workspace


def main():
    """Función principal del programa"""
    while True:
        print_menu()
        
        try:
            option = input("\nIngrese su opción: ").strip()
            
            if option == "0":
                print("\nGracias por usar el sistema. Hasta luego.\n")
                break
            
            elif option == "1":
                create_developer_workspace()
                input("\nPresione Enter para volver al menú...")
            
            elif option == "2":
                create_marketing_workspace()
                input("\nPresione Enter para volver al menú...")
            
            elif option == "3":
                create_finance_workspace()
                input("\nPresione Enter para volver al menú...")
            
            elif option == "4":
                compare_all_workspaces()
                input("\nPresione Enter para volver al menú...")
            
            elif option == "5":
                create_minimal_workspace()
                input("\nPresione Enter para volver al menú...")
            
            else:
                print("\nOpción inválida. Por favor intente de nuevo.")
                input("\nPresione Enter para continuar...")
        
        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido. Hasta luego!\n")
            break
        except Exception as e:
            print(f"\nError: {e}")
            input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    main()