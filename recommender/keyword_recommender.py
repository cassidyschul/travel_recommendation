#### stage 1 recommender ####
# Uses keyword matching to parse the user's input and convert into a preference vector to compare against all destinations using cosine similiarity

import os
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# get file path for travel_recommendation repo
base_directory = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# load feature columns and load to list
feature_columns = np.load(os.path.join(base_directory, 'feature_columns.npy')).tolist()


# load data and convert values to 32-bit float 
X = pd.DataFrame(np.load(os.path.join(base_directory, 'X_features.npy')).astype(np.float32), columns = feature_columns)


# load destinations
destinations = pd.read_csv(os.path.join(base_directory, 'destinations.csv'))


# define category features for comparison (remove unwanted columns)
category_features = ['culture', 'adventure', 'nature', 'beaches', 'nightlife', 'cuisine', 'wellness', 'urban', 'seclusion']
X_features = X[category_features]


# single words that signal each category
keywords = {
    'culture':   ['culture', 'history', 'historic', 'museum', 'museums', 'art', 'architecture', 'sculptures', 'tours'],
    'adventure': ['adventure', 'hiking', 'hike', 'diving', 'climbing', 'outdoor', 'outdoors', 'cliffs', 'explore'],
    'nature':    ['nature', 'mountain', 'mountains', 'forest', 'wildlife', 'scenic', 'waterfall', 'jungle'],
    'beaches':   ['beach', 'beaches', 'surf', 'island', 'islands', 'swim', 'coast', 'swimming', 'tan', 'sand', 'ocean', 'tropical', 'breeze'],
    'nightlife': ['nightlife', 'party', 'bar', 'bars', 'club', 'clubs', 'beer', 'drinks', 'dancing', 'music'],
    'cuisine':   ['food', 'cuisine', 'restaurant', 'restaurants', 'eat', 'foodie', 'wine', 'flavors'],
    'wellness':  ['wellness', 'spa', 'relax', 'relaxing', 'yoga', 'retreat', 'meditation', 'restorative'],
    'urban':     ['city', 'urban', 'shopping', 'shop', 'transit', 'crowded', 'skyscraper', 'bustling', 'markets'],
    'seclusion': ['quiet', 'secluded', 'remote', 'peaceful', 'rural', 'tranquil']
}

# negation words
negation_keywords = ['no', 'not', 'without', 'dont', "don't", 'doesnt', "doesn't", 'avoid']

def is_negated(words, i, range = 3):
    # if negation word occurs three words before keyword in position i = True
    for prev_word in words[max(0, i - range):i]:
        if prev_word in negation_keywords:
            return True
    return False

# count keywords in user input (9 numbers) 
def parse_inputs(text):
    text = text.lower()
    for ch in ',.!?;:':
        text = text.replace(ch, ' ')
    words = text.split()

    preferences = []
    for category in category_features:
        count = 0
        for i, word in enumerate(words):
            if word in keywords[category] and not is_negated(words, i):
                count += 1
        preferences.append(count)
    return np.array(preferences, dtype=np.float32)


# words that signal budget value
budget_keywords = {
    0.0: ['cheap', 'affordable', 'budget', 'inexpensive'],
    0.5: ['mid-range', 'moderate', 'standard', 'midrange', 'mid-tier'],
    1.0: ['luxury', 'luxurious', 'expensive', 'upscale', 'splurge']
}

# look for budget keywords in input
def parse_budget(text):
    text = text.lower()
    for ch in ',.!?;:':
        text = text.replace(ch, ' ')
    words = text.split()

    found = []
    for budget_level, level_words in budget_keywords.items():
        for word in words:
            if word in level_words:
                found.append(budget_level)

    # only filter data if one level was used
    if len(set(found)) == 1:
        return found[0]
    return None

# words that signal region
region_keywords = {
    'europe':        ['european', 'europe', 'scandinavia', 'scandinavian', 'nordic', 'balkans', 'baltic'],
    'asia':          ['asian', 'asia', 'himalayas'],
    'africa':        ['african', 'africa', 'sahara', 'sub-saharan'],
    'north america': ['north america', 'caribbean', 'central america', 'canada', 'mexico', 'usa', 'united states'],
    'south america': ['south america', 'latin america', 'patagonia', 'amazon'],
    'oceania':       ['oceania', 'australia', 'australian', 'new zealand', 'hawaii', 'polynesia', 'south pacific'],
    'middle_east':   ['middle east', 'middle eastern', 'arabic', 'arabian'],
}

def parse_region(text):
    text = text.lower()
    for ch in ',.!?;:':
        text = text.replace(ch, ' ')

    # single spaces - allows for phrase matching (south america)
    text = ' ' + ' '.join(text.split()) + ' '

    found = []
    for region, phrases in region_keywords.items():
        for phrase in phrases:
            if ' ' + phrase + ' ' in text and region not in found:
                found.append(region)
    return found



def recommend(user_input, top_n=5):
    preferences = parse_inputs(user_input)
    budget = parse_budget(user_input)
    regions = parse_region(user_input)

    # no keywords found, return empty table
    if preferences.sum() == 0:
        print("No travel preferences found.")
        empty = destinations.head(0).copy()
        empty['match_score'] = []
        return empty

    # compare the query (1 x 9)
    scores = cosine_similarity(preferences.reshape(1,-1), X_features.values)[0]

    results = destinations.copy()
    results['match_score'] = scores
    
    if budget is not None:
        keep = np.isclose(X['budget_numeric'].values, budget)
        results = results[keep]

    if len(regions) > 0:
        results = results[results['region'].isin(regions)]


    return results.sort_values(['match_score', 'City'], ascending=[False, True]).head(top_n)

    

