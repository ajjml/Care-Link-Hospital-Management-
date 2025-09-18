import mysql.connector

a=mysql.connector.connect(
    user='root',
    password='ajmal@153153',
    host='localhost',


)
c=a.cursor()
c.execute('create database test1')
# c.execute('show databases ')
# for i in c.fetchall():
#     print(i[0])
c.close()
a.close()