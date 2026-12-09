#### entry point for the travel recommender app


# import recommend function
from recommender.keyword_recommender import recommend

# get user input
user_input = input("Where would you like to go and what do you want to do? ")

# provide recommendations
recs = recommend(user_input)

# display recommendations to user, displaying city, country and match score
print("\nTop Recommendations:\n")

for city, country, score, description, budget, region in recs[['City', 'Country', 'match_score', 'short_description', 'budget_level', 'region']].values:
    print(f"{city}, {country}")
    print(f"Match Score: {score:.3f}")
    print(f"Description: {description}")
    print(f"Budget: {budget}")
    print(f"Region: {region}")
    print("-" * 50)



