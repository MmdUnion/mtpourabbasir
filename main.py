from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    openapi_url=None, docs_url=None, redoc_url=None, swagger_ui_oauth2_redirect_url=None
)
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)


@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(
    request: Request,
    exc: StarletteHTTPException,
):
    if exc.status_code == 404:
        return FileResponse(
            BASE_DIR / "templates" / "404.html",
            status_code=404,
            media_type="text/html",
        )

    from fastapi.exception_handlers import http_exception_handler

    return await http_exception_handler(request, exc)


# Homepage
@app.get("/", include_in_schema=False)
async def homepage():
    return FileResponse(
        BASE_DIR / "templates" / "index.html",
        media_type="text/html",
    )


# Homepage en
@app.get("/en", include_in_schema=False)
async def homepage_en():
    return FileResponse(
        BASE_DIR / "templates" / "index_en.html",
        media_type="text/html",
    )


# Sitemap
@app.get("/sitemap.xml", include_in_schema=False)
async def sitemap():
    return FileResponse(
        BASE_DIR / "seo" / "sitemap.xml",
        media_type="application/xml",
    )


# Robots
@app.get("/robots.txt", include_in_schema=False)
async def robots():
    return FileResponse(
        BASE_DIR / "seo" / "robots.txt",
        media_type="text/plain",
    )


@app.get("/health-app", include_in_schema=False)
async def health(request: Request):
    return {"status": "ok"}


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return FileResponse("static/favicon.ico")
