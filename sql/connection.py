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
    # 此时conn是与MySQL服务器建立的联系，尚未选择默认数据库
    conn = get_connection()
    try:
        # 创建游标，游标依附着conn，使用with自动关闭游标
        with conn.cursor() as cursor:
            # 不存在则创建数据库
            # CREATE DATABASE 是服务器级别的SQL指令，不需要提前选择数据库
            cursor.execute(f"""
                CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}`
                CHARACTER SET utf8mb4
                COLLATE utf8mb4_unicode_ci
            """)

        # 连接数据库，conn的默认数据库变为了MYSQL_DATABASE
        conn.select_db(MYSQL_DATABASE)
        print("连接成功，当前数据库：", MYSQL_DATABASE)
        return conn

    # 如果出现异常，将conn关闭，然后向上提交报错
    except Exception:
        conn.close()
        raise

    # finally: 这里在调用的时候可能需要进行关闭conn的处理




