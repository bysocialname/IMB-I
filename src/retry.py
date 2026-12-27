from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def retry(
    times: int = 2, exceptions: type[Exception] = ConnectionError
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorateur(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            for time in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as erreur:
                    if time == times:
                        print(f"Erreur : {erreur}")
                        raise

            raise RuntimeError("Nombre de tentatives invalide ou epuise")

        return wrapper

    return decorateur


@retry(times=3, exceptions=ConnectionError)
def connecting(code: float = 0.6) -> str:
    if code < 0.7:
        raise ConnectionError("Internal Server Error")
    return "Ok : Serveur joinable"


try:
    resultat = connecting()
    print(resultat)
except ConnectionError:
    print("Fin du programme")
