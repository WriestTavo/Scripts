# Script Básico de TTL en Python 🕒

Este es un **script sencillo en Python** que solicita una IP o URL y muestra el **TTL (Time To Live)** y el **tiempo de respuesta (ms)** obtenidos mediante un solo `ping`.

---

## 🚀 Descripción

El script `ttl.py` realiza los siguientes pasos:
1. Pide al usuario una dirección IP o URL.
2. Limpia la entrada para obtener solo el dominio o IP.
3. Resuelve la dirección IP (si es un dominio).
4. Ejecuta un solo comando `ping`.
5. Extrae y muestra en la terminal:
   - **IP resuelta**
   - **TTL**
   - **Tiempo de respuesta (ms)**

---

## ⚙️ Requisitos

- **Python 3** (cualquier versión moderna)
- No requiere librerías externas.
- Funciona tanto en **Windows**, **Linux** como **macOS**.

---

## 💻 Uso

1. Abre una terminal en la carpeta donde tengas el archivo `ttl.py`.
2. Ejecuta el siguiente comando:

   ```bash
   python3 ttl.py
   ```

3. Escribe una IP o URL cuando se te solicite.

Ejemplo:

```
Introduce IP o URL: google.com
Host: google.com
IP resuelta: 142.250.72.14
TTL: 114
Tiempo (ms): 22.4
```

---

## 🧠 Nota

- El script utiliza el comando `ping` del sistema operativo.
- En Linux y macOS usa `ping -c 1`.
- En Windows usa `ping -n 1`.

---

## 🧑‍💻 Autor

**Gustavo Soto**  
💻 Proyecto educativo de redes y ciberseguridad.

---

## ⚠️ Aviso Legal

Este script se distribuye **solo con fines educativos**. 
