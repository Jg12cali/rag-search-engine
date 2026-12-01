import json, string

from .search_utils import clense_data, tokenizer

table = str.maketrans("", "", string.punctuation)


def search_and_print_data(query):

 results = []

 with open ("./data/movies.json", "r") as file:
  content = json.load(file)

 clean_query = clense_data(query)

 tokenized_query = tokenizer(clean_query)

 print(f">> {tokenized_query}")

 for query_token in tokenized_query:
 
  for movie in content["movies"]:
      
     tokenized_title = movie["title"].lower().translate(table).split()

     for title_token in tokenized_title:
         if query_token in title_token:
             results.append(movie["title"])
             break    

 count = 0

 cleansed_results = set(results)
 
 for result in cleansed_results:

     print(f"{count}: {result}")



       
       # count += 1
  
       # if count == 6:
       #     break
       # 
       # 
def func_dos():
    return "also worked"
         
     

     
     
     
 

