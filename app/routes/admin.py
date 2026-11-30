from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for
from sqlalchemy import func
from app.extensions import db
from app.models.menu import Category, Menu
from app.models.transaction import Transaction, TransactionDetail

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
def dashboard():
    today = date.today()
    today_prefix = f"SK-{today.strftime('%Y%m%d')}-%"

    # Ambil semua transaksi hari ini berdasarkan kode nota SK-YYYYMMDD-XXX
    today_trxs = Transaction.query.filter(
        Transaction.invoice_number.like(today_prefix)
    ).order_by(Transaction.id.desc()).all()

    total_omzet = sum(float(t.total_amount) for t in today_trxs)
    total_trx = len(today_trxs)

    # Menu terlaris hari ini
    top_menus = db.session.query(
        Menu.name,
        func.sum(TransactionDetail.qty).label('total_qty'),
        func.sum(TransactionDetail.subtotal).label('total_sales')
    ).join(TransactionDetail, Menu.id == TransactionDetail.menu_id)\
     .join(Transaction, Transaction.id == TransactionDetail.transaction_id)\
     .filter(Transaction.invoice_number.like(today_prefix))\
     .group_by(Menu.name)\
     .order_by(func.sum(TransactionDetail.qty).desc()).limit(5).all()

    return render_template(
        'admin_dashboard.html',
        today=today.strftime('%d %B %Y'),
        total_omzet=total_omzet,
        total_trx=total_trx,
        transactions=today_trxs,
        top_menus=top_menus
    )

@admin_bp.route('/menus', methods=['GET', 'POST'])
def manage_menus():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        category_id = request.form.get('category_id')
        price = request.form.get('price', 0)

        if name and category_id and float(price) > 0:
            new_menu = Menu(
                name=name,
                category_id=int(category_id),
                price=float(price),
                is_available=True
            )
            db.session.add(new_menu)
            db.session.commit()
        return redirect(url_for('admin.manage_menus'))

    categories = Category.query.all()
    menus = Menu.query.order_by(Menu.category_id, Menu.name).all()
    return render_template('admin_menus.html', categories=categories, menus=menus)

@admin_bp.route('/menus/<int:menu_id>/toggle', methods=['POST'])
def toggle_menu(menu_id):
    menu = Menu.query.get_or_404(menu_id)
    menu.is_available = not menu.is_available
    db.session.commit()
    return redirect(url_for('admin.manage_menus'))

@admin_bp.route('/menus/<int:menu_id>/update-price', methods=['POST'])
def update_price(menu_id):
    menu = Menu.query.get_or_404(menu_id)
    new_price = request.form.get('price', 0)
    if float(new_price) > 0:
        menu.price = float(new_price)
        db.session.commit()
    return redirect(url_for('admin.manage_menus'))
