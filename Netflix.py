import pandas as pd 
import matplotlib.pyplot as plt 

df = pd.read_csv("netflix_titles.csv", encoding="latin1")
df = df.dropna(subset=['type','release_year','rating','country','duration'])


type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts, color=('red','blue'))
plt.title("Movies and Shows Number on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig('No of Shows Vs Movies.jpeg', dpi=300)
plt.show()


rating_counts = df['rating'].value_counts()
plt.figure(figsize=(6,6))
plt.pie(rating_counts, labels=rating_counts.index, autopct='%1.1f%%', startangle=90)
plt.title("Percentage of Content Rating on Netflix")
plt.tight_layout()
plt.savefig('Content Rating on Netflix.jpeg', dpi=300)
plt.show()


movie_df = df[df['type']=='Movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace('min','',regex=True).astype(int)
plt.figure(figsize=(8,5))
plt.hist(movie_df['duration_int'], bins=30, color='magenta', edgecolor='black')
plt.title("Distribution of Movie Duration")
plt.xlabel("Duration (min)")
plt.ylabel("Number of Movies")
plt.tight_layout()
plt.savefig('Distribution of Movies.jpeg', dpi=300)
plt.show()


release_counts = df['release_year'].value_counts().sort_index()
plt.scatter(release_counts.index, release_counts.values, color='red')
plt.title("Release Year Vs No of Movies")
plt.xlabel("Release Year")
plt.ylabel("No of Movies")
plt.tight_layout()
plt.savefig('Release Movies in Year.jpeg', dpi=300)
plt.show()


country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.bar(country_counts.index, country_counts.values, color='violet')
plt.title("Top 10 Countries with No. of Shows")
plt.xlabel("No. of Shows")
plt.ylabel("Countries")
plt.tight_layout()
plt.savefig('Top 10 Countries with No. of Shows.jpeg', dpi=300)
plt.show()

content_by_year = df.groupby(['release_year','type']).size().unstack().fillna(0)

fig, ax = plt.subplots(1, 2, figsize=(12,5))

ax[0].plot(content_by_year.index, content_by_year['Movie'], color='red')
ax[0].set_title("Movies Released Per Year")
ax[0].set_xlabel('Year')
ax[0].set_ylabel("Movies")


ax[1].plot(content_by_year.index, content_by_year['TV Show'], color='orange')
ax[1].set_title("TV Shows Released Per Year")
ax[1].set_xlabel('Year')
ax[1].set_ylabel("TV Shows")


fig.suptitle("Comparison of Movies and TV Shows per Year")

plt.tight_layout()
plt.savefig("Comparison of Movies and TV Shows.jpeg", dpi=300)
plt.show()
