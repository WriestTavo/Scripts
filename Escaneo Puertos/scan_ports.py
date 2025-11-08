#!/usr/bin/env python3
# scan_ports.py
# Escanea puertos abiertos en una IP o dominio
#
# Proyecto: Escáner de puertos simple en Python
# ---------------------------------------------
# Este script permite escanear un rango de puertos en una dirección IP o dominio
# especificado por el usuario. Utiliza sockets para intentar conectarse a cada puerto
# en el rango dado y determina si el puerto está abierto o cerrado.
#
# Funcionamiento:
# 1. El usuario ingresa una IP o dominio y un rango de puertos a escanear.
# 2. El programa resuelve el dominio a una IP si es necesario.
# 3. Intenta conectarse a cada puerto dentro del rango especificado.
# 4. Registra y muestra los puertos que están abiertos.
# 5. Guarda los resultados en un archivo de texto con formato legible y continuo.
#
# Salida:
# - Lista de puertos abiertos mostrada en consola.
# - Archivo de texto con los resultados del escaneo.

import socket
from datetime import datetime

def scan_ports(target, start_port=1, end_port=1024, timeout=0.5):
    """
    Escanea los puertos en el rango especificado para la IP o dominio dado.
    
    Parámetros:
    - target: dirección IP o dominio a escanear.
    - start_port: puerto inicial del rango (por defecto 1).
    - end_port: puerto final del rango (por defecto 1024).
    - timeout: tiempo en segundos para esperar respuesta en cada conexión.
    
    Retorna:
    - Lista de puertos abiertos encontrados.
    """
    open_ports = []  # Lista para almacenar puertos abiertos
    print(f"\nIniciando escaneo en {target} ({start_port}-{end_port})...\n")
    start_time = datetime.now()  # Marca el inicio del escaneo para medir duración

    # Itera sobre cada puerto en el rango especificado
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Crea un socket TCP
        s.settimeout(timeout)  # Establece el tiempo máximo de espera para la conexión
        try:
            result = s.connect_ex((target, port))  # Intenta conectar al puerto
            if result == 0:
                # Si la conexión fue exitosa (código 0), el puerto está abierto
                open_ports.append(port)
                print(f"🔓 Puerto abierto: {port}")
            s.close()  # Cierra el socket para liberar recursos
        except KeyboardInterrupt:
            # Permite al usuario interrumpir el escaneo con Ctrl+C
            print("\nEscaneo interrumpido por el usuario.")
            break
        except socket.gaierror:
            # Error al resolver el host (nombre o IP inválida)
            print("❌ Error: No se pudo resolver el host.")
            break
        except Exception as e:
            # Captura otros errores imprevistos durante la conexión
            print(f"Error en el puerto {port}: {e}")
            continue  # Continúa con el siguiente puerto

    end_time = datetime.now()  # Marca el fin del escaneo
    total_time = end_time - start_time  # Calcula duración total
    print(f"\nEscaneo completado en {total_time.seconds} segundos.")
    return open_ports  # Devuelve la lista de puertos abiertos

def save_results(target, ports):
    """
    Guarda los resultados del escaneo en un archivo de texto.
    
    Parámetros:
    - target: IP o dominio escaneado (se usa para nombrar el archivo).
    - ports: lista de puertos abiertos encontrados.
    """
    # Crea un nombre de archivo reemplazando puntos en el target para evitar problemas
    filename = f"puertos_abiertos_{target.replace('.', '_')}.txt"
    ts = datetime.now().isoformat(sep=' ', timespec='seconds')  # Timestamp legible
    # Formato continuo de puertos separados por coma, sin espacios
    continuous = ",".join(str(p) for p in ports) if ports else ""
    with open(filename, "w", encoding="utf-8") as f:
        # Escribe encabezado con información del escaneo
        f.write(f"Resultados del escaneo de {target}\n")
        f.write(f"Fecha: {ts}\n")
        f.write("=" * 40 + "\n")
        if ports:
            # Lista detallada de puertos abiertos
            for p in ports:
                f.write(f"Puerto abierto: {p}\n")
            # También escribe la lista en formato continuo para facilitar uso posterior
            f.write("\nFormato continuo (sin espacios):\n")
            f.write(continuous + "\n")
        else:
            # Mensaje si no se encontraron puertos abiertos
            f.write("No se encontraron puertos abiertos.\n")
    print(f"\nResultados guardados en: {filename}")

def main():
    """
    Función principal que maneja la interacción con el usuario y controla el flujo del programa.
    """
    # Solicita al usuario la IP o dominio a escanear
    target = input("Introduce una IP o dominio a escanear: ").strip()
    if not target:
        # Si no se ingresa nada, termina la ejecución con mensaje
        print("Debes ingresar un destino válido.")
        return

    try:
        # Intenta resolver el dominio a una dirección IP
        ip = socket.gethostbyname(target)
        print(f"IP resuelta: {ip}")
    except socket.gaierror:
        # Si no se puede resolver, informa y termina
        print("No se pudo resolver el dominio.")
        return

    # Solicita rango de puertos, con valores por defecto si el usuario no ingresa nada
    start_port = int(input("Puerto inicial [1]: ") or 1)
    end_port = int(input("Puerto final [1024]: ") or 1024)

    # Llama a la función de escaneo con los parámetros dados
    open_ports = scan_ports(ip, start_port, end_port)

    # Muestra los resultados en consola en dos formatos: lista y continuo
    if open_ports:
        continuous = ",".join(str(p) for p in open_ports)
        print("\nPuertos abiertos (lista):")
        for p in open_ports:
            print(f"Puerto abierto: {p}")
        print("\nPuertos abiertos (continuos):")
        print(continuous)
    else:
        # Mensaje si no se detectaron puertos abiertos
        print("\nNo se encontraron puertos abiertos.")

    # Guarda los resultados en un archivo para referencia futura
    save_results(target, open_ports)

# Punto de entrada del script: ejecuta main si el archivo se corre directamente
if __name__ == "__main__":
    main()