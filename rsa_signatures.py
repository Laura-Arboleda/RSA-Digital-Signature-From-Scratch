# .................................................................................... #
# TRABAJO 3: FIRMAS DIGITALES CON RSA
# NOMBRE: LAURA ARBOLEDA GARCÍA
# FICHERO: RSA_SIGNATURES.PY
# .................................................................................... #

# .................................................................................... #
# IMPORTAMOS LOS MÓDULOS NECESARIOS
# .................................................................................... #
import secrets
import random
import hashlib
import os

# .................................................................................... #
# FUNCIONES AUXILIARES DE CONVERSIÓN: int <-> bytes
# .................................................................................... #
# INT_TO_BYTES()
"""
int_to_bytes convierte enteros a bytes de longitud fija, en big-endian
"""
def int_to_bytes(x: int, length: int) -> bytes:
    """
    Con esta función convertimos un número entero x a una secuencia de bytes

    - length en el número de bytes que debe ocupar la secuencia, rellena con
      ceros a la izquierda si hace falta si el resultado fuese más pequeño
      para que el ordenador no tenga programas al leer
    - byteorder='big' es para que se haga en formato big-endian, es decir,
      que el byte más importante se escribe primero, ordenándose así de
      isquierda a derecha según importancia

    Para hacer esto, usamos to_bytes(), que es una función nativa de Python
    Como argumentos, introducimos length y byteorder='big', para imponer el
    formato big-endian
    Aplicamos esta función a x evidentemente
    """
    return x.to_bytes(length, byteorder='big')


# BYTES_TO_INT()
"""
bytes_to_int convierte bytes a enteros de longitud fija, en big-endian
"""
def bytes_to_int(b: bytes) -> int:
    """
    Con esta función convertimos una secuencia de bytes b a un número entero
    Para ello, utilizamos la función from_bytes(), que es nativa de Python
    Al hacer int.from_bytes(b, byteorder='big'), estamos construyendo un número
    entero a partir de la secuencia de bytes b y en formato big-endian al imponer
    byteorder='big'
    """
    return int.from_bytes(b, byteorder='big')


# .................................................................................... #
# FUNCIONES AUXILIARES PARA GENERAR PRIMOS (MILLER-RABIN)
# .................................................................................... #
# TEST DE PRIMALIDAD DE MILLER-RABIN
"""
Con este test vamos a poder verificar si el entero n es primo, siendo n un número
muy grandes, pues esta función se basa en el test de Miller-Rabin, que vimos en
clase
"""
def miller_rabin(n: int, k: int = 40) -> bool:
    """
    - n es el número entero que queremos comprobar si es primo
    - k es el número de veces que se repite la prueba para asegurarse de que
      el número es primo. Claro está que cuanto más alto se a este número,
      más probable es que el test no se equivoque.
      Buscando información sobre este test y cómo implementarlo en Python al
      realizar este proyecto, he encontrado que k = 40 es una opción adecuada
      para este parámetro, porque con 40 repeticiones la probabilidad de acierto
      es de prácticamente el 100%
    La función devuelve un bool como resultado: TRUE si n es primo y FALSE
    si es compuesto
    """
    # Casos básicos:
    # 2 y 3 son primos
    if n == 2 or n == 3:
        return True
    # los números pares (a excepción del 2) o menores que 2 no son primos
    if n % 2 == 0 or n < 2:
        return False

    # Aquí empieza el test como tal:
    """
    Explicación: 
    Como bien sabemos los números que al elevarlos al cuadrado dan 1 son
    +1 y -1. Esta propiedad matemática se mantiene en aritmética modular, si
    el módulo n es primo.
    Sin embargo, si n es un impar compuesto, aparecen números distintos de +-1 que 
    al cuadrado resultan también en 1. Por tanto, nuestro objetivo es ver si
    aparecen estos números distintos de +-1, para asegurar que n es compuesto.
    Por ello, haremos 40 repeticiones de esta prueba, y si para cuando lleguemos 
    a finalizar la iteración número 40, no hemos detectado que n sea compuesto, 
    podremos asegurar que n es primo.
    Ahora bien, lo primero que necesitamos hacer es escribir n-1 como 2^r * d
    ¿ Para qué hacemos esto ?
    Porque queremos desmontar el número para poder ir elevando al cuadrado en 
    cada iteración (es decir, haremos d, 2d, 4d...), y así, si en algún momento
    encontramos un número distinto de +-1 cuyo cuadrado de 1, podemos detener la 
    función asegurando que el número NO es primo.
    """
    # Escribimos n-1 como 2^r * d
    r = 0  # Con r contamos el número de doses que componen n-1
    d = n - 1
    while d % 2 == 0:  # Mientras d sea mútiplo de 2
        r += 1  # Le sumamos 1 a la r
        d //= 2  # Y dividimos d entre 2 hasta conseguir que d no sea par

    # Ahora llevamos a cabo las k repeticiones
    for _ in range(k):
        """
        Ahora cogemos un número al azar 'a' entre 2 y n-2
        Para ello usamos random.randrange(2, n - 1), que cumple exactamente lo 
        que queremos pues excluye el número del final, es decir, el n-1. Cogiendo
        solo hasta el n-2.
        Evitamos el 1 porque al elevarlo siempre da 1
        Por esto mismo, evitamos al n-1 porque es -1 en módulo n
        """
        a = random.randrange(2, n - 1)

        """
        Ahora queremos elevar 'a' a d en módulo n, porque por la descomposición
        que hicimos antes de n-1, esto será como ir elevando al cuadrado en cada
        iteración (con iteración me refiero al bucle que viene más adelante, recordemos 
        que el bucle que va hasta k solo son las repeticiones de la prueba). 
        Con lo que podremos ver si obtenemos un número distinto de +-1
        cuyo cuadrado sea 1
        Como vimos en clase, usamos pow(a,d,n) para realizar esta operación
        """
        # Calculamos x = a^d mod n
        x = pow(a, d, n)

        # Si x es +-1 (recordemos que n-1 es -1 en módulo n), continuamos con las
        # iteraciones pues, en principio, n parece primo
        if x == 1 or x == n - 1:
            continue

        # Aquí es donde iremos elevanto x al cuadrado en módulo n
        # Hacemos r-1 iteraciones para llegar a a^(2^(r-1)*d), ya que ya habíamos
        # hecho antes a^(2^(0)*d), por lo que nos quedaría r-1 elevaciones al
        # cuadrado
        for _ in range(r - 1):
            x = pow(x, 2, n)
            # Al llegar al n-1 salimos del bucle interno, pues en esta
            # k-iteración, parece ser que n no es compuesto
            if x == n - 1:
                break
        # Este else sirve para identificar los números compuestos
        # Ya que si x no llega a ser -1, o lo que es lo mismo, n-1 (con lo que se
        # ejecutaría el break anterior), significa que en algún punto ha aparecido
        # un número distinto de +-1 que ha resultado en 1 al elevarlo al cuadrado
        # Esto significa que el número n es compuesto, por lo que devolvemos False
        else:
            return False

    # Si pasan las k repeticiones y no se ha probado que sea compuesto,
    # podemos asegurar que n es primo
    return True


# FUNCIÓN PARA GENERAR PRIMOS
"""
Esta función sirve para generar primos de un cierto tamaño en bits mediante 
Miller–Rabin.
"""
def generar_primos(n_bits: int) -> int:
    """
    Usando generar_primos() conseguimos un número primo de tamaño n_bits,
    pudiendo así elegir dicho tamaño, al ser n_bits un argumento de la
    función
    Con while True, llevamos a cabo un bucle que no se detendrá hasta
    encontrar un número primo de tamaño n_bits, que será el que devuelva
    esta función, deteniendo así el bucle
    """
    while True:
        """
        Primero generamos un número aleatorio de tamaño n_bits.
        Para ello, utilizamos secrets.randbits() por que el módulo 
        secrets es más seguro criptográficamente que el módulo random, 
        ya que es impredecible porque no usa fórmulas matemáticas para
        generar los números, como lo hace el módulo random.
        Hay que tener en cuenta que utilizaremos esta función para generar
        claves. Debemos asegurarnos de que no sean predecibles por una persona
        externa como puede ser un hacker.
        """
        num = secrets.randbits(n_bits)

        """
        Ahora bien, necesitamos que el número sea impar (porque si es par
        ya queda completamente descartado como primo), por lo que forzamos
        que el último bit sea 1 en vez de 0.
        Además, para asegurar que el número es grande, forzamos también
        que el primer bit sea 1 en vez de 0.
        Porque sino podría ocurrir, por ejemplo, que para n_bits = 4, nos diera
        0003, que es un número muy pequeño, teniendo en cuenta que queremos 
        números muy grandes.
        """
        mask_msb = 1 << (n_bits - 1)
        # Esto desplaza un 1 (n_bits - 1) posiciones a hacia la izquierda
        # Colocando así un 1 en el primer bit
        num = num | mask_msb | 1
        # Con el operador |, que es el 'OR' a nivel bits, conseguimos que,
        # de no haberlo ya, se incluya un 1 en los bits inicial y final

        # Finalmente, vemos si el número es primo usando la función auxiliar
        # miller_rabin(), que definimos antes.
        # Si miller_rabin(num) == True -> Nos devuelve el número y finaliza el bucle
        # En caso contrario, se inicia una nueva iterada
        if miller_rabin(num):
            return num


# .................................................................................... #
# FUNCIONES AUXILIARES (GCD & INVERSO MODULAR)
# .................................................................................... #
"""
Vamos a definir la función del máximo común divisor (gcd)
y otra para calcular el inverso modular de un número para un módulo determinado
Las necesitaremos más adelante en el código
"""
# GCD()
def gcd(a: int, b: int) -> int:
    """
    Calculamos gcd(a,b) usando el algoritmo de Euclides
    Usamos while b, porque cuando b sea igual a 0, se considerará como un False y
    se detendrá el bucle
    """
    while b:
        # a toma el valor de b convirtiéndose en en el divisor
        # b toma el valor del resto de a entre b
        # Estas dos acciones se ejecutan simultáneamente
        # De tal forma, sigue el mismo proceso que el algoritmo de Euclides
        # porque en la iteración final, a toma el valor del resto previo al
        # resto nulo, y cuando b = 0, pues es dicho resto nulo, se devuelve a
        a, b = b, a % b
    return a


# INVMOD()
def invmod(a: int, m: int) -> int:
    """
    Esta función calcula el inverso modular de a módulo m.
    Es decir, busca d tal que a*d(mod m) = 1.
    Para ello, utilizamos simplemente la función pow() con exponente -1
    """
    return pow(a, -1, m)


# .................................................................................... #
# FUNCIONES AUXILIARES DE LECTURA Y ESCRITURA (FORMATOS BINARIOS)
# .................................................................................... #
"""
Estas funciones auxiliares sirven para leer y escribir las claves y firmas según 
los formatos binarios especificados.
"""
# escribir_clave_publica()
def escribir_clave_publica(filename: str, n: int, e: int) -> None:
    """
    Esta función guarda la clave pública (n,e) siguiendo el formato que se especifica
    en las instrucciones de la práctica:
    - Cabecera "pkey" (4 bytes)
    - n (512 bytes), en big-endian
    - e (512 bytes), en big-endian
    Total: El fichero pkey.bin tendrá un tamaño total de 1028 bytes

    Usamos la estructura with...as para que el archivo se maneje de forma segura y se
    cierre automáticamente, incluso si se produciese un error durante el proceso.
    Con el as f asignamos el archivo abierto a una variable temporal llamada f, de
    file. Por ello, para referirnos luego al archivo, usaremos simplemente f.
    Con open(filename, 'wb'), abrimos el archivo para escribir (w) en modo
    binario (b), por eso debemos añadir el 'wb'.
    """
    with open(filename, 'wb') as f:
        # Para escribir la cabecera:
        f.write(b'pkey')
        # Se especifica que el archivo debe empezar con la cadena ASCII "pkey"
        # La b antes de 'pkey' indica que es una secuencia de bytes ocupando
        # los primeros 4 bytes de del archivo, porque tenemos que escribir en
        # binario

        # Ahora transformamos los enteros n y e en bytes de longitud 512 bytes
        # Para ello, utilizamos la función auxiliar int_to_bytes()
        # Y ya podemos escribirlos en el archivo en formato binario
        f.write(int_to_bytes(n, 512))
        f.write(int_to_bytes(e, 512))


# leer_clave_publica()
def leer_clave_publica(filename: str) -> tuple:
    """
    Esta función lee la clave pública del archivo que introduzcamos y devuelve (n,e).
    A diferencia de en la función anterior, aquí al abrir el archivo, ponemos 'rb'
    en lugar de 'wb' porque vamos a leer (read) en formato binario, en vez de a
    escribir.
    """
    with open(filename, 'rb') as f:
        content = f.read()  # Leemos el archivo y lo guardamos en content (contenido)

    # Comprobamos la cabecera
    # Si no es exactamente un archivo con el formato de estrictura estricto que
    # programamos antes, nos da error
    # Para que no lea un archivo cualquiera, debemos atenernos a la rigidez de las
    # instrucciones de la práctica
    if content[0:4] != b'pkey':
        # Usamos raise ValueError() para lanzar el error
        raise ValueError("Error: El fichero no es una clave pública válida")

    # Verificamos también que el tamaño del archivo sea el correcto:
    expected_size = 1028  # Se espera que el tamaño sea de 1028 bytes
    # Utilizamos os.path.getsize() para saber el verdadero tamaño del archivo
    true_size = os.path.getsize(filename)
    if true_size != expected_size:
        raise ValueError("Error: El fichero de clave pública tiene tamaño incorrecto")

    # Ahora tomamos los valores de n y e de content
    # Utilizaremos la función auxiliar bytes_to_int() para transformarlos de bytes a
    # enteros.
    # n se encuentra en 4-515, por eso tomamos la secuencia [4:516], porque en Python
    # se excluye el 516
    n = bytes_to_int(content[4:516])
    # Análogo para e, que se encuentra en 516-1027
    e = bytes_to_int(content[516:1028])

    # Devolvemos la tupla (n,e)
    return n, e


# escribir_clave_privada()
def escribir_clave_privada(filename: str, p: int, q: int, n: int, e: int, d: int) -> None:
    """
    Esta función guarda la clave privada (p,q,n,e,d) siguiendo el formato específico
    de la práctica:
    - Cabecera "skey" (4 bytes)
    - p (256 bytes), q (256 bytes), números primos en big-endian
    - n (512 bytes), e (512 bytes), d (512 bytes), números enteros en big-endian
    Total: El fichero skey.bin tendrá un tamaño total de 2052 bytes

    Usamos exactamente la misma estructura que para la función escribir_clave_publica(),
    pero adaptando los bytes de cada variable, y escribiendo la cabecera 'skey'.
    Recordamos utilizar la función int_to_bytes() para convertir los enteros en bytes.
    """
    with open(filename, 'wb') as f:
        f.write(b'skey')
        f.write(int_to_bytes(p, 256))
        f.write(int_to_bytes(q, 256))
        f.write(int_to_bytes(n, 512))
        f.write(int_to_bytes(e, 512))
        f.write(int_to_bytes(d, 512))


# leer_clave_privada()
def leer_clave_privada(filename: str) -> tuple:
    """
    Esta función lee la clave privada. Para firmar solo necesitamos (n,d),
    aunque el fichero tenga más datos. Por tanto, la función solo devuelve
    la tupla (n,d).
    Para ello, sigue la misma estructura que la función leer_clave_publica().
    """
    with open(filename, 'rb') as f:
        content = f.read()

    # Verificamos la cabecera del archivo
    if content[0:4] != b'skey':
        raise ValueError("Error: El fichero no es una clave privada válida")

    # Verificamos también que el tamaño del archivo sea el correcto:
    expected_size = 2052  # Se espera que el tamaño sea de 2052 bytes
    # Utilizamos os.path.getsize() para saber el verdadero tamaño del archivo
    true_size = os.path.getsize(filename)
    if true_size != expected_size:
        raise ValueError("Error: El fichero de clave privada tiene tamaño incorrecto")

    # Saltamos p y q porque solo necesitamos n y d
    # Y, como ya sabemos, debemos usar bytes_to_int(), para convertir n,d a enteros

    # n está en 516-1027
    n = bytes_to_int(content[516:1028])

    # d está en 1540-2051
    d = bytes_to_int(content[1540:2052])

    # Devolvemos (n,d)
    return n, d


# escribir_firma()
def escribir_firma(filename: str, s: int) -> None:
    """
    Esta función guarda la firma digital (s), siguiendo las instrucciones de
    la práctica:
    - Cabecera "sign" (4 bytes)
    - s (512 bytes), en big-endian
    Total: El fichero signature.bin tendrá tamaño total de 516 bytes.

    Usamos exactamente la misma estructura que para la función escribir_clave_publica(),
    pero adaptando los bytes de cada variable, y escribiendo la cabecera 'sign'.
    Recordamos utilizar la función int_to_bytes() para convertir los enteros en bytes.
    """
    with open(filename, 'wb') as f:
        f.write(b'sign')
        f.write(int_to_bytes(s, 512))


# leer_firma()
def leer_firma(filename: str) -> int:
    """
    Esta función lee la firma digital y devuelve el entero s.
    Para ello, sigue la misma estructura que la función leer_clave_publica().
    """
    with open(filename, 'rb') as f:
        content = f.read()

    # Verificamos la cabecera del archivo
    if content[0:4] != b'sign':
        raise ValueError("Error: El fichero no es una firma válida")

    # Verificamos también que el tamaño del archivo sea el correcto:
    expected_size = 516  # Se espera que el tamaño sea de 516 bytes
    # Utilizamos os.path.getsize() para saber el verdadero tamaño del archivo
    true_size = os.path.getsize(filename)
    if true_size != expected_size:
        raise ValueError("Error: El fichero de firma tiene tamaño incorrecto")

    # s está en 4-515
    s = bytes_to_int(content[4:516])
    # Devolvemos s
    return s


# .................................................................................... #
# FUNCIÓN AUXILIAR PARA CALCULAR SHA-256
# .................................................................................... #
"""
Con esta función leemos el contenido binario de un fichero 
y calculamos su hash SHA-256 (32 bytes).
Para ello, recurrimos al módulo hashlib.
"""
def calcular_sha256(filename: str) -> bytes:
    # Primero leemos el archivo
    with open(filename, 'rb') as f:
        content = f.read()

    # Usamos la función de hashlib hashlib.sha256().digest()
    # hashlib.sha256().digest() calcula el hash y devuelve los 32 bytes
    # En concreto, con digest() nos devuelve el hash en bytes
    # Y sha256() devuelve el hash
    return hashlib.sha256(content).digest()


# .................................................................................... #
# FUNCIÓN PRINCIPAL: KEYGEN
# .................................................................................... #
"""
keygen genera un par de claves RSA (secreta y pública) con un módulo de
exactamente n_bits bits (en nuestra práctica, siempre n_bits = 4096) y las guarda
en los ficheros binarios skey_filename y pkey_filename, cumpliendo estrictamente
los formatos definidos en la Sección 5.
"""
def keygen(n_bits: int, skey_filename: str, pkey_filename: str) -> None:
    print("Generando claves RSA (secreta y pública)")

    # Nuestro objetivo es calcular (p,q,n,e,d) y guardar estos valores
    # en los ficheros binarios skey_filename y pkey_filename

    # Establecemos el tamaño de cada uno de los primos (tam_primo):
    tam_primo = n_bits // 2  # En nuestra práctica, será 2048 bits
    # Y como en keygen.py debemos poner n_bits = 4096 como dicen las
    # instrucciones, pues con esta línea establecemos que p y q
    # tienen como tamaño la mitad

    # Generamos los primos p y q, utilizando la función auxiliar generar_primos()
    p = generar_primos(tam_primo)
    q = generar_primos(tam_primo)
    # Si da la casualidad de que salen dos primos iguales, mantenemos p y
    # volvemos a aplicar generar_primos() para conseguir q hasta que son distintos
    while p == q:
        q = generar_primos(tam_primo)

    # Ahora calculamos n = p * q
    # y phi de Euler de n que, como p y q son primos,
    # es igual a (p - 1) * (q - 1)
    n = p * q
    phi_n = (p - 1) * (q - 1)

    # Ahora calculamos e y d
    # En clase vimos que e es un número 'aleatorio' entre 1 y phi_n
    # tal que gcd(e, phi_n) = 1
    # Por tanto, para conseguir e, primero, recurrimos a secrets.randbits(n_bits)
    # Hacemos while True, para que el bucle no pare hasta encontrar un e que cumpla
    # las condiciones que queremos
    while True:
        e = secrets.randbits(n_bits)
        # Debemos descartar:
        # - los e mayores o iguales que phi_n por definición de e
        # - los pares porque, por definición, phi_n es par, y se debe verificar
        #   que e y phi_n son coprimos
        # - los e menores que 3, porque e < 1 y tampoco puede ser par por lo anterior
        if e < 3 or e >= phi_n or e % 2 == 0:
            continue
            # Con continue saltamos directamente a la siguiente iteración, generando
            # un nuevo valor para e
        # Por el contrario, si se verifican las condiciones:
        if gcd(e, phi_n) == 1:
            break
            # Usamos break para salir del bucle y ya tendríamos e

    # En cuanto a d
    # En clase vimos que d = e^(-1) (mod phi_n)
    # Basta usar las función auxiliar invmod() que definimos al principio
    d = invmod(e, phi_n)

    # Ahora que tenemos (p,q,n,e,d), guardamos estos valores en
    # los ficheros binarios skey_filename y pkey_filename, cumpliendo estrictamente
    # los formatos definidos en la Sección 5.
    # Para ello, utilizamos las funciones:
    # escribir_clave_publica()
    # escribir_clave_privada()
    # Los formatos/tamaños en bytes ya los establecimos en dichas funciones
    escribir_clave_publica(pkey_filename, n, e)
    escribir_clave_privada(skey_filename, p, q, n, e, d)

    # Avisamos por la terminal de que ya hemos generado y guardado las claves:
    print("Claves RSA (secreta y pública) generadas y guardadas correctamente")


# .................................................................................... #
# FUNCIÓN PRINCIPAL: SIGN
# .................................................................................... #
"""
sign sirve para leer la clave secreta desde skey_filename, firmar el contenido binario
del fichero data_filename y escribir la firma en signature_filename, usando el
esquema de firma descrito en la Sección 7.
"""
def sign(skey_filename: str, data_filename: str, signature_filename: str) -> None:
    # Primero leemos la clave secreta desde skey_filename
    # Usamos la función auxiliar leer_clave_privada()
    # Como para firmar solo necesitamos (n,d), eso es lo que se lee de skey_filename
    # Usamos la estructura try...except, por si ocurre el error de la cabecera
    # o el de tamaño incorrecto al usar leer_clave_privada()
    try:
        n, d = leer_clave_privada(skey_filename)  # Si no hay errores conseguimos (n,d)
    except ValueError as e:
        print(f"Error al leer clave privada: {e}")
        raise

    # Ahora leemos el fichero <datafile> en modo binario
    # y calculamos su hash SHA-256
    # Usamos la función auxiliar calcular_sha256() que creamos antes, en que se
    # lee el archivo data_filename en binario y se calcula su hash, devolviendo
    # un digest de 32 bytes
    # Denotamos el hash como data_hash
    data_hash = calcular_sha256(data_filename)

    # Construimos un bloque de 512 bytes (4096 bits) que será el mensaje a firmar.
    # Este bloque se denotará por P y se definirá como:
    # Tomar el prefijo ASCII RSASIG (6 bytes).
    # Añadir a continuación una secuencia de ceros de longitud 512 − 6 − 32 = 474 bytes.
    # Añadir al final los 32 bytes del hash SHA-256 del fichero.
    # Es decir, P = RSASIG ∥ 00...00 ∥ SHA-256(data)

    # Cabecera: prefijo ASCII RSASIG (6 bytes):
    cabecera = b'RSASIG'  # Con b'', lo escribimos en bytes
    # Secuencia de ceros (474 bytes):
    ceros = bytes(474)  # Con esto creamos una secuencia de ceros de 474 bytes
    # P = RSASIG ∥ 00...00 ∥ SHA-256(data):
    bloque_p = cabecera + ceros + data_hash
    # Denoto P como bloque_p

    # Ahora debemos comprobar la longitud de bloque_p
    # En las instrucciones pone que el bloque P debe ser de longitud de 512 bytes
    if len(bloque_p) != 512:  # Si no cumple con la longitud especificada...
        # ...devuelve un error utilizando raise Exception()
        raise Exception("Error: El bloque de padding no tiene 512 bytes")

    # Interpretar P como un entero no negativo m en big-endian (0 ≤ m < 24096)
    # Esto es simplemente convertir bloque_p de bytes a entero en big-endian
    # Para esto ya tenemos la función bytes_to_int()
    # Lo de que m sea no negativo ya lo hace python por defecto al utilizar from_bytes()
    # en bytes_to_int(), y también como la cabecera empieza en 'R', el primer bit
    # es 0, que significa positivo
    m = bytes_to_int(bloque_p)

    # Calculamos la firma como
    # s ≡ m^d (mod n)
    # Para ello, usamos pow()
    s = pow(m, d, n)

    # Convertir s a una secuencia de exactamente 512 bytes en big-endian, rellenando con
    # ceros a la izquierda si es necesario.
    # Construir el fichero de firma <signature.bin> con la cabecera "sign" y los 512
    # bytes de s según la sección anterior.
    # Estas dos cosas ya las hace la función auxiliar escribir_firma(), pues las tuvimos
    # en cuenta al construir dicha función
    escribir_firma(signature_filename, s)

    # Finalmente, hacemos un print para que el usuario separ que ya se ha firmado
    # correctamente
    print(f"Fichero {data_filename} firmado. Firma guardada en {signature_filename}.")


# .................................................................................... #
# FUNCIÓN PRINCIPAL: VERIFY
# .................................................................................... #
"""
verify debe leer la clave pública desde pkey_filename, la firma desde signature_filename
y el fichero de datos desde data_filename, verificar la firma según la Sección 7 y
devolver True si la firma es válida y False en caso contrario.
"""
def verify(pkey_filename: str, data_filename: str, signature_filename: str) -> bool:
    # Primero leemos la clave pública (n,e) de pkey_filename
    # Para ello, hacemos como en la función anterior para obtener (n,d)
    # Utilizamos la función auxiliar leer_clave_publica(), siguiendo una estructura
    # general de try...except, por si se da un error al leer la clave pública
    # Este error puede ser de tamaño del archivo pkey_filename o por una cabecera
    # incorrecta, como ya vimos y especificamos en la función auxiliar
    try:
        n, e = leer_clave_publica(pkey_filename)
        # Si no se da ningún error, ya conseguiríamos (n,e)
    except ValueError as er:
        print(f"Error al leer clave pública: {er}")
        return False  # Si no podemos leer la clave, la verificación resulta en False

    # Ahora leemos la firma (s)
    # Para ello, aplicamos la función auxiliar leer_firma() al archivo signature_filename,
    # que es donde guardamos la firma
    # Seguimos la misma estructura que en el caso anterior, para evitar errores
    try:
        s = leer_firma(signature_filename)
        # Si no se da ningún error, ya conseguiríamos (s)
    except ValueError as er:
        print(f"Error al leer la firma: {er}")
        return False  # Si no podemos leer la firma, la verificación resulta en False

    # Ahora leemos el fichero de datos <datafile> y calcular su hash SHA-256 (32 bytes)
    # Para ello, siguiendo la misma estructura que en los casos anteriores, para
    # tener en cuenta los errores, utilizamos la función auxiliar calcular_sha256()
    # En esta, se lee el archivo data_filename en binario y se calcula su hash, devolviendo
    # un digest de 32 bytes
    # Denotamos el hash como es_hash
    try:
        es_hash = calcular_sha256(data_filename)
        # Si no se da ningún error, ya conseguiríamos es_hash
    except Exception as er:
        # Aunque no definiésemos errores específicos en la función calcular_sha256(), como en las
        # otras, el open() que tiene podría dar un error por ejemplo, y con este except, nos
        # aseguramos de tener en cuenta esta clase de errores
        print(f"Error al leer el fichero de datos: {er}")
        return False  # Si no podemos leer el fichero de datos, la verificación resulta en False

    # Ya podemos calcular v ≡ s^e (mod n)
    # Utilizamos pow()
    v = pow(s, e, n)

    # Convertimos v a 512 bytes en big-endian
    # Para ello, basta con usar la función auxiliar int_to_bytes(), que definimos al principio
    # Así obtenemos bloque
    bloque = int_to_bytes(v, 512)

    # Ahora bien, debemos verificar que bloque tienen exactamente el formato descrito para P:
    #  - Los primeros 6 bytes son la cadena ASCII RSASIG.
    #  - Los siguientes 474 bytes son todos cero.
    #  - Los últimos 32 bytes coinciden exactamente con el hash SHA-256 del fichero
    #    de datos.
    # Vamos a comprobar estas condiciones una por una:

    # 1. Los primeros 6 bytes son la cadena ASCII RSASIG:
    cab_bloque = bloque[0:6]
    if cab_bloque != b'RSASIG':
        # Si la cabecera del bloque no es exactamente 'RSASIG' en bytes,
        # no es una firma válida y, por tanto, debemos devolver False
        return False

    # 2. Los siguientes 474 bytes son todos cero:
    # Es decir, debe haber ceros desde la posición 6 hasta la 479 = 5 + 474
    ceros_bloque = bloque[6:480]
    # Usamos any() para simplificar el código
    # Con any(b != 0 for b in ceros_bloque), recorremos todos los elementos de ceros_bloque
    # y si alguno es distinto de 0 devolvemos False porque no se cumple la estructura
    if any(b != 0 for b in ceros_bloque):
        return False

    # 3. Los últimos 32 bytes coinciden exactamente con el hash SHA-256 del fichero de datos:
    # Es decir, el hash debe estar desde la posición 480 hasta la 511 = 479 + 32
    hash_bloque = bloque[480:512]
    # Si hash_bloque es justo es_hash, podemos concluir que se verifican todas
    # las comprobaciones
    if hash_bloque == es_hash:
        # Si todas estas comprobaciones se cumplen, la función verify devuelve True
        return True  # Firma válida
    else:
        # Si hash_bloque y es_hash son distintos, se devuelve False porque no se
        # cumple el formato esperado
        return False
