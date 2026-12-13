import pymysql

# 实行sql语句函数
def query(conn, sql, params=()):
    if conn is None:
        print("未连接MySQL")
        return []
    with conn.cursor(pymysql.cursors.DictCursor) as cursor:
        cursor.execute(sql, params)
        return cursor.fetchall()


def execute(conn, sql, params=()):
    if conn is None:
        print("未连接MySQL")
        return 0
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            changed = cursor.rowcount
            conn.commit()
            return changed
    except Exception:
        conn.rollback()
        raise


def show(rows):
    if not rows:
        print("无结果")
    for row in rows:
        print(row)

# 注：工具函数不负责关闭conn
