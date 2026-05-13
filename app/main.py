from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, products, orders, users, reports

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="🦙 Llama Store API",
    description="API REST para tienda de ropa con modo admin",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(users.router)
app.include_router(reports.router)

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Bienvenido a Llama Store API 🦙",
        "docs": "/docs",
        "version": "1.0.0"
    }