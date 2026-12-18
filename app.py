import os
import sqlite3
from uuid import uuid4

from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(app.static_folder, 'images')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def connect_db():
    connection = sqlite3.connect(os.path.join(app.root_path, 'my_db.db'))
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with connect_db() as db:
        db.execute('''
            CREATE TABLE IF NOT EXISTS product (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                desc TEXT NOT NULL,
                image TEXT NOT NULL
            )
        ''')


init_db()


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        price = request.form.get('price', '').strip()
        description = request.form.get('description', '').strip()
        image = request.files.get('image')

        if name and price.isdigit() and description and image and image.filename:
            extension = os.path.splitext(image.filename)[1].lower()
            if extension in {'.jpg', '.jpeg', '.png', '.webp'}:
                filename = f'{uuid4().hex}{extension}'
                image.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

                with connect_db() as db:
                    db.execute(
                        'INSERT INTO product (name, price, desc, image) VALUES (?, ?, ?, ?)',
                        (name, int(price), description, filename),
                    )

        return redirect(url_for('home'))

    with connect_db() as db:
        products = db.execute(
            'SELECT id, name, price, desc, image FROM product ORDER BY id DESC'
        ).fetchall()

    return render_template('home.html', products=products)


@app.post('/product/<int:product_id>/delete')
def delete_product(product_id):
    with connect_db() as db:
        product = db.execute(
            'SELECT image FROM product WHERE id = ?', (product_id,)
        ).fetchone()

        if product:
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], product['image'])
            if os.path.isfile(image_path):
                os.remove(image_path)
            db.execute('DELETE FROM product WHERE id = ?', (product_id,))

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
