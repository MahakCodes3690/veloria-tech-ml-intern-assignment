import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb

# LOAD DATASET

print("\nLoading match dataset...")

df = pd.read_csv("match_data.csv")

print("\nDataset Loaded Successfully!")

print("\nDataset Preview:")
print(df.head())

# CONVERT MATCH RECORDS INTO SENTENCES

print("\nConverting match records into text sentences...")

documents = []

for index, row in df.iterrows():

    sentence = (
        f"{row['team1']} vs {row['team2']} "
        f"at {row['venue']} on {row['date']}. "
        f"{row['winner']} won. "
        f"Top scorer: {row['top_scorer']} "
        f"with {row['top_score']} runs."
    )

    documents.append(sentence)

print("\nGenerated Sentences:\n")

for doc in documents:
    print(doc)


# LOAD SENTENCE TRANSFORMER MODEL

print("\nLoading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("\nEmbedding model loaded successfully!")


# GENERATE VECTOR EMBEDDINGS

print("\nGenerating embeddings...")

embeddings = model.encode(
    documents
)

print("\nEmbeddings generated successfully!")

print(f"\nTotal Embeddings: {len(embeddings)}")


# CREATE CHROMADB CLIENT

print("\nCreating ChromaDB client...")

client = chromadb.Client()

collection = client.create_collection(
    name="cricket_matches"
)

print("\nChromaDB collection created successfully!")


# STORE DOCUMENTS AND EMBEDDINGS

print("\nStoring vectors in ChromaDB...")

for i in range(len(documents)):

    collection.add(
        documents=[documents[i]],
        embeddings=[embeddings[i].tolist()],
        ids=[str(i)]
    )

print("\nVectors stored successfully!")


# SEMANTIC SEARCH FUNCTION

def semantic_search(query, top_k=3):

    print("\n================================================")
    print("SEMANTIC SEARCH")
    print("================================================")

    print(f"\nUser Query: {query}")

    # GENERATE QUERY EMBEDDING

    query_embedding = model.encode(
        [query]
    )

    # SEARCH IN CHROMADB

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    # PRINT RESULTS

    print("\nTop Matching Results:\n")

    for i, document in enumerate(results["documents"][0]):

        print(f"{i + 1}. {document}")
        print()

# SAMPLE SEARCH QUERIES

semantic_search(
    "Show me matches where Australia won"
)

semantic_search(
    "Find matches with high scoring batsmen"
)

semantic_search(
    "Show matches played in Chennai"
)


# CUSTOM USER QUERY

while True:

    user_query = input(
        "\nEnter your search query (or type exit): "
    )

    if user_query.lower() == "exit":
        break

    semantic_search(user_query)

print("\nSemantic Search Project Completed Successfully.")

