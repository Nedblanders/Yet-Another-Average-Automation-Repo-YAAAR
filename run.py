from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from yaar import create_app
from yaar.extensions import socketio

if __name__ == "__main__":
    app = create_app(allow_degraded_socketio_startup=True)
    socketio.run(
        app,
        host=app.config.get("SERVER_HOST", "127.0.0.1"),
        port=app.config.get("SERVER_PORT", 5000),
        debug=app.config.get("DEBUG", False),
    )
