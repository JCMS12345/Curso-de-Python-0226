import mysql.connector as mysql

DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = '123456'
DB_NAME = 'NetflixDB'

def get_connection(db=None):
    return mysql.connect(host=DB_HOST, user=DB_USER, passwd=DB_PASSWORD, database=db)

print(get_connection())
