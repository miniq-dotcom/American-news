import pymysql

from config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE,
)


# 获取数据库连接
def get_connection():
    conn = pymysql.connect(
        host=MYSQL_HOST,  # MYSQL服务器地址
        port=MYSQL_PORT,  # 端口号，默认3306
        user=MYSQL_USER,  # 用户名
        password=MYSQL_PASSWORD,  # 密码
        charset='utf8mb4',  # 字符编号
        autocommit=False,  # 是否自动提交
    )
    return conn

def connection():
    # 此时conn指向的是MySQL服务器
    conn = get_connection()
    try:
        # 创建游标
        cursor = conn.cursor()
        try:
            # 不存在则创建数据库
            cursor.execute(f"""
                CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}`
                CHARACTER SET utf8mb4
                COLLATE utf8mb4_unicode_ci
            """)
        finally:
            cursor.close()

        # 连接数据库，此时conn指向了MYSQL_DATABASE这个数据库
        conn.select_db(MYSQL_DATABASE)
        print("连接成功，当前数据库：", MYSQL_DATABASE)
        return conn

    except Exception:
        conn.close()
        raise

def error():
    conn = None  # 用于判断是否连接MySQL
    try:
        conn = get_connection()
    # 如果有异常，就关闭连接，抛出异常
    except Exception:
        if conn is not None:
            conn.close()
            conn = None
        raise
    # 关闭连接
    finally:
        if conn is not None:
            conn.close()


