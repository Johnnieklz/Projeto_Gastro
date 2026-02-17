import supabase
from supabase.client import Client

def create_recipe(data):
    return supabase.table('recipes').insert(data).execute()

