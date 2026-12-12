import os
from dotenv import load_dotenv

load_dotenv()


# 使用os.getenv 读出来的是字符串，需要其他类型需要转换
MYSQL_HOST=os.getenv("MYSQL_HOST")
MYSQL_PORT=int(os.getenv("MYSQL_PORT", 3306))
MYSQL_USER=os.getenv("MYSQL_USER")
MYSQL_PASSWORD=os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE=os.getenv("MYSQL_DATABASE")
