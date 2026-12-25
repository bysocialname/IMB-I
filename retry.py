from functools import wraps
import random
import time as tm

def retry(times=2, exceptions=ConnectionError):
    def decorateur(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for time in range(1, times+1):
                try:
                    return func(*args, **kwargs)
                except exceptions as erreur:
                    if time == times:
                        print(f"Erreur : {erreur}")
                        raise
        return wrapper
    return decorateur

@retry(times=4, exceptions=ConnectionError)
def connecting(code: float):
    if code < 0.7:
        raise ConnectionError("Internal Server Error")
    return "Ok : Serveur joinable"

try:
    resultat = connecting(0.6)
    print(resultat)
except ConnectionError:
    print("Fin du programme")