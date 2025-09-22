import sqlite3
import pandas as pd

con = sqlite3.connect("database.sqlite")
cur = con.cursor()

cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cur.fetchall()

print("Tables in database:", tables)

list_tables=[]
for table in tables:
    list_tables.append(table[0])
print(list_tables)

# Task 1.1
for i in list_tables:
    print(f"Table {i} has following data")
    df1= pd.read_sql_query(f"SELECT * FROM {i}", con)
    print("Task 1.1",df1)
# Inclass Task 2

df2= pd.read_sql_query("""
select location, count(*)
from users
group by 1
order by 2 desc
limit 5 """,con)
print(df2)

# Task 1.2
df3= pd.read_sql_query("""
SELECT count(distinct u.id) as Num_Users
FROM users as u
left join posts as p on u.id = p.user_id
left join reactions as r on u.id = r.user_id 
left join comments as c on u.id = c.user_id 
left join follows as f on u.id = f.follower_id 
where p.user_id is null and r.user_id is null and c.user_id is null -- and f.follower_id  is not null """,con)
print("Task 1.2",df3)

# Task 1.3
df4= pd.read_sql_query("""
SELECT s1.user_id, (s1.Num_reactions_per_users + s1.Num_comments_per_users) as EngagmentPerUser
from 
( 
select p.user_id, count(DISTINCT r.id) as Num_reactions_per_users, count(DISTINCT c.id) Num_comments_per_users
from posts as p 
left join reactions as r on p.id = r.post_id
left join comments as c on p.id = c.post_id  
group by p.user_id
) as s1
order by EngagmentPerUser desc
limit 5 """,con)
print("Task 1.3",df4)

#  Task 1.4
df5= pd.read_sql_query("""
select distinct s1.user_id as spamusers
from 
(
 select distinct p1.content, p1.user_id, count(p1.id) as Num_Times_repeated_posts_per_user -- ,p1.user_id, count(distinct p2.id)
 from posts as p1 
 group by p1.content, p1.user_id
 having  count(p1.id) >= 3

 union all
 
 select c.content, c.user_id, count(c.id) as Num_Times_repeated_comments_per_user
 from comments as c
 group by c.content, c.user_id
 having  count(c.id) >= 3
 order by 3 desc
 ) as s1 """,con)
print("Task 1.4",df5)