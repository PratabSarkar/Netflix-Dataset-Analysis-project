import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Netflix Dataset Project/datalab_export_2025.csv")

df = df.dropna(subset=['type','release_year','rating','country','duration'])

type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values, color=['skyblue','orange'])
plt.title("Number of Movies VS TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("Netflix Dataset Project/movies_vs_tvshows.png")
# plt.show()



rating_counts = df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=90 )
plt.title("Percentage of content ratings")
plt.tight_layout()
plt.savefig("Netflix Dataset Project/content_ratings_pie.png")
# plt.show()



movie_df = df[df['type']=='Movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace('min','').astype(int)

plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'], bins=30, color='orange',edgecolor='black')
plt.title("Distribution of Movie Duration")
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of Movies")
plt.grid()
plt.tight_layout()
plt.savefig("Netflix Dataset Project/movie_duration_histogram.png")
# plt.show()


release_counts = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_counts.index, release_counts.values, color='red')
plt.title("Release year Vs No. of shows")
plt.xlabel("Release Year")
plt.ylabel("Number of Shows")
plt.tight_layout()
plt.savefig("Netflix Dataset Project/release_year_Scatter.png")
# plt.show()


country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index, country_counts.values, color='orange')
plt.title("Top 10 countries by number of shows")
plt.xlabel("Number of Shows")
plt.ylabel("Coutry")
plt.tight_layout()
plt.savefig("Netflix Dataset Project/top10_countries_shows.png")
# plt.show()



content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)
fig, ax = plt.subplots(1,2, figsize=(12,5))

# first subplot:movies
ax[0].plot(content_by_year.index, content_by_year['Movie'], color='blue')
ax[0].set_title("Movies released per year")
ax[0].set_xlabel('Year')
ax[0].set_ylabel("Number of Movies")

# secont subplot:TV shows
ax[0].plot(content_by_year.index, content_by_year['TV Show'], color='orange')
ax[0].set_title("TV shows released per year")
ax[0].set_xlabel('Year')
ax[0].set_ylabel("Number of Movies")

fig.suptitle("Comparion of Movies and TV Shows Released Over Year")

plt.tight_layout()
plt.savefig("Netflix Dataset Project/movies_tv_shows_comparison.png")
plt.show()