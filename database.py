import os
import sqlite3
from contextlib import closing
from typing import Iterable

from models import Creator, Categories, Producers, ProductsView, Units, UserView


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite3')
DUMP_PATH = os.path.join(BASE_DIR, 'db_dump.sql')


class InitDatabase:
    def __init__(self):
        if not os.path.isfile(DB_PATH):
            with open(DUMP_PATH, 'r', encoding='utf-8-sig') as dump_file, sqlite3.connect(DB_PATH) as conn:
                conn.executescript(dump_file.read())
                conn.commit()


class Database:
    def __init__(self):
        self.connection = sqlite3.connect(DB_PATH)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def close(self):
        self.connection.close()


PRODUCTS_VIEW_QUERY = '''
    SELECT
        products.article,
        products.name,
        units.name AS unit,
        products.price,
        producers.name AS producer,
        creators.name AS creator,
        categories.name AS category,
        products.discount,
        products.count,
        products.description,
        COALESCE(products.photo, '') AS photo
    FROM products
    INNER JOIN units ON products.unit_id = units.id
    INNER JOIN categories ON products.category_id = categories.id
    INNER JOIN producers ON products.producer_id = producers.id
    INNER JOIN creators ON products.creator_id = creators.id
'''


class UsersExplorer(Database):
    def get_all_users(self):
        rows = self.cursor.execute(
            '''
            SELECT users.id, users.fio, roles.name AS role, users.login, users.password
            FROM users
            INNER JOIN roles ON roles.id = users.role_id
            ORDER BY users.id
            '''
        ).fetchall()
        return [
            UserView(id_=row['id'], fio=row['fio'], role=row['role'], login=row['login'], password=row['password'])
            for row in rows
        ]


class LookupExplorer(Database):
    def get_categories(self):
        rows = self.cursor.execute('SELECT id, name FROM categories ORDER BY name').fetchall()
        return [Categories(id_=row['id'], name=row['name']) for row in rows]

    def get_producers(self):
        rows = self.cursor.execute('SELECT id, name FROM producers ORDER BY name').fetchall()
        return [Producers(id_=row['id'], name=row['name']) for row in rows]

    def get_creators(self):
        rows = self.cursor.execute('SELECT id, name FROM creators ORDER BY name').fetchall()
        return [Creator(id_=row['id'], name=row['name']) for row in rows]

    def get_units(self):
        rows = self.cursor.execute('SELECT id, name FROM units ORDER BY name').fetchall()
        return [Units(id_=row['id'], name=row['name']) for row in rows]


class ProductsExplorer(Database):
    def _map_products(self, rows: Iterable[sqlite3.Row]):
        return [
            ProductsView(
                article=row['article'],
                name=row['name'],
                unit=row['unit'],
                price=row['price'],
                producer=row['producer'],
                creator=row['creator'],
                category=row['category'],
                discount=row['discount'],
                count=row['count'],
                description=row['description'],
                photo_url=row['photo'],
            )
            for row in rows
        ]

    def get_all_products(self):
        rows = self.cursor.execute(PRODUCTS_VIEW_QUERY + ' ORDER BY products.article').fetchall()
        return self._map_products(rows)

    def get_products_by_producer(self, producer: str):
        rows = self.cursor.execute(
            PRODUCTS_VIEW_QUERY + ' WHERE producers.name = ? ORDER BY products.article',
            (producer,),
        ).fetchall()
        return self._map_products(rows)

    def add_product(self, article: str, name: str, price: int, discount: int, description: str,
                    category_name: str, producer_name: str, creator_name: str, unit_name: str,
                    count: int, photo: str = 'picture.png'):
        if self.cursor.execute('SELECT 1 FROM products WHERE article = ?', (article,)).fetchone():
            raise ValueError('Товар с таким артикулом уже существует')

        category_id = self._lookup_id('categories', category_name)
        producer_id = self._lookup_id('producers', producer_name)
        creator_id = self._lookup_id('creators', creator_name)
        unit_id = self._lookup_id('units', unit_name)

        self.cursor.execute(
            '''
            INSERT INTO products(article, name, unit_id, price, producer_id, creator_id, category_id, discount, count, description, photo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (article, name, unit_id, price, producer_id, creator_id, category_id, discount, count, description, photo),
        )
        self.connection.commit()

    def update_product(self, article: str, name: str, price: int, discount: int, description: str,
                       category_name: str, producer_name: str, creator_name: str, unit_name: str,
                       photo: str):
        category_id = self._lookup_id('categories', category_name)
        producer_id = self._lookup_id('producers', producer_name)
        creator_id = self._lookup_id('creators', creator_name)
        unit_id = self._lookup_id('units', unit_name)

        self.cursor.execute(
            '''
            UPDATE products
            SET name = ?, price = ?, discount = ?, description = ?,
                category_id = ?, producer_id = ?, creator_id = ?, unit_id = ?, photo = ?
            WHERE article = ?
            ''',
            (name, price, discount, description, category_id, producer_id, creator_id, unit_id, photo, article),
        )
        self.connection.commit()

    def delete_product(self, article: str):
        self.cursor.execute('DELETE FROM order_product WHERE product_id = ?', (article,))
        self.cursor.execute('DELETE FROM products WHERE article = ?', (article,))
        self.connection.commit()

    def _lookup_id(self, table: str, name: str) -> int:
        row = self.cursor.execute(f'SELECT id FROM {table} WHERE name = ?', (name,)).fetchone()
        if row is None:
            raise ValueError(f'Не найдено значение: {name}')
        return int(row['id'])
