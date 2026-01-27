import requests
import json
from sqlalchemy import create_engine, Float, String, Integer, DateTime, TypeDecorator, BIGINT
import pandas as pd 
from dotenv import load_dotenv
import os


load_dotenv('dev.env')
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

SPORTSRADAR_API_URL=os.getenv('SPORTSRADAR_API_URL')
SPORTSRADAR_API_KEY = os.getenv("SPORTSRADAR_API_KEY")

engine = create_engine(f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@localhost/{DB_NAME}')

def get_api_data(api_url):
    url = api_url
    headers = {"accept": "application/json"}
    params = {"api_key": SPORTSRADAR_API_KEY}
    try:
        response = requests.get(url, headers=headers, params=params)
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

################ Complex Data #####################
complex_data = get_api_data(f'{SPORTSRADAR_API_URL}/complexes.json').get('complexes')

final_complex_table_data = []
final_venue_table_data = []

for data in complex_data:
    complex_table_data  = {
        'complex_id' : data['id'],
        'complex_name' : data['name']
    }
    for item in data.get('venues', []):
        venue_table_data = {
            'venue_id': item['id'],
            'venue_name': item['name'],
            'city_name': item['city_name'],
            'country_name': item['country_name'],
            'country_code': item['country_code'],
            'timezone': item['timezone'],
            'complex_id': data['id'],
        }
        final_venue_table_data.append(venue_table_data) 

    final_complex_table_data.append(complex_table_data)

complex_table_df = pd.DataFrame(final_complex_table_data)
venue_table_df = pd.DataFrame(final_venue_table_data)

complex_table_df.to_sql(
    name = 'complexes',
    con = engine,
    if_exists = 'append',
    index = False,
    dtype = {
        'complex_id' : String(50),
        'complex_name' : String(100)
    }
)

venue_table_df.to_sql(
    name = 'venues',
    con = engine,
    if_exists = 'append',
    index = False,
    dtype = {
        'venue_id': String(50),
        'venue_name': String(100),
        'city_name': String(100),
        'country_name': String(100),
        'country_code': String(3),
        'timezone': String(100),
        'complex_id': String(50),
    }
)

##############  Compitition Data #####################
compitition_data = get_api_data(f'{SPORTSRADAR_API_URL}/competitions.json').get('competitions')


final_catagory_table_data = []
final_compitition_table_data = []

for data in compitition_data:
    compitition_data = {
        'competition_id' : data['id'] ,
        'competition_name' : data['name'] ,
        'parent_id' : data.get('parent_id', '') ,
        'type' : data.get('type', ''),
        'gender' : data.get('gender', ''),
        'category_id' : data['category']['id'],
    }
    catagory_data = {
        'category_id': data['category']['id'],
        'category_name': data['category']['name']
    }
    final_compitition_table_data.append(compitition_data)

    if catagory_data not in final_catagory_table_data:
        final_catagory_table_data.append(catagory_data) 

final_catagory_df = pd.DataFrame(final_catagory_table_data)
final_compitition_df = pd.DataFrame(final_compitition_table_data)


final_catagory_df.to_sql(
    name= 'categories',
    con= engine,
    if_exists='append',
    index = False,
    dtype = {
        'category_id': String(50),
        'category_name': String(100)
    }
)

final_compitition_df.to_sql(
    name = 'competitions',
    con = engine,
    if_exists = 'append',
    index = False,
    dtype = {
        'competition_id' : String(50),
        'competition_name': String(100),
        'parent_id': String(50),
        'type': String(20),
        'gender': String(10),
        'category_id': String(50)
    }
)


################## Ranking Data ###################
ranking_data = get_api_data(f'{SPORTSRADAR_API_URL}/double_competitors_rankings.json').get('rankings')

final_competitors_data = []
final_competitors_ranking_data = []
competitor_ids = set()

for data in ranking_data:
    for item in data['competitor_rankings']:
        competitors_data = {
            'competitor_id' : item['competitor'].get('id', ''),
            'name' : item['competitor'].get('name', ''),
            'country' : item['competitor'].get('country', ''),
            'country_code' : item['competitor'].get('country_code', ''),
            'abbreviation' : item['competitor'].get('abbreviation', ''),
        }
        competitors_ranking_data = {
            'competitor_rank' : item.get('rank', ''),
            'movement' : item.get('movement', ''),
            'points' : item.get('points', ''),
            'competitions_played' : item.get('competitions_played', ''),
            'competitor_id': item['competitor'].get('id', ''),
        }
        if item['competitor'].get('id', '') not in competitor_ids:
            competitor_ids.add(item['competitor'].get('id', ''))
            final_competitors_data.append(competitors_data)
        final_competitors_ranking_data.append(competitors_ranking_data)

final_competitors_df = pd.DataFrame(final_competitors_data)
final_competitors_ranking_df = pd.DataFrame(final_competitors_ranking_data)

final_competitors_df.to_sql(
    name =  'competitors',
    con = engine,
    index = False,
    if_exists = 'append',
    dtype = {
        'competitor_id' : String(50),
        'name' : String(100),
        'country' : String(100),
        'country_code' : String(3),
        'abbreviation' : String(10),
    } 
)

final_competitors_ranking_df.to_sql(
    name = 'competitor_rankings',
    index = False,
    if_exists = 'append',
    con = engine,
    dtype = {
        'competitor_rank' : Integer,
        'movement' : Integer,
        'points' : Integer,
        'competitions_played' : Integer,
        'competitor_id': String(50),
    }
)


