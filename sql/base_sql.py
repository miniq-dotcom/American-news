import pymysql
from config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE,
)

conn=None

try:
    conn = pymysql.connect(
        host=MYSQL_HOST,    # MYSQL服务器地址
        port=MYSQL_PORT,    # 端口号，默认3306
        user=MYSQL_USER,    # 用户名
        password=MYSQL_PASSWORD,   # 密码
        database=MYSQL_DATABASE,
        charset='utf8mb4',  # 字符编号
        autocommit=False,   # 是否自动提交
    )
    # 创建游标
    cursor = conn.cursor()

'''
{{title:,
...:}}
可以很容易从里面读取key和value
不过不从里面读，把写入的数据转移到sql数据库的写入
cursor.execute 
现在就是建表吧
表头就是五个key，value就是下面的内容
然后设立一个唯一主键primary key

'''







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
