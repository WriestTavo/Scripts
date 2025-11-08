# Escáner de Puertos en Python 🛡️

Este proyecto es un **escáner de puertos simple** desarrollado en Python. Permite detectar puertos abiertos en una dirección IP o dominio mediante conexiones TCP.

---

## 🚀 Descripción General

El script `scan_ports.py` utiliza el módulo estándar `socket` para intentar conectarse a cada puerto dentro de un rango definido por el usuario. Si la conexión tiene éxito, se considera que el puerto está **abierto**.  
Los resultados se muestran en consola y se guardan en un archivo `.txt` con formato legible y una lista continua de puertos.

---

## ⚙️ Características

- Escaneo de puertos TCP mediante sockets sin librerías externas.  
- Permite definir un rango de puertos personalizado.  
- Muestra resultados en dos formatos: lista detallada y continua (`22,80,443,...`).  
- Guarda los resultados automáticamente en un archivo `puertos_abiertos_<ip>.txt`.  
- Compatible con Windows, Linux y macOS.  

---

## 🧩 Requisitos

- Python 3.6 o superior  
- No requiere instalación de librerías adicionales

---

## 🧠 Uso

1. Abre una terminal o consola.  
2. Navega a la carpeta que contiene `scan_ports.py`.  
3. Ejecuta el script con:

```bash
python3 scan_ports.py
```

4. Ingresa la IP o dominio a escanear.  
5. Especifica el rango de puertos (o presiona Enter para usar los valores por defecto `1` a `1024`).

Ejemplo:

```bash
Introduce una IP o dominio a escanear: 142.250.177.14
Puerto inicial [1]: 1
Puerto final [1024]: 200
```

Salida esperada:

```
🔓 Puerto abierto: 22
🔓 Puerto abierto: 80
🔓 Puerto abierto: 443

Puertos abiertos (continuos):
22,80,443
```

El archivo de salida se guardará como:

```
puertos_abiertos_142_250_177_14.txt
```

---

## 📁 Estructura del Proyecto

```
Escaneo Puertos/
├── scan_ports.py        # Script principal
└── README.md            # Documentación del proyecto
```

---

## 🧑‍💻 Autor

**Gustavo Soto**  


---

## ⚠️ Aviso Legal

Este script fue creado **con fines educativos**.

