from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles


def _dist_path() -> Path:
    return Path(__file__).resolve().parent / "app" / "dist"


def build_app() -> FastAPI:
    app = FastAPI(title="{{ cookiecutter.project_name }}")
    dist_path = _dist_path()

    app.mount(
        "/static",
        StaticFiles(directory=dist_path / "static", check_dir=False),
        name="static",
    )

    @app.get("/api/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/", include_in_schema=False)
    async def index():
        index_file = dist_path / "app" / "index.html"
        if index_file.is_file():
            return FileResponse(index_file)

        return HTMLResponse(
            """
            <h1>Frontend not built</h1>
            <p>Run these commands:</p>
            <pre>cd {{ cookiecutter.package_name }}/app\nnpm install\nnpm run build</pre>
            """,
            status_code=503,
        )

    return app


def run_server(host: str = "127.0.0.1", port: int = 8000, reload: bool = False) -> None:
    import uvicorn

    uvicorn.run(
        "{{ cookiecutter.package_name }}.http_server:build_app",
        factory=True,
        host=host,
        port=port,
        reload=reload,
    )
