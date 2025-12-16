import psycopg2

def connection():
    return psycopg2.connect(
    host="localhost",
    port=5432,
    database="student",
    user="postgres",
    password="root"
)

def create_table():
    conn = connection()
    cur = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS scraping (
                links VARCHAR(200),
                images VARCHAR(200)
    )
    """

    cur.execute(create_table_query)

    conn.commit()

    print("Table created successfully!")

    cur.close()
    conn.close()

create_table()


def table(link, image):
    conn = connection()
    cur = conn.cursor()

    insert_query = """
    INSERT INTO scraping (links, images)
    VALUES (%s,%s);

        """

    cur.execute(insert_query,(link,image))
    conn.commit()

    print("Data added successfully!")

    cur.close()
    conn.close()

