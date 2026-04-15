import hashlib

def calcular_hash(texto):

    return hashlib.sha256(texto.encode("utf-8")).hexdigest()

def cifrar_xor(texto, clave):

    txt = texto.encode("utf-8")
    key = clave.encode("utf-8")
    resultado = bytes(b ^ key[i % len(key)] for i, b in enumerate(txt))
    return resultado

def validar(mensaje, clave):
    if not mensaje or not mensaje.strip():
        raise ValueError("El mensaje no puede ir vacío.")
    if not clave or len(clave) < 4:
        raise ValueError("La clave tiene que tener al menos 4 caracteres.")

def cifrar_mensaje(mensaje, clave):
    """
    Recibe un mensaje y una clave, y devuelve el mensaje cifrado
    junto con el hash del texto original (para verificar integridad despues).
    """
    validar(mensaje, clave)

    hash_orig = calcular_hash(mensaje)
    bytes_cifrados = cifrar_xor(mensaje, clave)
    hex_cifrado = bytes_cifrados.hex()

    return {
        "cifrado": hex_cifrado,
        "hash": hash_orig
    }

def descifrar_mensaje(hex_cifrado, clave, hash_original):
    """
    Descifra el mensaje y compara el hash para ver si alguien lo modifico.
    XOR tiene la propiedad de que aplicarlo dos veces te da el original.
    """
    if not hex_cifrado:
        raise ValueError("No hay mensaje cifrado.")
    if not clave or len(clave) < 4:
        raise ValueError("La clave tiene que tener al menos 4 caracteres.")

    bytes_cifrados = bytes.fromhex(hex_cifrado)
    try:
        mensaje_rec = cifrar_xor(bytes_cifrados.decode("latin-1"), clave).decode("utf-8")
        hash_rec = calcular_hash(mensaje_rec)
        ok = hash_rec == hash_original
    except UnicodeDecodeError:

        mensaje_rec = "[no decodificable]"
        hash_rec = ""
        ok = False

    return {
        "mensaje": mensaje_rec,
        "hash_recalculado": hash_rec,
        "integridad_ok": ok
    }

def caso_normal():
    print("  CASO 1: cifrado y descifrado sin errores")

    msg = "Hola mundo secreto"
    clave = "clave123"

    enc = cifrar_mensaje(msg, clave)
    print(f"Mensaje original : {msg}")
    print(f"Clave usada      : {clave}")
    print(f"Hash del mensaje : {enc['hash']}")
    print(f"Cifrado en hex   : {enc['cifrado']}")

    dec = descifrar_mensaje(enc["cifrado"], clave, enc["hash"])
    print(f"\nMensaje recuperado : {dec['mensaje']}")
    print(f"Hash verificado    : {dec['hash_recalculado']}")

    if dec["integridad_ok"]:
        print("Estado : OK - el mensaje no fue alterado")
    else:
        print("Estado : FALLO - algo cambio en el mensaje")

def caso_alteracion():
    print("  CASO 2: deteccion de mensaje alterado")

    msg = "Transferencia: $1000"
    clave = "segura99"

    enc = cifrar_mensaje(msg, clave)
    print(f"Mensaje original : {msg}")
    print(f"Hash original    : {enc['hash']}")

    hex_mod = enc["cifrado"][:-2] + "ff"
    print(f"\nHex modificado (ultimo byte cambiado): {hex_mod}")

    dec = descifrar_mensaje(hex_mod, clave, enc["hash"])
    print(f"Mensaje descifrado : {dec['mensaje']}")
    print(f"Hash recalculado   : {dec['hash_recalculado']}")

    if dec["integridad_ok"]:
        print("Estado : OK")
    else:
        print("Estado : FALLO - se detecto que el mensaje fue alterado")

def caso_clave_invalida():
    print("  CASO 3: clave demasiado corta")
    try:
        cifrar_mensaje("Mensaje de prueba", "ab")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    caso_normal()
    caso_alteracion()
    caso_clave_invalida()