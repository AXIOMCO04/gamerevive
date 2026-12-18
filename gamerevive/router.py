from typing import Callable, Dict, Tuple

Handler = Callable[[dict], Tuple[int, dict]]


class Router:
    """Maps (METHOD, path) to handler functions.

    A handler receives {"path", "query", "headers", "body"} and returns
    (status_code, json_serializable_dict).
    """

    def __init__(self):
        self._routes: Dict[Tuple[str, str], Handler] = {}

    def route(self, method: str, path: str):
        def deco(fn: Handler) -> Handler:
            self._routes[(method.upper(), path)] = fn
            return fn
        return deco

    def resolve(self, method: str, path: str):
        return self._routes.get((method.upper(), path))
