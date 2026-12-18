import argparse
import importlib

from .router import Router
from .server import serve


def main():
    p = argparse.ArgumentParser(prog="gamerevive")
    p.add_argument("--game", required=True, help="folder name under games/, with underscores or dashes")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8080)
    a = p.parse_args()

    router = Router()
    mod = importlib.import_module(f"games.{a.game.replace('-', '_')}.handlers")
    mod.register(router)
    serve(router, a.host, a.port)


if __name__ == "__main__":
    main()
