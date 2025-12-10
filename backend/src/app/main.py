from fastapi import FastAPI
from .api import routes_auth, routes_storefronts, routes_products


def create_app() -> FastAPI:
    app = FastAPI(
        title="Online Storefront Solution API",
        version="0.1.0",
        description="Backend for the Online Storefront Solution capstone project.",
    )

    # Routers
    app.include_router(routes_auth.router, prefix="/api/auth", tags=["auth"])
    app.include_router(routes_storefronts.router, prefix="/api/storefronts", tags=["storefronts"])
    app.include_router(routes_products.router, prefix="/api/products", tags=["products"])

    @app.get("/health", tags=["health"])
    async def healthcheck():
        return {"status": "ok"}

    return app


app = create_app()

