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
    from fastapi import FastAPI
    from fastapi.responses import PlainTextResponse

    app = FastAPI()  # type: ignore[no-redef]

    @app.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
    def startup_error(full_path: str):
        return PlainTextResponse(f"Startup import error:\n{_err}", status_code=500)
