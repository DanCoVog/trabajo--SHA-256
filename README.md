# Cifrado XOR con Verificación de Integridad

Este proyecto implementa un sistema básico de cifrado y descifrado de mensajes usando el algoritmo **XOR**, junto con verificación de integridad mediante **SHA-256**.

Fue desarrollado en Python como ejercicio práctico de criptografía aplicada.

---

## ¿Qué hace?

- **Cifra** un mensaje de texto usando una clave secreta (cifrado XOR byte a byte)
- **Genera un hash SHA-256** del mensaje original para poder verificar su integridad después
- **Descifra** el mensaje usando la misma clave
- **Detecta si el mensaje fue alterado** comparando el hash original con el hash del mensaje descifrado

---

## Requisitos

- Python 3.6 o superior
- No necesita instalar ninguna librería externa (`hashlib` ya viene incluido en Python)

---

## Cómo correrlo

```bash
python trabajo.py
```

O si usas el launcher de Python en Windows:

```bash
py trabajo.py
```

---

## Estructura del código

| Función | Descripción |
|---|---|
| `calcular_hash(texto)` | Devuelve el hash SHA-256 del texto |
| `cifrar_xor(texto, clave)` | Aplica cifrado XOR al texto con la clave dada |
| `validar(mensaje, clave)` | Verifica que el mensaje y la clave sean válidos |
| `cifrar_mensaje(mensaje, clave)` | Cifra el mensaje y retorna el hex y el hash original |
| `descifrar_mensaje(hex, clave, hash)` | Descifra y verifica si el mensaje fue modificado |

---

## Casos de prueba incluidos

### Caso 1 — Cifrado y descifrado normal
Se cifra el mensaje `"Hola mundo secreto"` con la clave `"clave123"` y se descifra correctamente. El hash debe coincidir.

### Caso 2 — Detección de alteración
Se cifra un mensaje y luego se modifica un byte del texto cifrado. Al descifrar, el hash no coincide (o no se puede decodificar), lo que indica que el mensaje fue manipulado.

### Caso 3 — Clave inválida
Se intenta cifrar con una clave menor a 4 caracteres. El programa lanza un error controlado.

---

## Ejemplo de salida

```
  CASO 1: cifrado y descifrado sin errores
Mensaje original : Hola mundo secreto
Clave usada      : clave123
Hash del mensaje : 1bfedc073e8a6d27...
Cifrado en hex   : 2b030d17455c475d...

Mensaje recuperado : Hola mundo secreto
Hash verificado    : 1bfedc073e8a6d27...
Estado : OK - el mensaje no fue alterado

  CASO 2: deteccion de mensaje alterado
Mensaje original : Transferencia: $1000
Hash original    : de4eb616b189edc6...

Hex modificado (ultimo byte cambiado): 2717061b...ff
Mensaje descifrado : [no decodificable]
Hash recalculado   :
Estado : FALLO - se detecto que el mensaje fue alterado

  CASO 3: clave demasiado corta
Error: La clave tiene que tener al menos 4 caracteres.
```

---

## Notas

- XOR es un cifrado simétrico: la misma función sirve para cifrar y descifrar
- SHA-256 garantiza que cualquier cambio en el mensaje, por pequeño que sea, produce un hash completamente diferente
- Este proyecto es con fines educativos; para uso en producción se recomienda AES o RSA