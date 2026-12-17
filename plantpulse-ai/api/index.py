import sys
import traceback
from pathlib import Path

# Add backend directory to sys.path so `app.*` imports resolve on Vercel
BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

try:
    from app.main import app  # noqa: E402, F401
except Exception:
    _err = traceback.format_exc()

    async def app(scope, receive, send):  # type: ignore[no-redef]
        if scope["type"] == "http":
            body = f"Startup import error:\n{_err}".encode("utf-8")
            await send({
                "type": "http.response.start",
                "status": 500,
                "headers": [(b"content-type", b"text/plain; charset=utf-8")],
            })
            await send({"type": "http.response.body", "body": body})
