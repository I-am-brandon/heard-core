# app/main.py

from fastapi import FastAPI
from app.api.routes import lists, items
from app.db.session import Base, engine

# from fastapi import Request
# from fastapi.responses import HTMLResponse
# from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(title="Gift List API MVP")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)



# Register routers
app.include_router(lists.router)
app.include_router(items.router)

@app.get("/health")
def health():
    return {"status": "ok"}


# Root route → serve the frontend HTML
@app.get("/", include_in_schema=False)
def root():
    return FileResponse("app/static/index.html")

# @app.get("/", response_class=HTMLResponse)
# async def index(request: Request):
#     return templates.TemplateResponse(
#         "index.html",            # file: app/templates/index.html
#         {"request": request,
#          "page_title": "My API Client",}     # Jinja2 requires `request`
#     )
