# .................................................................................... #
# TRABAJO 3: FIRMAS DIGITALES CON RSA
# NOMBRE: LAURA ARBOLEDA GARCÍA
# FICHERO: SIGN.PY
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
Uso: python3 sign.py <skey.bin> <datafile> <signature.bin>
Este programa debe llamar a:
sign(skey_filename, data_filename, signature_filename)
"""

# .................................................................................... #
# FUNCIÓN PRINCIPAL:
# .................................................................................... #
def main():

    # sys.argv es una lista que contiene los argumentos que introduce el usuario
    # en la terminal al utilizar el programa
    # Es decir, cuando se hace uso del programa, el usuario introduce:
    # python3 sign.py <skey.bin> <datafile> <signature.bin>
    # Entonces:
    # sys.argv[0] es el nombre del programa (sign.py)
    # sys.argv[1] debería ser el nombre del fichero de clave secreta (<skey.bin>)
    # sys.argv[2] debería ser el nombre del fichero de datos a firmar (<datafile>)
    # sys.argv[3] debería ser el nombre del fichero donde se guarda la firma (<signature.bin>)
    # Por esto, la longitud de sys.argv debería ser igual a 4
    # Lo comprobamos:
    if len(sys.argv) != 4:
        # Escribimos por la terminal lo que debe escribir el usuario para que
        # sepa que le faltan argumentos
        print("Uso: python3 sign.py <skey.bin> <datafile> <signature.bin>")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)

    # Por otro lado, asociamos los nombres que el usuario da para los ficheros
    # a las variables skey_filename, data_filename y signature_filename:
    skey_filename = sys.argv[1]
    data_filename = sys.argv[2]
    signature_filename = sys.argv[3]

    # FUNCIÓN SIGN()
    # Ya podemos llamar a la función sign() del módulo rsa_signatures
    # como se especifica en las instrucciones, es decir,
    # sign(skey_filename, data_filename, signature_filename)
    # Para ello, usamos una estructura de try...except, para tener en cuenta
    # los errores que puedan producirse
    try:
        rsa_signatures.sign(skey_filename, data_filename, signature_filename)
        # Como la función sign() ya imprime un mensaje si el proceso ocurre
        # sin problemas, no hace falta que imprimamos aquí un mensaje

    except Exception as e:
        # Si ocurre algún error en rsa_signatures.sign, se imprime esto:
        print(f"Error al firmar el fichero: {e}")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)


# Para ejecutar el programa desde la terminal hacemos esto:
# Si __name__ es "__main__", como cuando hacemos python3 sign.py,
# se ejecuta la función main()
# Y si el archivo se importa desde otro programa, haciendo
# import sign, solo se importa pero no se ejecuta
if __name__ == "__main__":
    main()
