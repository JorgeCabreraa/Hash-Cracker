# Hash-Cracker
A lightweight Python-based Hash Cracker featuring automatic algorithm detection (MD5, SHA-1, SHA-256) and real-time progress tracking with tqdm.

# HashCracker-Python 

Este es un proyecto educativo de **Cybersecurity** desarrollado en **Python** para realizar ataques de diccionario contra hashes comunes. La herramienta está diseñada para ser eficiente en el uso de memoria y proporciona una interfaz visual clara para el usuario.

##  Características

- **Detección Automática**: Identifica el algoritmo (MD5, SHA-1, SHA-256) basándose en la longitud del hash.
- **Eficiencia de Memoria**: Lee diccionarios línea por línea, permitiendo procesar archivos pesados (como RockYou.txt) sin agotar la RAM.
- **Barra de Progreso**: Integración con `tqdm` para visualizar el avance, porcentaje y tiempo estimado de finalización.
- **Manejo de Errores**: Incluye bloques `try-except` para gestionar archivos inexistentes o errores de codificación.

##  Requisitos

- Python 3.x
- Librería `tqdm`

Puedes instalar las dependencias con:
```bash
pip install tqdm
```

## Uso
1- Clona este repositorio:

```bash
git clone [https://github.com/JorgeCabreraa/Hash-Cracker.git](https://github.com/JorgeCabreraa/Hash-Cracker.git)
```
2- Ejecuta el script:
```bash
python hashcracker.py
```

3- Introduce el hash que deseas crackear y la ruta de tu diccionario.


->Ejemplo de Ejecución
```bash

--- Hash Cracker Pro ---
Introduce el hash a crackear: 882a1789c02506e768132057d8120b0b8c0c466487e35b7507119f944883ef03
Dirección del diccionario: passwords.txt
[*] Algoritmo detectado: SHA256

Buscando: 100%|██████████| 14344392/14344392 [00:12<00:00, 1152345.23 pass/s]

[!] ¡ÉXITO! La contraseña es: cybersecurity
```

!! Descargo de Responsabilidad !!
Este proyecto ha sido creado exclusivamente con fines educativos y de aprendizaje en ciberseguridad. No debe ser utilizado para actividades ilícitas. El autor no se hace responsable del mal uso de esta herramienta.

Próximas Mejoras
- Soporte para ataques con Sal (Salted hashes).
- Implementación de Multithreading para mejorar la velocidad.
- Soporte para algoritmos adicionales (SHA-512, bcrypt).






