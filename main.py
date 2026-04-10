import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms import community

df = pd.read_csv("cleaned_trade_data.csv")
df = df[df["TradeValue in 1000 USD"] > 50000]

G = nx.Graph()

for _, row in df.iterrows():
    country1 = row["ReporterName"]
    country2 = row["PartnerName"]
    weight = row["TradeValue in 1000 USD"]
    G.add_edge(country1, country2, weight=weight)

print("Nombre de noeuds :", G.number_of_nodes())
print("Nombre d'arêtes :", G.number_of_edges())

degree_dict = dict(G.degree())
top_countries = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)

print("\nTop 10 pays les plus connectés :")
for country, degree in top_countries[:10]:
    print(country, ":", degree)

centrality = nx.degree_centrality(G)
top_central = sorted(centrality.items(), key=lambda x: x[1], reverse=True)

print("\nTop 10 pays les plus influents :")
for country, score in top_central[:10]:
    print(country, ":", round(score, 3))

communities = community.greedy_modularity_communities(G)

print("\nNombre de communautés :", len(communities))

color_map = {}

for i, com in enumerate(communities):
    for node in com:
        color_map[node] = i

colors = [color_map[node] for node in G.nodes()]

plt.figure(figsize=(12,10))
pos = nx.spring_layout(G, k=0.3)

node_sizes = [G.degree(n)*20 for n in G.nodes()]

nx.draw(G, pos,
        node_color=colors,
        node_size=node_sizes,
        edge_color='gray',
        alpha=0.6,
        with_labels=False,
        cmap=plt.cm.tab10)

plt.title("Réseau des relations commerciales avec détection de communautés", fontsize=14)
plt.savefig("graphe_complet.png", dpi=300)
plt.show()

top_nodes = [country for country, _ in top_countries[:20]]
G_sub = G.subgraph(top_nodes)

plt.figure(figsize=(12,10))
pos = nx.spring_layout(G_sub, k=0.5)

nx.draw(G_sub, pos,
        node_size=300,
        node_color="skyblue",
        edge_color="gray",
        with_labels=True,
        font_size=8)

plt.title("Sous-graphe des pays les plus connectés", fontsize=14)
plt.savefig("graphe_top20.png", dpi=300)
plt.show()