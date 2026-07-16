# .................................................................................... #
# TRABAJO 3: FIRMAS DIGITALES CON RSA
# NOMBRE: LAURA ARBOLEDA GARCÍA
# FICHERO: KEYGEN.PY
# .................................................................................... #

# .................................................................................... #
# IMPORTAMOS LOS MÓDULOS NECESARIOS
# .................................................................................... #
import sys
# Importamos nuestro módulo rsa_signatures para poder acceder a las funciones que
# hemos definido:
import rsa_signatures

# .................................................................................... #
# INSTRUCCIONES:
# .................................................................................... #
"""
Uso: python3 keygen.py <skey.bin> <pkey.bin>
Este programa debe llamar internamente a:
keygen(4096, skey_filename, pkey_filename)
donde skey_filename y pkey_filename son los nombres de fichero pasados como argumentos.
Debe generar claves válidas y escribirlas en los ficheros siguiendo el formato
binario indicado.
"""

# .................................................................................... #
# FUNCIÓN PRINCIPAL:
# .................................................................................... #
def main():

    # El módulo sys hace que podamos trabajar con lo que se introduce por la terminal
    # sys.argv es una lista que contiene los argumentos que introduce el usuario
    # en la terminal al utilizar el programa
    # Es decir, cuando se hace uso del programa, el usuario introduce:
    # python3 keygen.py <skey.bin> <pkey.bin>
    # Entonces:
    # sys.argv[0] es el nombre del programa (keygen.py)
    # sys.argv[1] debería ser el nombre del fichero de clave secreta (<skey.bin>)
    # sys.argv[2] debería ser el nombre del fichero de clave pública (<pkey.bin>)
    # Por esto, la longitud de sys.argv debería ser igual a 3
    # Lo comprobamos:
    if len(sys.argv) != 3:
        # Escribimos por la terminal lo que debe escribir el usuario para que
        # sepa que le faltan argumentos
        print("Uso: python3 keygen.py <skey.bin> <pkey.bin>")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)

    # Por otro lado, asociamos los nombres que el usuario da para los ficheros
    # a las variables skey_filename y pkey_filename:
    skey_filename = sys.argv[1]
    pkey_filename = sys.argv[2]

    # FUNCIÓN KEYGEN()
    # Ya podemos llamar a la función keygen() del módulo rsa_signatures
    # como se especifica en las instrucciones, es decir,
    # keygen(4096, skey_filename, pkey_filename)
    # Para ello, usamos una estructura de try...except, para tener en cuenta
    # los errores que puedan producirse
    try:
        rsa_signatures.keygen(4096, skey_filename, pkey_filename)
        # Como la función keygen() ya imprime un mensaje si el proceso ocurre
        # sin problemas, no hace falta que imprimamos aquí un mensaje

    except Exception as e:
        # Si ocurre algún error en rsa_signatures.keygen, se imprime esto:
        print(f"Error al generar las claves: {e}")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)


# Para ejecutar el programa desde la terminal hacemos esto:
# Si __name__ es "__main__", como cuando hacemos python3 keygen.py,
# se ejecuta la función main()
# Y si el archivo se importa desde otro programa, haciendo
# import keygen, solo se importa pero no se ejecuta
if __name__ == "__main__":
    main()
