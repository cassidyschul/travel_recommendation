import os
import numpy as np
import pandas as pd

from recommender.keyword_recommender import recommend, destinations

K = 5 

# determine precision of recommendations
def precision_at_k(recommended, relevant, k):
    top_k = recommended[:k]
    hits = 0
    for city in top_k:
        if city in relevant:
            hits += 1
    return hits / k

# determine NDCG (Normalized Discounted Cumiliative Gain)

def ndcg_at_k(recommended, relevant, k):
    dcg = 0.0
    for rank, city in enumerate(recommended[:k], start=1):
        if city in relevant: 
            dcg += 1 / np.log2(rank + 1)

    # ideal dcg, calculates the best possible score with all relevant cities ranked first
    n_ideal = min(len(relevant), k)
    idcg = 0.0
    for rank in range(1, n_ideal + 1):
        idcg += 1 / np.log2(rank + 1)

    if idcg == 0:
        return 0.0
    return dcg / idcg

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

precision_scores = []
ndcg_scores = []
rows = []

for _, row in test_queries.iterrows():
    query_text = row['Query']
    relevant_cities = row['relevant']

    print ("Query: ", query_text)

    recs = recommend(query_text, top_n=K)
    recommended = recs['City'].tolist()

    # cities that appear on both recommend and relevant
    hits = []
    for city in recommended:
        if city in relevant_cities:
            hits.append(city)

    precision = precision_at_k(recommended, relevant_cities, K)
    ndcg = ndcg_at_k(recommended, relevant_cities, K)
    precision_scores.append(precision)
    ndcg_scores.append(ndcg)

    # save precision and ndcg values
    rows.append({
        'query': query_text, 
        f'precision at {K}': round(precision,3),
        f'ndcg at {K}': round(ndcg, 3),
        'returned': ' | '.join(recommended),
        'expected': ' | '.join(relevant_cities)
    })


    print("Returned (from keyword recommender): ", recommended)
    print("Expected (from test query): ", relevant_cities)
    print("Hits: ", hits)
    print(f"Precision@{K}: {precision: .2f}     NDCG@{K}: {ndcg: .2f}")
    print("-" * 60)

print(f"Average Precision @ {K}: {np.mean(precision_scores): .3f}")
print(f"Average NDCG @ {K}: {np.mean(ndcg_scores): .3f}")


# save average values
rows.append({
    'query': 'AVERAGE',
        f'average precision at {K}': round(np.mean(precision_scores), 3),
        f'average ndcg at {K}': round(np.mean(ndcg_scores), 3),
        'returned': '',
        'expected': ''

})

run_name = 'baseline_keyword'
os.makedirs('results', exist_ok=True)
pd.DataFrame(rows).to_csv(f'results/{run_name}.csv', index= False, encoding='utf-8')
print(f'Saved to results/{run_name}.csv')


