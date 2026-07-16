# .................................................................................... #
# TRABAJO 3: FIRMAS DIGITALES CON RSA
# NOMBRE: LAURA ARBOLEDA GARCÍA
# FICHERO: VERIFY.PY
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
Uso: python3 verify.py <pkey.bin> <datafile> <signature.bin>
Este programa debe llamar a:
ok = verify(pkey_filename, data_filename, signature_filename)
y, según el valor de ok, imprimir un mensaje claro por pantalla (por ejemplo, .OK" si la
firma es válida y .ERROR" si no lo es) y devolver un código de salida apropiado (0 si la
verificación es correcta, distinto de 0 si no).
"""

# .................................................................................... #
# FUNCIÓN PRINCIPAL:
# .................................................................................... #
def main():

    # sys.argv es una lista que contiene los argumentos que introduce el usuario
    # en la terminal al utilizar el programa
    # Es decir, cuando se hace uso del programa, el usuario introduce:
    #  python3 verify.py <pkey.bin> <datafile> <signature.bin>
    # Entonces:
    # sys.argv[0] es el nombre del programa (verify.py)
    # sys.argv[1] debería ser el nombre del fichero de clave pública (pkey.bin>)
    # sys.argv[2] debería ser el nombre del fichero de datos (<datafile>)
    # sys.argv[3] debería ser el nombre del fichero de firma (<signature.bin>)
    # Por esto, la longitud de sys.argv debería ser igual a 4
    # Lo comprobamos:
    if len(sys.argv) != 4:
        # Escribimos por la terminal lo que debe escribir el usuario para que
        # sepa que le faltan argumentos
        print("Uso: python3 verify.py <pkey.bin> <datafile> <signature.bin>")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)

    # Por otro lado, asociamos los nombres que el usuario da para los ficheros
    # a las variables pkey_filename, data_filename y signature_filename:
    pkey_filename = sys.argv[1]
    data_filename = sys.argv[2]
    signature_filename = sys.argv[3]

    # FUNCIÓN VERIFY()
    # Ya podemos llamar a la función verify() del módulo rsa_signatures
    # como se especifica en las instrucciones, es decir,
    # ok = verify(pkey_filename, data_filename, signature_filename)
    # Para ello, usamos una estructura de try...except, para tener en cuenta
    # los errores que puedan producirse
    # Esta función devuelve un booleano (True o False)
    try:
        ok = rsa_signatures.verify(pkey_filename, data_filename, signature_filename)

        # Según el valor de ok, imprimimos un mensaje claro por pantalla
        # y devolvemos un código de salida apropiado:
        if ok:
            # Si la firma es válida:
            print("OK")
            sys.exit(0)  # Código 0 indica que la verificación es correcta
        else:
            # Si la firma NO es válida:
            print("ERROR")
            sys.exit(1)  # Código distinto de 0 indica que la verificación NO es correcta

    except Exception as e:
        # Si ocurre algún error en rsa_signatures.verify, se imprime esto:
        print(f"Error durante la verificación: {e}")
        # Con sys.exit(1) salimos del programa indicando que ha sido por un error:
        sys.exit(1)


# Para ejecutar el programa desde la terminal hacemos esto:
# Si __name__ es "__main__", como cuando hacemos python3 verify.py,
# se ejecuta la función main()
# Y si el archivo se importa desde otro programa, haciendo
# import verify, solo se importa pero no se ejecuta
if __name__ == "__main__":
    main()
