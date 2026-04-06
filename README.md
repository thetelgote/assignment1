# StockFlow Inventory Management System

## Overview
This project is a backend system for managing inventory across multiple warehouses. It includes product management and low stock alert functionality.

## Features
- Create Product API (POST)
- Get Products API (GET)
- Low Stock Alert API (GET)
- Multi-warehouse inventory support

## Tech Stack
- Python (Flask)
- SQLAlchemy
- SQLite

## API Endpoints

### Setup Data
GET /api/setup

### Create Product
POST /api/products

### Get Products
GET /api/products

### Low Stock Alerts
GET /api/companies/{company_id}/alerts/low-stock

## How to Run

```bash
pip install -r requirements.txt
python app.py
