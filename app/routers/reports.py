from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app import models, schemas
from app.auth import require_admin
from typing import List

router = APIRouter(prefix="/reports", tags=["Reportes"])

@router.get("/sales", response_model=schemas.SalesReport)
def get_sales_report(
    db: Session = Depends(get_db),
    admin = Depends(require_admin)
):
    total_orders = db.query(models.Order).count()
    total_revenue = db.query(func.sum(models.Order.total)).scalar() or 0.0
    average = total_revenue / total_orders if total_orders > 0 else 0.0

    return {
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "average_order_value": average
    }

@router.get("/top-products", response_model=List[schemas.TopProduct])
def get_top_products(
    db: Session = Depends(get_db),
    admin = Depends(require_admin)
):
    results = (
        db.query(
            models.Product.id,
            models.Product.name,
            func.sum(models.OrderItem.quantity).label("total_sold"),
            func.sum(models.OrderItem.quantity * models.OrderItem.unit_price).label("total_revenue")
        )
        .join(models.OrderItem, models.Product.id == models.OrderItem.product_id)
        .group_by(models.Product.id, models.Product.name)
        .order_by(func.sum(models.OrderItem.quantity).desc())
        .limit(10)
        .all()
    )

    return [
        {
            "product_id": r.id,
            "name": r.name,
            "total_sold": r.total_sold,
            "total_revenue": r.total_revenue
        }
        for r in results
    ]

@router.get("/daily-sales")
def get_daily_sales(
    db: Session = Depends(get_db),
    admin = Depends(require_admin)
):
    results = (
        db.query(
            func.date(models.Order.created_at).label("date"),
            func.count(models.Order.id).label("total_orders"),
            func.sum(models.Order.total).label("total_revenue")
        )
        .group_by(func.date(models.Order.created_at))
        .order_by(func.date(models.Order.created_at).desc())
        .all()
    )

    return [
        {
            "date": str(r.date),
            "total_orders": r.total_orders,
            "total_revenue": r.total_revenue
        }
        for r in results
    ]