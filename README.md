# GameRevive

A clean-room framework for building **community servers** that keep shut-down online games playable.

Many mobile games stop working when the publisher turns off its servers, even though the client still installs fine. GameRevive provides the shared plumbing so each game's server can be reimplemented independently:

- A small HTTP server with a pluggable route registry
- Request capture/logging (JSONL) to help document a game's network protocol
- A per-game folder structure (`games/<name>/`) for handlers, notes and config
- Docs templates for recording protocol findings

## What this repo does NOT contain
No game binaries (APK/IPA), no art, audio, text, or any other copyrighted assets. Users must supply their own legally obtained copy of the client. See [LEGAL.md](LEGAL.md).

## Quick start
```bash
python -m gamerevive --game pokemon-rumble-rush --port 8080
```
Requires Python 3.9+, no third-party dependencies. All requests are logged to `captures/requests.jsonl`.

## Adding a game
1. Create `games/<your-game>/handlers.py` exposing `register(router)`.
2. Document endpoints in `games/<your-game>/PROTOCOL.md`.
3. Run with `--game <your-game>`.

## Status
Early scaffold. Game modules are stubs. Contributions welcome.

## License
MIT (framework code only). Game names and trademarks belong to their owners; this project is unaffiliated.
