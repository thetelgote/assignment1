from flask import Blueprint, jsonify
from models.models import Product, Inventory, Warehouse

alert_bp = Blueprint('alert_bp', __name__)

@alert_bp.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    try:
        alerts = []

        # Get all warehouses of the company
        warehouses = Warehouse.query.filter_by(company_id=company_id).all()

        for warehouse in warehouses:
            # Get inventory for each warehouse
            inventories = Inventory.query.filter_by(warehouse_id=warehouse.id).all()

            for inv in inventories:
                product = Product.query.get(inv.product_id)

                if not product:
                    continue

                # Threshold (default 10)
                threshold = product.threshold if product.threshold else 10

                # Mock condition (as per assignment)
                recent_sales = True  

                # Low stock condition
                if inv.quantity < threshold and recent_sales:
                    alerts.append({
                        "product_id": product.id,
                        "product_name": product.name,
                        "sku": product.sku,
                        "warehouse_id": warehouse.id,
                        "warehouse_name": warehouse.name,
                        "current_stock": inv.quantity,
                        "threshold": threshold,
                        "days_until_stockout": 10,
                        "supplier": None
                    })

        return jsonify({
            "alerts": alerts,
            "total_alerts": len(alerts)
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500