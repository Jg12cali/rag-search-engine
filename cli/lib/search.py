import json, string

from .search_utils import clense_data

table = str.maketrans("", "", string.punctuation)


def search_and_print_data(query):

 results = []

 with open ("./data/movies.json", "r") as file:
  content = json.load(file)

 clean_query = clense_data(query)
 print(clean_query)
 
 for movie in content["movies"]:
     if clean_query in movie["title"].lower().translate(table):
         results.append(movie)

 count = 0

 for result in results:
     
     count += 1

     if count == 6:
         break

     print(f"{count}: {result["title"]}")
         
     

     
     
     
 

