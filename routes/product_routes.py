from flask import Blueprint, request, jsonify
from models.models import db, Product, Inventory, Company, Warehouse

product_bp = Blueprint('product_bp', __name__)

# ---------------- SETUP API (IMPORTANT) ---------------- #
@product_bp.route('/api/setup', methods=['GET'])
def setup_data():
    try:
        # Check if company already exists
        company = Company.query.first()
        if not company:
            company = Company(name="Test Company")
            db.session.add(company)
            db.session.commit()

        # Check if warehouse already exists
        warehouse = Warehouse.query.first()
        if not warehouse:
            warehouse = Warehouse(name="Main Warehouse", company_id=company.id)
            db.session.add(warehouse)
            db.session.commit()

        return jsonify({
            "message": "Setup completed",
            "company_id": company.id,
            "warehouse_id": warehouse.id
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- CREATE PRODUCT (POST) ---------------- #
@product_bp.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    try:
        # Validation
        if not all(k in data for k in ['name', 'sku', 'price']):
            return {"error": "Missing required fields"}, 400

        # Check SKU uniqueness
        if Product.query.filter_by(sku=data['sku']).first():
            return {"error": "SKU already exists"}, 400

        # Create product
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=float(data['price'])
        )

        db.session.add(product)
        db.session.flush()  # Get product.id

        # Create inventory if warehouse_id provided
        if 'warehouse_id' in data and 'initial_quantity' in data:
            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data['warehouse_id'],
                quantity=data['initial_quantity']
            )
            db.session.add(inventory)

        db.session.commit()

        return jsonify({
            "message": "Product created",
            "product_id": product.id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# ---------------- GET ALL PRODUCTS ---------------- #
@product_bp.route('/api/products', methods=['GET'])
def get_products():
    try:
        products = Product.query.all()

        result = []
        for p in products:
            result.append({
                "id": p.id,
                "name": p.name,
                "sku": p.sku,
                "price": p.price,
                "threshold": p.threshold
            })

        return jsonify({
            "products": result,
            "total": len(result)
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500