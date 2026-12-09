import os
import numpy as np
import pandas as pd

from recommender.keyword_recommender import recommend, destinations

K = 5 

# determine precision of top 5 recommendations
def precision_at_k(recommend, relevant, k):
    top_k = recommend[:k]
    hits = 0
    for city in top_k:
        if city in relevant:
            hits += 1
    return hits / k

test_queries = pd.read_csv('tests/queries.csv', encoding='utf-8')

# add relevant to dataframe, convert string to list

relevant = []

for cities_string in test_queries['relevant_cities']:
    pieces = cities_string.split(',')
    cities = []
    for city in pieces:
        cities.append(city.strip())
    relevant.append(cities)

test_queries['relevant'] = relevant

# testing precision

query_text = "beach and relaxing"

recs = recommend(query_text, top_n=K)
recommended = recs['City'].tolist()
matching_row = test_queries[test_queries['Query'] == query_text]  
relevant_cities = matching_row['relevant'].iloc[0]  

print("Returned")
print(recommended)
print("Expected")
print(relevant_cities)
print("Hits")
hits = []
for city in recommended:
    if city in relevant_cities:
        hits.append(city)
print(hits)
print(precision_at_k(recommended, relevant_cities, K))