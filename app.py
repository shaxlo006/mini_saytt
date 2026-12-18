import os
import sqlite3

from flask import Flask, render_template


app = Flask(__name__)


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

        if db.execute('SELECT COUNT(*) FROM product').fetchone()[0] == 0:
            laptops = [
                ('ASUS TUF Gaming F15', 11200000, 'Intel Core i5, 16 GB RAM, 512 GB SSD, 15.6 dyuym, 144 Hz ekran.', 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?auto=format&fit=crop&w=900&q=85'),
                ('Lenovo IdeaPad Slim 5', 8600000, 'AMD Ryzen 5, 16 GB RAM, 512 GB SSD, 14 dyuym IPS ekran.', 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=900&q=85'),
                ('HP Victus 16', 14800000, 'Intel Core i7, 16 GB RAM, 1 TB SSD, RTX 4060 va 16 dyuym 165 Hz ekran.', 'https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?auto=format&fit=crop&w=900&q=85'),
                ('MacBook Air M2', 13200000, 'Apple M2, 8 GB RAM, 256 GB SSD, 13.6 dyuym Liquid Retina ekran.', 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=900&q=85'),
                ('Acer Aspire 7', 9400000, 'Intel Core i5, 16 GB RAM, 512 GB SSD, GTX 1650 va 15.6 dyuym ekran.', 'https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&w=900&q=85'),
                ('Dell XPS 13', 16500000, 'Intel Core i7, 16 GB RAM, 1 TB SSD, 13.4 dyuym InfinityEdge ekran.', 'https://images.unsplash.com/photo-1593642632823-8f785ba67e45?auto=format&fit=crop&w=900&q=85'),
            ]
            db.executemany(
                'INSERT INTO product (name, price, desc, image) VALUES (?, ?, ?, ?)',
                laptops,
            )


init_db()


@app.route('/')
def home():
    with connect_db() as db:
        products = db.execute(
            'SELECT id, name, price, desc, image FROM product ORDER BY id DESC'
        ).fetchall()

    return render_template('home.html', products=products)


if __name__ == '__main__':
    app.run(debug=True)
