# Travel Recommendation System

<p align="center">
  <img
    src="images/travel_banner.jpg"
    width="100%"
    alt="Travel Recommendation Banner"
  />
</p>


*A preference-based travel recommendation system that helps users discover potential destinations based on their inputs.*

## Project Overview

Choosing a travel destination can be overwhelming, especially when there are so many places to visit and different factors to consider. This project aims to simplify the decision-making process by developing a travel recommendation system.

The system allows users to describe the type of vacation they are looking for based on their preferred activities, location, and budget. Using these preferences, the recommendation engine evaluates destinations and identifies those that most closely align with the user's preferences.

The goal is to develop an interactive application where users can enter their travel preferences through a simple interface and receive a ranked list of recommended destinations.

## Project Objectives

- Develop a structured dataset of travel destinations and their associated characteristics (budget, keyword categories, location, etc.).
- Explore and prepare destination data for use in a recommendation model.
- Translate user preferences into a format that can be compared against destination features.
- Implement a similarity-based recommendation algorithm to identify relevant destinations.
- Rank destinations based on how closely they match user preferences.
- Explore opportunities to deploy the recommendation system through an interactive application.


## Data Sources

The destination dataset was compiled from multiple publicly available datasets sourced from [Kaggle](https://www.kaggle.com/). These datasets provided information on destination characteristics, travel categories, geographic locations, and budget levels.

The original datasets were cleaned, transformed, and integrated into a consolidated dataset to support the recommendation engine.
## How It Works

![alt text](image.png)

The recommendation system follows a data-driven approach to match user preferences with destination characteristics.

1. **User Input:** Users describe their ideal vacation, including preferred activities, budget, and general location.
2. **Preference Processing:** The system processes the user's input and converts relevant preferences into numerical features.
3. **Similarity Scoring:** The recommendation engine compares the user's preference profile against destination feature profiles using cosine similarity.
4. **Destination Ranking:** Destinations are ranked according to their similarity scores.
5. **Recommendations:** The system returns a list of destinations with relevant information, including location, match score, description, budget level, and region.

## Recommendation Methodology

The initial recommendation engine uses keyword-based preference extraction and cosine similarity to identify destinations that align with user input.

### Feature Preparation (feature_preparation.py)

The cleaned and merged dataset is transformed in preparation for the recommendation algorithm (cosine similitarity). 

The feature preparation process includes:
- Feature Selection: Selects nine travel categories to represent user vacation preferences
- Budget Mapping: Maps categorical budget levels to numerical values (1-3)
- Missing Value Handling: Identifies null values and replaces them with the median value in the corresponding column
- Normalization: Applies Min-Max normalization to features to reduce disproportionate influence
- Region Encoding: Applies one-hot encoding to geographic regions

#### Travel Preference Categories
- Culture
- Adventure
- Nature
- Beaches
- Nightlife
- Cuisine
- Wellness
- Urban experiences
- Seclusion

#### Budget Categories
- Luxury
- Mid-range
- Budget

#### Geographic Regions
- Africa
- Asia
- Europe
- North America
- Oceania
- South America

These features help represent the characteristics of each destination and provide a structured way to compare destinations against user preferences.

### Preference Matching and Similarity Scoring (keyword_recommender.py)

#### Keyword Matching

Keywords associated with each travel preference category are used to identify the user's vacation interested from their input. The recommender counts the occurance of matching keywords and converts them into a numerical preference vector to represent the user's travel preferences. 

#### Budget and Region Filtering

Budget-related keywords are mapped to corresponding normalized budget values established during feature preparation. If the user specifies a single budget level, recommendations are filtered to include destinations within that level. If multiple budget levels are detected, no budget filter is applied. 

Region names and related keywords are also mapped to their corresponding geographic regions. When a region is identified in the user's input, recommends are filtered to include destinations within the specified region(s)

#### Cosine Similarity and Recommendation Ranking

Cosine similarity compares the user's preference vector against the travel category features of each destination's feature vector to calculate a similarity score. The scores represent how closely each destination aligns with the user's preferences. 

After the similarity scores are calculated, the budget and region filters are applied (when applicable). The destinations are sorted by score and the highest ranking cities are returned as recommendations. 

If no recognized travel preference category keywords are detected in the user's input, the recommender returns no recommendations. 

## Technologies

| Technology | Description |
|:---|:---|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Core programming language used to develop the recommendation engine and data processing workflows. |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Data cleaning, manipulation, and preparation. |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) | Numerical operations and feature matrix representation. |
| ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) | Similarity-based recommendation techniques. |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square&logo=plotly&logoColor=white) | Data visualization and exploratory data analysis. |
| ![Seaborn](https://img.shields.io/badge/Seaborn-76B900?style=flat-square&logo=python&logoColor=white) | Statistical visualizations and data exploration. |

