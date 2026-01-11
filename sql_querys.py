import pymysql
import pandas as pd

def server_cursor():
    server_connection = pymysql.connect(
        host ='localhost',
        user = 'root',
        password = 'root',
        database = 'sports_analysis'
    )
    cursor = server_connection.cursor()

    return cursor

def list_compitition_catagory():
    try:
        query = '''
            SELECT DISTINCT(competition_name), category_name
                FROM (
                    SELECT e.*, d.category_name
                    FROM competitions e
                    LEFT JOIN categories d ON e.category_id = d.category_id
                    UNION
                    SELECT e.*, d.category_name
                    FROM competitions e
                    RIGHT JOIN categories d ON e.category_id = d.category_id
                ) AS combined;
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        compitition_catagory_list = []
        for item in result:
           temp_dict = {
               "competition_name" : item[0],
               "category_name" : item[1] 
           }
           compitition_catagory_list.append(temp_dict)
        return compitition_catagory_list
    except Exception as e:
        print("Unable to fetch list compitition & catagory due to : ", e)
        return []

def count_compitition_category():
    try:
        query = '''
            SELECT count(competition_name), category_name
            FROM (
                SELECT e.*, d.category_name
                FROM competitions e
                LEFT JOIN categories d ON e.category_id = d.category_id
                UNION
                SELECT e.*, d.category_name
                FROM competitions e
                RIGHT JOIN categories d ON e.category_id = d.category_id
            ) AS combined
            group by category_name;
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        count_compitition_catagory_list = []
        for item in result:
           temp_dict = {
               "category_name" : item[1], 
               "competition_count" : item[0],
           }
           count_compitition_catagory_list.append(temp_dict)
        print(count_compitition_catagory_list)
        return count_compitition_catagory_list
    except Exception as e:
        print("Unable to fetch count compitition & catagory due to : ", e)
        return []

def double_competition_list():
    try:
        query = '''
            SELECT distinct(competition_name)
            FROM (
                SELECT e.*, d.category_name
                FROM competitions e
                LEFT JOIN categories d ON e.category_id = d.category_id
                UNION
                SELECT e.*, d.category_name
                FROM competitions e
                RIGHT JOIN categories d ON e.category_id = d.category_id
            ) AS combined
            where type = 'doubles';
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        double_compitition_list = []
        for item in result:
            double_compitition_list.append(item[0])
        print(double_compitition_list)
        return double_compitition_list
    except Exception as e:
        print("Unable to fetch double compitition list : ", e)
        return []

def competition_specific_catagory(catagory_name):
    try:
        query = f'''
            SELECT *
            FROM (
                SELECT e.*, d.category_name
                FROM competitions e
                LEFT JOIN categories d ON e.category_id = d.category_id
                UNION
                SELECT e.*, d.category_name
                FROM competitions e
                RIGHT JOIN categories d ON e.category_id = d.category_id
            ) AS combined
            where category_name = '{catagory_name}';
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        competition_specific_catagory_list = []
        for item in result:
            temp_dict = {
                'competition_name' : item[1],
                'category_name': item[6],
                'type': item[3],
                'gender': item[4]
            }
            competition_specific_catagory_list.append(temp_dict)
        return competition_specific_catagory_list
    except Exception as e:
        print("Unable to fetch double compitition list : ", e)
        return []

def competition_list_no_parent():
    try:
        query = f'''
             SELECT competition_name, category_name, gender, type                                    
                FROM (
                    SELECT e.*, d.category_name
                    FROM competitions e
                    LEFT JOIN categories d ON e.category_id = d.category_id
                    UNION
                    SELECT e.*, d.category_name
                    FROM competitions e
                    RIGHT JOIN categories d ON e.category_id = d.category_id
                )
                AS combined
                where parent_id = ''; 
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        competition_list_no_parent = []
        for item in result:
            temp_dict = {
                'competition_name' : item[0],
                'category_name': item[1],
                'type': item[3],
                'gender': item[2]
            }
            competition_list_no_parent.append(temp_dict)
        print(competition_list_no_parent)
        return competition_list_no_parent
    except Exception as e:
        print("Unable to fetch no parent competition compitition list : ", e)
        return []

def parent_competition_sub_competition():
    try:
        query = '''
            SELECT *
            FROM (
                SELECT e.*, d.category_name
                FROM competitions e
                LEFT JOIN categories d ON e.category_id = d.category_id
                UNION
                SELECT e.*, d.category_name
                FROM competitions e
                RIGHT JOIN categories d ON e.category_id = d.category_id
            ) AS combined;
        '''
        cursor =  server_cursor()
        cursor.execute(query=query)
        result = cursor.fetchall()
        competition_specific_catagory_list = []
        for item in result:
            temp_dict = {
                'competition_name' : item[1],
                'category_name': item[6],
                'type': item[3],
                'gender': item[4]
            }
            competition_specific_catagory_list.append(temp_dict)
        return competition_specific_catagory_list
    except Exception as e:
        print("Unable to fetch double compitition list : ", e)
        return []
12
competition_list_no_parent()
    