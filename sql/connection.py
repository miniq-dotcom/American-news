# 导入数据库的库
import pymysql

# 导入参数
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

# 连接数据库的函数(如果没有目标数据库则创建)
def connection():
    # 此时conn指向的是MySQL服务器
    conn = get_connection()
    try:
        # 创建游标，游标依附着conn
        cursor = conn.cursor()
        try:
            # 不存在则创建数据库
            # 因为conn依附在数据库管理系统，所以cursor.execute这个指令针对的是数据库管理系统，如果更改conn的指向，针对的就不一样
            cursor.execute(f"""
                CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}`
                CHARACTER SET utf8mb4
                COLLATE utf8mb4_unicode_ci
            """)
        finally:
            # 关闭游标，释放资源
            cursor.close()

        # 连接数据库，conn的默认数据库变为了MYSQL_DATABASE
        conn.select_db(MYSQL_DATABASE)
        print("连接成功，当前数据库：", MYSQL_DATABASE)
        return conn

    # 如果出现异常，将conn关闭，然后向上提交报错
    except Exception:
        conn.close()
        raise




