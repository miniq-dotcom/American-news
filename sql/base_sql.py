import connection
from db_utils import query, execute, show

'''
数据怎么存放?
建表
ID    title   pubDate   content   summary   analysis  url
1
2
3
4
大概就是这样一个表格
添加数据的话就是越来越大喽，唯一ID
全都是长字符串
连接数据库->建表->导入数据
'''

# 建表的函数
def create_table():
    conn = connection.connection()  # 获取的默认数据库是Americannews数据库
    try:
        # 创建游标
        with conn.cursor() as cursor:
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS white_house(
                id INT PRIMARY KEY AUTO_INCREMENT,
                title VARCHAR(500) NOT NULL,
                pubDate DATETIME NOT NULL,
                content LONGTEXT NOT NULL,
                summary TEXT NOT NULL,
                analysis TEXT NOT NULL,
                url VARCHAR(2048) NOT NULL
                )
            ''')
        return conn
    except Exception:
        conn.close()
        raise

#
# # 插入数据
# def insert_datasets():
#     # 创建游标
#     conn = create_table()
#     try:
#         with conn.cursor() as cursor:
#             cursor.execute(
#                 "INSERT INTO white_house(title, pubDate, content, summary, analysis, url) VALUES (%s, %s, %s, %s, %s, %s)",
#                 NEW
#             )
#         conn.commit()
#     except Exception:
#         conn.rollback()
#         raise
#     finally:
#         conn.close()

"""
接下来就是插入数据了，我认为应该一个一个插入

"""

if __name__ == '__main__':
    params = (
        "美联储公布利率决议",
        "2026-12-13 10:00:00",
        "这是新闻正文",
        "这是AI总结",
        "这是AI分析",
        "https://example.com/news/1"
    )
    conn = create_table()
    sql = "INSERT INTO white_house(title, pubDate, content, summary, analysis, url) VALUES (%s, %s, %s, %s, %s, %s)"
    sql2 = "SELECT * FROM white_house WHERE title = %s"
    count = execute(conn, sql, params)
    print("插入成功，影响行数：", count)
    result = query(conn, sql2, ("美联储公布利率决议",))
    show(result)
    conn.close()