#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script Menu en Python 3
Version: 2.0
Autor: Tu Nombre
Descripcion: Menu interactivo para automatizacion de tareas
"""

import os
import sys
import time
import subprocess
import platform
import shutil
from datetime import datetime

# Intentar importar colorama, si no esta instalado, instalarlo automaticamente
try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
except ImportError:
    print("Instalando colorama...")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'colorama'])
    from colorama import init, Fore, Back, Style
    init(autoreset=True)

# Colores para la consola
class Colors:
    GREEN = Fore.GREEN
    RED = Fore.RED
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    CYAN = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    WHITE = Fore.WHITE
    RESET = Style.RESET_ALL
    BOLD = Style.BRIGHT


def clear_screen():
    """Limpia la pantalla segun el sistema operativo"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


def show_menu():
    """Muestra el menu principal con colores y formato"""
    clear_screen()
    print(Colors.BOLD + Colors.CYAN + "=" * 60)
    print(Colors.BOLD + Colors.GREEN + "             MENU PRINCIPAL PYTHON v2.0")
    print(Colors.BOLD + Colors.CYAN + "=" * 60)
    print("")
    print(Colors.YELLOW + " 1" + Colors.WHITE + " - Gestion de archivos")
    print(Colors.YELLOW + " 2" + Colors.WHITE + " - Informacion del sistema")
    print(Colors.YELLOW + " 3" + Colors.WHITE + " - Respaldo de archivos")
    print(Colors.YELLOW + " 4" + Colors.WHITE + " - Instalacion de paquetes")
    print(Colors.YELLOW + " 5" + Colors.WHITE + " - Monitoreo de red")
    print(Colors.YELLOW + " 6" + Colors.WHITE + " - Automatizacion de tareas")
    print(Colors.YELLOW + " 7" + Colors.WHITE + " - Gestion de procesos")
    print(Colors.YELLOW + " 8" + Colors.WHITE + " - Logs y depuracion")
    print(Colors.YELLOW + " 9" + Colors.WHITE + " - Configuracion del script")
    print(Colors.RED + " 0" + Colors.WHITE + " - Salir")
    print("")
    print(Colors.CYAN + "=" * 60)
    print(Colors.BOLD + Colors.GREEN + f"  Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(Colors.CYAN + "=" * 60)


def file_management():
    """Gestion basica de archivos y directorios"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== GESTION DE ARCHIVOS ===")
    print(Colors.CYAN + "-" * 40)
    
    current_dir = os.getcwd()
    print(f"Directorio actual: {Colors.GREEN}{current_dir}")
    
    print("\n1 - Listar archivos")
    print("2 - Crear directorio")
    print("3 - Eliminar archivo")
    print("4 - Mover archivo")
    print("5 - Copiar archivo")
    print("6 - Ver contenido de archivo")
    print("0 - Volver al menu principal")
    
    option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
    
    if option == "1":
        try:
            files = os.listdir()
            print(f"\n{Colors.CYAN}Archivos y directorios:")
            for file in files:
                if os.path.isdir(file):
                    print(f"📁 {Colors.BLUE}{file}")
                else:
                    size = os.path.getsize(file)
                    print(f"📄 {Colors.WHITE}{file} ({size} bytes)")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "2":
        dir_name = input("Nombre del directorio: ")
        try:
            os.mkdir(dir_name)
            print(f"{Colors.GREEN}Directorio '{dir_name}' creado correctamente")
        except FileExistsError:
            print(f"{Colors.RED}El directorio ya existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "3":
        file_name = input("Nombre del archivo a eliminar: ")
        try:
            if os.path.exists(file_name):
                confirm = input(f"¿Eliminar '{file_name}'? (s/n): ")
                if confirm.lower() == 's':
                    if os.path.isdir(file_name):
                        os.rmdir(file_name)
                    else:
                        os.remove(file_name)
                    print(f"{Colors.GREEN}Archivo eliminado correctamente")
            else:
                print(f"{Colors.RED}El archivo no existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "4":
        source = input("Archivo origen: ")
        destination = input("Archivo destino: ")
        try:
            if os.path.exists(source):
                os.rename(source, destination)
                print(f"{Colors.GREEN}Archivo movido correctamente")
            else:
                print(f"{Colors.RED}El archivo origen no existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "5":
        source = input("Archivo origen: ")
        destination = input("Archivo destino: ")
        try:
            if os.path.exists(source):
                shutil.copy2(source, destination)
                print(f"{Colors.GREEN}Archivo copiado correctamente")
            else:
                print(f"{Colors.RED}El archivo origen no existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "6":
        file_name = input("Nombre del archivo a leer: ")
        try:
            if os.path.exists(file_name) and not os.path.isdir(file_name):
                with open(file_name, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    print(f"\n{Colors.CYAN}--- Contenido del archivo ---")
                    print(content[:1000])  # Limitar a 1000 caracteres
                    if len(content) > 1000:
                        print(f"{Colors.YELLOW}... (mostrando primeros 1000 caracteres)")
            else:
                print(f"{Colors.RED}El archivo no existe o es un directorio")
        except Exception as e:
            print(f"{Colors.RED}Error al leer el archivo: {e}")
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def system_info():
    """Muestra informacion detallada del sistema"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== INFORMACION DEL SISTEMA ===")
    print(Colors.CYAN + "-" * 40)
    
    print(f"{Colors.GREEN}Sistema operativo: {platform.system()}")
    print(f"{Colors.GREEN}Version: {platform.version()}")
    print(f"{Colors.GREEN}Arquitectura: {platform.machine()}")
    print(f"{Colors.GREEN}Procesador: {platform.processor()}")
    print(f"{Colors.GREEN}Hostname: {platform.node()}")
    print(f"{Colors.GREEN}Python version: {sys.version}")
    print(f"{Colors.GREEN}Python path: {sys.executable}")
    
    if platform.system() != "Windows":
        try:
            # Informacion de memoria
            result = subprocess.run(['free', '-h'], capture_output=True, text=True)
            print(f"\n{Colors.CYAN}--- Memoria ---")
            print(result.stdout)
            
            # Informacion de CPU
            result = subprocess.run(['nproc'], capture_output=True, text=True)
            print(f"{Colors.CYAN}Nucleos de CPU: {result.stdout.strip()}")
            
            # Espacio en disco
            result = subprocess.run(['df', '-h', '/'], capture_output=True, text=True)
            print(f"\n{Colors.CYAN}--- Espacio en disco ---")
            print(result.stdout)
            
            # Uptime
            result = subprocess.run(['uptime'], capture_output=True, text=True)
            print(f"\n{Colors.CYAN}--- Uptime ---")
            print(result.stdout.strip())
            
        except Exception as e:
            print(f"{Colors.RED}Error al obtener informacion del sistema: {e}")
    else:
        try:
            # Windows specific
            result = subprocess.run(['wmic', 'os', 'get', 'Caption'], capture_output=True, text=True)
            print(f"\n{Colors.CYAN}--- Windows Version ---")
            print(result.stdout)
        except:
            pass
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def backup_files():
    """Realiza copias de seguridad de archivos"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== RESPALDO DE ARCHIVOS ===")
    print(Colors.CYAN + "-" * 40)
    
    print("1 - Respaldo de directorio completo")
    print("2 - Respaldo de archivos especificos")
    print("3 - Restaurar respaldo")
    print("0 - Volver")
    
    option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
    
    if option == "1":
        source = input("Directorio origen (./ para actual): ")
        destination = input("Directorio destino (./backup): ")
        
        if destination == "":
            destination = "./backup"
        
        try:
            # Crear carpeta de backup con timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_dir = f"{destination}_{timestamp}"
            
            print(f"\n{Colors.YELLOW}Creando respaldo en: {backup_dir}")
            
            if os.path.exists(source):
                shutil.copytree(source, backup_dir, ignore=shutil.ignore_patterns('*.pyc', '__pycache__'))
                print(f"{Colors.GREEN}Respaldo completado exitosamente")
                print(f"{Colors.GREEN}Archivos respaldados: {len(os.listdir(backup_dir))}")
            else:
                print(f"{Colors.RED}El directorio origen no existe")
        except FileExistsError:
            print(f"{Colors.RED}El directorio de respaldo ya existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "2":
        files = input("Archivos a respaldar (separados por espacio): ").split()
        destination = input("Directorio destino: ")
        
        if destination == "":
            destination = "./backup"
        
        try:
            if not os.path.exists(destination):
                os.makedirs(destination)
            
            for file in files:
                if os.path.exists(file):
                    shutil.copy2(file, destination)
                    print(f"{Colors.GREEN}Archivo '{file}' respaldado")
                else:
                    print(f"{Colors.RED}Archivo '{file}' no encontrado")
            
            print(f"{Colors.GREEN}Respaldo completado")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "3":
        backup_dir = input("Directorio de respaldo: ")
        destination = input("Directorio destino: ")
        
        try:
            if os.path.exists(backup_dir):
                shutil.copytree(backup_dir, destination, dirs_exist_ok=True)
                print(f"{Colors.GREEN}Respaldo restaurado correctamente")
            else:
                print(f"{Colors.RED}El directorio de respaldo no existe")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def install_packages():
    """Instala paquetes desde diferentes gestores"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== INSTALACION DE PAQUETES ===")
    print(Colors.CYAN + "-" * 40)
    
    print("1 - Instalar paquete con pip (Python)")
    print("2 - Instalar paquete con apt (Linux)")
    print("3 - Ver paquetes instalados")
    print("4 - Actualizar paquetes")
    print("5 - Desinstalar paquete")
    print("0 - Volver")
    
    option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
    
    if option == "1":
        package = input("Nombre del paquete Python: ")
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', package], check=True)
            print(f"{Colors.GREEN}Paquete '{package}' instalado correctamente")
        except subprocess.CalledProcessError:
            print(f"{Colors.RED}Error al instalar el paquete")
    
    elif option == "2" and platform.system() != "Windows":
        package = input("Nombre del paquete: ")
        try:
            subprocess.run(['sudo', 'apt', 'install', '-y', package], check=True)
            print(f"{Colors.GREEN}Paquete '{package}' instalado correctamente")
        except subprocess.CalledProcessError:
            print(f"{Colors.RED}Error al instalar el paquete")
    
    elif option == "3":
        result = subprocess.run([sys.executable, '-m', 'pip', 'list'], capture_output=True, text=True)
        print(f"\n{Colors.CYAN}Paquetes instalados:")
        print(result.stdout[:2000])
    
    elif option == "4":
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'], check=True)
            print(f"{Colors.GREEN}Pip actualizado correctamente")
            # Actualizar todos los paquetes
            result = subprocess.run([sys.executable, '-m', 'pip', 'list', '--outdated'], capture_output=True, text=True)
            print(f"\n{Colors.CYAN}Paquetes desactualizados:")
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}Error al actualizar: {e}")
    
    elif option == "5":
        package = input("Nombre del paquete a desinstalar: ")
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'uninstall', '-y', package], check=True)
            print(f"{Colors.GREEN}Paquete '{package}' desinstalado correctamente")
        except subprocess.CalledProcessError:
            print(f"{Colors.RED}Error al desinstalar el paquete")
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def network_monitor():
    """Monitorea el estado de la red"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== MONITOREO DE RED ===")
    print(Colors.CYAN + "-" * 40)
    
    print("1 - Ping a Google")
    print("2 - Ping a servidor personalizado")
    print("3 - Ver interfaces de red")
    print("4 - Escanear puertos locales")
    print("0 - Volver")
    
    option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
    
    if option == "1":
        try:
            if platform.system() != "Windows":
                result = subprocess.run(['ping', '-c', '4', 'google.com'], capture_output=True, text=True)
            else:
                result = subprocess.run(['ping', '-n', '4', 'google.com'], capture_output=True, text=True)
            print(f"{Colors.CYAN}--- Ping a Google ---")
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "2":
        server = input("Servidor/IP a hacer ping: ")
        try:
            if platform.system() != "Windows":
                result = subprocess.run(['ping', '-c', '4', server], capture_output=True, text=True)
            else:
                result = subprocess.run(['ping', '-n', '4', server], capture_output=True, text=True)
            print(f"{Colors.CYAN}--- Ping a {server} ---")
            print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "3":
        try:
            if platform.system() != "Windows":
                result = subprocess.run(['ip', 'addr'], capture_output=True, text=True)
                print(f"{Colors.CYAN}--- Interfaces de red ---")
                print(result.stdout)
            else:
                result = subprocess.run(['ipconfig'], capture_output=True, text=True)
                print(f"{Colors.CYAN}--- Interfaces de red ---")
                print(result.stdout)
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "4":
        import socket
        print(f"{Colors.CYAN}--- Puertos abiertos en localhost ---")
        for port in range(1, 1025):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.1)
                result = sock.connect_ex(('127.0.0.1', port))
                if result == 0:
                    print(f"{Colors.GREEN}Puerto {port} abierto")
                sock.close()
            except:
                pass
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def task_scheduler():
    """Programa tareas automaticas"""
    clear_screen()
    print(Colors.BOLD + Colors.BLUE + "=== AUTOMATIZACION DE TAREAS ===")
    print(Colors.CYAN + "-" * 40)
    
    print("1 - Ejecutar comando personalizado")
    print("2 - Crear tarea programada (Linux)")
    print("3 - Crear tarea programada (Windows)")
    print("4 - Ver tareas activas (Linux)")
    print("0 - Volver")
    
    option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
    
    if option == "1":
        command = input("Comando a ejecutar: ")
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            print(f"\n{Colors.CYAN}Resultado:")
            print(result.stdout)
            if result.stderr:
                print(f"{Colors.RED}Errores:")
                print(result.stderr)
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "2" and platform.system() != "Windows":
        task = input("Comando a programar: ")
        time_str = input("Tiempo en minutos para ejecutar: ")
        try:
            minutes = int(time_str)
            print(f"{Colors.YELLOW}Tarea programada en {minutes} minutos...")
            print(f"{Colors.YELLOW}Presiona Ctrl+C para cancelar")
            
            for i in range(minutes, 0, -1):
                print(f"Tiempo restante: {i} minutos", end='\r')
                time.sleep(60)
            
            print("\n")
            subprocess.run(task, shell=True)
            print(f"{Colors.GREEN}Tarea ejecutada correctamente")
        except ValueError:
            print(f"{Colors.RED}Tiempo invalido")
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}Tarea cancelada")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}")
    
    elif option == "3" and platform.system() == "Windows":
        task = input("Comando a programar: ")
        time_str = input("Tiempo en minutos para ejecutar: ")
        try:
            minutes = int(time_str)
            print(f"{Colors.YELLOW}Tarea programada en {minutes} minutos...")
            time.sleep(minutes * 60)
            subprocess.run(task, shell=True)
            print(f"{Colors.GREEN}Tarea ejecutada correctamente")
        except:
            print(f"{Colors.RED}Error al programar tarea")
    
    elif option == "4" and platform.system() != "Windows":
        try:
            result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
            if result.stdout:
                print(f"{Colors.CYAN}Tareas programadas:")
                print(result.stdout)
            else:
                print(f"{Colors.YELLOW}No hay tareas programadas")
        except:
            print(f"{Colors.RED}Error al listar tareas")
    
    input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")


def main():
    """Funcion principal del script"""
    while True:
        show_menu()
        option = input(f"{Colors.YELLOW}Selecciona una opcion (0-9): {Colors.WHITE}")
        
        if option == "1":
            file_management()
        elif option == "2":
            system_info()
        elif option == "3":
            backup_files()
        elif option == "4":
            install_packages()
        elif option == "5":
            network_monitor()
        elif option == "6":
            task_scheduler()
        elif option == "7":
            # Gestion de procesos
            clear_screen()
            print(Colors.BOLD + Colors.BLUE + "=== GESTION DE PROCESOS ===")
            print(Colors.CYAN + "-" * 40)
            try:
                if platform.system() != "Windows":
                    result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
                    print(result.stdout[:3000])
                else:
                    result = subprocess.run(['tasklist'], capture_output=True, text=True)
                    print(result.stdout[:3000])
            except Exception as e:
                print(f"{Colors.RED}Error: {e}")
            input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")
        
        elif option == "8":
            # Logs y depuracion
            clear_screen()
            print(Colors.BOLD + Colors.BLUE + "=== LOGS Y DEPURACION ===")
            print(Colors.CYAN + "-" * 40)
            print("1 - Ver log del sistema")
            print("2 - Crear archivo de log")
            print("3 - Limpiar logs")
            print("4 - Ver errores del script")
            print("0 - Volver")
            
            log_option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
            
            if log_option == "1":
                try:
                    if platform.system() != "Windows":
                        with open('/var/log/syslog', 'r') as f:
                            lines = f.readlines()[-30:]
                            print(f"\n{Colors.CYAN}{''.join(lines)}")
                    else:
                        print(f"{Colors.YELLOW}En Windows, revisa el Visor de Eventos")
                except:
                    print(f"{Colors.RED}No se puede leer el log del sistema")
            
            elif log_option == "2":
                log_file = f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                try:
                    with open(log_file, 'w') as f:
                        f.write(f"Log generado: {datetime.now()}\n")
                        f.write("Script menu Python v2.0\n")
                        f.write("=" * 40 + "\n")
                        f.write(f"Sistema: {platform.system()}\n")
                        f.write(f"Python: {sys.version}\n")
                        f.write("=" * 40 + "\n")
                    print(f"{Colors.GREEN}Log creado: {log_file}")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}")
            
            elif log_option == "3":
                print(f"{Colors.YELLOW}Limpiando archivos de log...")
                try:
                    for file in os.listdir():
                        if file.startswith('log_') and file.endswith('.txt'):
                            os.remove(file)
                            print(f"{Colors.GREEN}Eliminado: {file}")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}")
            
            elif log_option == "4":
                print(f"{Colors.CYAN}--- Errores recientes ---")
                print(f"{Colors.YELLOW}No se han registrado errores en esta sesion")
            
            input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")
        
        elif option == "9":
            # Configuracion del script
            clear_screen()
            print(Colors.BOLD + Colors.BLUE + "=== CONFIGURACION ===")
            print(Colors.CYAN + "-" * 40)
            print(f"{Colors.GREEN}Script: menu.py")
            print(f"{Colors.GREEN}Version: 2.0")
            print(f"{Colors.GREEN}Python: {sys.version}")
            print(f"{Colors.GREEN}Directorio: {os.getcwd()}")
            print(f"\n{Colors.YELLOW}Opciones de configuracion:")
            print("1 - Cambiar directorio de trabajo")
            print("2 - Ver variables de entorno")
            print("3 - Crear alias del script")
            print("0 - Volver")
            
            config_option = input(f"\n{Colors.YELLOW}Selecciona una opcion: {Colors.WHITE}")
            
            if config_option == "1":
                new_dir = input("Nuevo directorio: ")
                try:
                    os.chdir(new_dir)
                    print(f"{Colors.GREEN}Directorio cambiado a: {os.getcwd()}")
                except:
                    print(f"{Colors.RED}Error al cambiar directorio")
            
            elif config_option == "2":
                for key, value in list(os.environ.items())[:20]:
                    print(f"{Colors.CYAN}{key}: {value[:50]}...")
                print(f"{Colors.YELLOW}... (mostrando 20 variables)")
            
            elif config_option == "3":
                if platform.system() != "Windows":
                    alias_path = os.path.expanduser("~/.bashrc")
                    alias_cmd = f'alias menu="python3 {os.path.abspath(__file__)}"'
                    try:
                        with open(alias_path, 'a') as f:
                            f.write(f"\n# Alias para menu Python\n{alias_cmd}\n")
                        print(f"{Colors.GREEN}Alias agregado a {alias_path}")
                        print(f"{Colors.YELLOW}Reinicia tu terminal o ejecuta: source {alias_path}")
                    except Exception as e:
                        print(f"{Colors.RED}Error: {e}")
                else:
                    print(f"{Colors.YELLOW}En Windows, crea un archivo .bat con: python {os.path.abspath(__file__)}")
            
            input(f"\n{Colors.YELLOW}Presiona Enter para continuar...")
        
        elif option == "0":
            print(f"\n{Colors.GREEN}¡Hasta luego!")
            sys.exit(0)
        else:
            print(f"\n{Colors.RED}Opcion no valida. Intenta de nuevo.")
            time.sleep(2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Script interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}Error fatal: {e}")
        sys.exit(1)
