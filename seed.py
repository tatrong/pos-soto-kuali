from app import create_app
from app.extensions import db
from app.models.menu import Category, Menu

app = create_app()

with app.app_context():
    if Category.query.first():
        print("Data kategori & menu sudah ada, seeding dilewati.")
    else:
        cat_makanan = Category(name="Makanan Utama")
        cat_minuman = Category(name="Minuman")
        cat_tambahan = Category(name="Lauk & Tambahan")
        db.session.add_all([cat_makanan, cat_minuman, cat_tambahan])
        db.session.flush()

        menus = [
            Menu(category_id=cat_makanan.id, name="Soto Kuali Daging Sapi", price=18000),
            Menu(category_id=cat_makanan.id, name="Soto Kuali Ayam Kampung", price=15000),
            Menu(category_id=cat_makanan.id, name="Soto Kuali Pisah Nasi", price=20000),
            Menu(category_id=cat_tambahan.id, name="Nasi Putih", price=5000),
            Menu(category_id=cat_tambahan.id, name="Sate Telur Puyuh", price=4000),
            Menu(category_id=cat_tambahan.id, name="Sate Kerang / Usus", price=4000),
            Menu(category_id=cat_tambahan.id, name="Tempe Mendoan / Goreng", price=2000),
            Menu(category_id=cat_tambahan.id, name="Kerupuk Udang / Emping", price=3000),
            Menu(category_id=cat_minuman.id, name="Es Teh Manis", price=4000),
            Menu(category_id=cat_minuman.id, name="Teh Tawar Hangat", price=3000),
            Menu(category_id=cat_minuman.id, name="Es Jeruk Peras", price=6000),
            Menu(category_id=cat_minuman.id, name="Air Mineral Botol", price=4000),
        ]
        db.session.add_all(menus)
        db.session.commit()
        print("Seeding 3 kategori dan 12 menu Soto Kuali berhasil!")
