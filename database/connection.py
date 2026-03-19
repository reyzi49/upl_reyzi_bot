import psycopg2
import environs

from config.loader import settings


def connect():
    connection = psycopg2.connect(
        host=settings.db.host,
        port=settings.db.port,
        database=settings.db.database,
        password=settings.db.password,
        user=settings.db.user
    )
    cursor = connection.cursor()
    return connection, cursor


def get_user_by_chat_id(chat_id: int) -> tuple | None:
    connection, cursor = connect()

    sql = 'SELECT * FROM users WHERE chat_id = %s'
    cursor.execute(sql, (chat_id,))
    user = cursor.fetchone()
    if user is None:
        return
    return user

def insert_user(tg_username: str, tg_chat_id: int) -> None:
    connection, cursor = connect()
    sql = """
    INSERT INTO users (tg_username, rg_chat_id)
    VALUES (%(tg_username)s, %(tg_chat_id)s)
    ON CONFLICT(rg_chat_id) DO UPDATE
    SET tg_username = %(tg_username)s
    RETURNING *"""

    cursor.execute(sql, {
        'tg_username': tg_username,
        'tg_chat_id': tg_chat_id
    })
    connection.commit()
    user = cursor.fetchone()
    print("Register: ", *user)


def insert_category(name: str) -> None:
    connection, cursor = connect()

    sql = 'INSERT INTO categories (name) VALUES (%s) ON CONFLICT (name) DO NOTHING'
    cursor.execute(sql, (name,))
    connection.commit()
    try:
        category = cursor.fetchone()

        print('Added category: ', *category)
    except Exception as e:
        print('Category already exists')


def get_category_id_by_name(name: str) -> int | None:
    connection, cursor = connect()

    sql = 'SELECT * FROM categories WHERE name = %s'
    cursor.execute(sql, (name,))
    category = cursor.fetchone()
    if category is None:
        return
    return category[0]

def insert_post(title, description, date, img, href, category_id):
    connection, cursor = connect()

    sql = '''
     INSERT INTO posts (title, description, date, img, href, categories_id)
     VALUES (%s, %s, %s, %s, %s, %s) RETURNING *'''
    cursor.execute(sql, (title, description, date, img, href, category_id))
    connection.commit()
    post = cursor.fetchone()
    print('added post: ', *post)
