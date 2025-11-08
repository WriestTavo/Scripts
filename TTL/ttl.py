#!/usr/bin/env python3
# get_ttl_min.py
# Script básico de TTL: pide IP o URL y muestra TTL y tiempo de respuesta en la terminal.

import subprocess
import platform
import re
import socket

def normalize(host):
    # Limpia la entrada, elimina http:// o https:// y extrae el host principal
    host = host.strip()
    host = re.sub(r'^https?://', '', host, flags=re.I)
    return host.split('/')[0]

def resolve(host):
    # Intenta obtener la IP a partir del host
    try:
        return socket.gethostbyname(host)
    except Exception:
        return None

def ping_extract(host_or_ip, timeout=4):
    # Ejecuta un ping y extrae TTL y tiempo de respuesta (ms)
    system = platform.system().lower()
    if 'windows' in system:
        # Comando ping para Windows
        cmd = ['ping', '-n', '1', '-w', str(int(timeout * 1000)), host_or_ip]
    else:
        # Comando ping para Unix/Linux/Mac
        cmd = ['ping', '-c', '1', host_or_ip]

    try:
        # Ejecuta el ping y captura la salida
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout+1)
        out = (p.stdout or "") + (p.stderr or "")
    except Exception as e:
        # En caso de error al ejecutar ping
        return None, None, f"error: {e}"

    # Busca el valor TTL en la salida del ping (varios formatos)
    ttl_m = re.search(r'\bttl[=:\s]*([0-9]{1,3})\b', out, flags=re.I)
    # Busca el tiempo de respuesta en ms
    time_m = re.search(r'\btime[=<]?\s*([\d\.]+)\s*ms\b', out, flags=re.I)

    ttl = ttl_m.group(1) if ttl_m else None
    time_ms = time_m.group(1) if time_m else None
    return ttl, time_ms, None

def main():
    # Solicita al usuario la IP o URL
    raw = input("Introduce IP o URL: ").strip()
    if not raw:
        print("No ingresaste nada. Saliendo.")
        return

    # Normaliza la entrada y resuelve la IP
    host = normalize(raw)
    ip = resolve(host)

    print(f"Host: {host}")
    print(f"IP resuelta: {ip or 'No resuelta'}")

    if ip:
        # Si se resolvió la IP, hace ping y muestra TTL y tiempo
        ttl, time_ms, err = ping_extract(ip)
        if err:
            print("Error al ejecutar ping:", err)
            return
        print(f"TTL: {ttl or 'No detectado'}")
        print(f"Tiempo (ms): {time_ms or 'No detectado'}")
    else:
        # Si no se pudo resolver la IP, informa al usuario
        print("No se pudo resolver la IP; no se realizó ping.")

if __name__ == '__main__':
    main()