import mysql.connector

a=mysql.connector.connect(
    user='root',
    password='ajmal@153153',
    host='localhost',
    database='test1'


)
c=a.cursor()
sql='insert into demo_student (name,age) values(%s,%s)'
v=('ajmal',21)

c.executemany(sql,v)
a.commit()
# c.execute('create table demo_student (id int primary key auto_increment, name varchar(90),age int )')

c.close()
a.close()