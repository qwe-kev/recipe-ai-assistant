from flask import Flask, request, jsonify
import chromadb
from sentence_transformers import SentenceTransformer

app = Flask(__name__)

# Initialize ChromaDB
print("Loading embedding model...")
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
print("Connecting to ChromaDB...")
client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_collection("recipes")
print("✓ Server ready!")

@app.route('/api/v1/heartbeat', methods=['GET'])
def heartbeat():
    return jsonify({"status": "ok"})

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    question = data.get('question', '')
    n_results = data.get('n_results', 3)
    
    # Generate embedding
    query_embedding = embedding_model.encode(question).tolist()
    
    # Query ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='localhost', port=8000, debug=True)
