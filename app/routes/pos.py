from datetime import datetime
from flask import Blueprint, render_template, request, jsonify, current_app
from app.extensions import db
from app.models.menu import Category, Menu
from app.models.transaction import Transaction, TransactionDetail

pos_bp = Blueprint('pos', __name__)

@pos_bp.route('/')
def index():
    categories = Category.query.all()
    menus = Menu.query.filter_by(is_available=True).all()
    return render_template('index.html', categories=categories, menus=menus)

@pos_bp.route('/checkout', methods=['POST'])
def checkout():
    data = request.get_json()
    items = data.get('items', [])
    pay_amount = float(data.get('pay_amount', 0))
    payment_method = data.get('payment_method', 'CASH')

    if not items:
        return jsonify({"status": "error", "message": "Keranjang masih kosong!"}), 400

    total_amount = 0
    detail_objects = []

    for item in items:
        menu = Menu.query.get(item['id'])
        if not menu:
            continue
        qty = int(item['qty'])
        price = float(menu.price)
        subtotal = price * qty
        total_amount += subtotal
        detail_objects.append(
            TransactionDetail(
                menu_id=menu.id,
                qty=qty,
                price_per_item=price,
                subtotal=subtotal
            )
        )

    if pay_amount < total_amount:
        return jsonify({"status": "error", "message": "Uang pembayaran kurang!"}), 400

    today_str = datetime.now().strftime('%Y%m%d')
    count_today = Transaction.query.filter(Transaction.invoice_number.like(f"SK-{today_str}-%")).count()
    invoice_number = f"SK-{today_str}-{count_today + 1:03d}"

    trx = Transaction(
        invoice_number=invoice_number,
        total_amount=total_amount,
        pay_amount=pay_amount,
        change_amount=pay_amount - total_amount,
        payment_method=payment_method,
        details=detail_objects
    )

    db.session.add(trx)
    db.session.commit()

    return jsonify({
        "status": "success",
        "invoice_number": invoice_number,
        "total_amount": total_amount,
        "pay_amount": pay_amount,
        "change_amount": pay_amount - total_amount
    })

@pos_bp.route('/sw.js')
def service_worker():
    response = current_app.send_static_file('sw.js')
    response.headers['Service-Worker-Allowed'] = '/'
    response.headers['Content-Type'] = 'application/javascript'
    return response
