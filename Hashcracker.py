import hashlib
from tqdm import tqdm
import os

def detectar_algoritmo(hash_str):
    """Detecta el algoritmo basado en la longitud del hash."""
    longitudes = {
        32: "md5",
        40: "sha1",
        64: "sha256"
    }
    # Retorna el nombre del algoritmo si coincide la longitud
    return longitudes.get(len(hash_str))

def crack_hash():
    print("Hash Cracker____")
    
    target_hash = input("Introduce el hash a crackear: ").strip().lower()
    dic_file = input("Dirección del diccionario: ").strip()

    # Detección automática del algoritmo
    algoritmo_nombre = detectar_algoritmo(target_hash)
    
    if not algoritmo_nombre:
        print("[!] Error: No se reconoce el formato del hash (MD5, SHA1 o SHA256).")
        return

    print(f"[*] Algoritmo detectado: {algoritmo_nombre.upper()}")

    if not os.path.exists(dic_file):
        print(f"[!] Error: El archivo '{dic_file}' no existe.")
        return

    encontrada = False

    try:
        # Contar líneas para la barra de progreso
        total_lineas = sum(1 for _ in open(dic_file, 'r', encoding='utf-8', errors='ignore'))

        with open(dic_file, 'r', encoding='utf-8', errors='ignore') as file:
            # Inicializar tqdm
            pbar = tqdm(file, total=total_lineas, desc="Buscando", unit=" pass")
            
            for line in pbar:
                password = line.strip()
                
                # Generar el hash dinámicamente según el algoritmo detectado
                h = hashlib.new(algoritmo_nombre)
                h.update(password.encode())
                hash_calculado = h.hexdigest()

                if hash_calculado == target_hash:
                    pbar.close() # Cerramos la barra antes de imprimir el resultado
                    print(f"\n\n[!] EXITO! La contraseña es: {password}")
                    encontrada = True
                    break
            
            if not encontrada:
                pbar.close()
                print("\n[-] No se encontró la contraseña en el diccionario.")

    except Exception as e:
        print(f"\n[!] Error durante la ejecución: {e}")

if __name__ == "__main__":
    crack_hash()
