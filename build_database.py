import chromadb
from sentence_transformers import SentenceTransformer
import json
from tqdm import tqdm  # For progress bar

def load_embedding_model():
    """Load sentence transformer model for embeddings"""
    print("Loading embedding model (this may take a minute first time)...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("✓ Model loaded\n")
    return model

def setup_chromadb():
    """Initialize ChromaDB client and collection"""
    print("Setting up ChromaDB...")
    
    # Create persistent client (data saved to disk)
    client = chromadb.PersistentClient(path="./chroma_data")
    
    # Delete existing collection if it exists (for fresh start)
    try:
        client.delete_collection("recipes")
        print("✓ Deleted old collection")
    except:
        pass
    
    # Create new collection
    collection = client.create_collection(
        name="recipes",
        metadata={"hnsw:space": "cosine"}  # Use cosine similarity
    )
    print("✓ Created new collection\n")
    
    return client, collection

def load_recipes_to_db(collection, embedding_model):
    """Load recipes from JSON into ChromaDB"""
    
    # Load recipes
    with open('data/recipes.json', 'r', encoding='utf-8') as f:
        recipes = json.load(f)
    
    print(f"Loading {len(recipes)} recipes into database...")
    
    # Process each recipe
    for recipe in tqdm(recipes):
        # Generate embedding
        embedding = embedding_model.encode(recipe['text']).tolist()
        
        # Add to database
        collection.add(
            documents=[recipe['text']],
            embeddings=[embedding],
            ids=[recipe['id']],
            metadatas=[{
                'name': recipe['name'],
                'category': recipe['category'],
                'cuisine': recipe['cuisine']
            }]
        )
    
    print(f"\n✓ Successfully loaded {len(recipes)} recipes!")
    return len(recipes)

def test_query(collection, embedding_model):
    """Test the database with a sample query"""
    print("\n" + "="*50)
    print("Testing database with sample query...")
    print("="*50)
    
    test_question = "chicken recipes"
    print(f"\nQuery: '{test_question}'")
    
    # Generate query embedding
    query_embedding = embedding_model.encode(test_question).tolist()
    
    # Search database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )
    
    print(f"\nTop 3 results:")
    for i, (doc, metadata) in enumerate(zip(results['documents'][0], results['metadatas'][0]), 1):
        print(f"\n{i}. {metadata['name']} ({metadata['category']})")
        print(f"   Cuisine: {metadata['cuisine']}")

if __name__ == "__main__":
    # Load embedding model
    embedding_model = load_embedding_model()
    
    # Setup database
    client, collection = setup_chromadb()
    
    # Load recipes
    count = load_recipes_to_db(collection, embedding_model)
    
    # Test it
    test_query(collection, embedding_model)
    
    print("\n✓ Database ready! You can now run the chat assistant.")
