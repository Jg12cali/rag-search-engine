import string

table = str.maketrans("", "", string.punctuation)


def clense_data(user_query):

    return user_query.lower().translate(table)



def tokenizer(input):
    return input.split()
    





    

    