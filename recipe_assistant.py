import chromadb
from sentence_transformers import SentenceTransformer
import ollama

class RecipeAssistant:
    def __init__(self):
        """Initialize the recipe assistant"""
        print("🍳 Starting Recipe AI Assistant...")
        print("Loading components...\n")
        
        # Load embedding model
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✓ Embedding model loaded")
        
        # Connect to ChromaDB
        client = chromadb.PersistentClient(path="./chroma_data")
        self.collection = client.get_collection("recipes")
        print("✓ Database connected")
        
        # Set LLM model
        self.llm_model = 'llama3.2:3b'
        print("✓ LLM ready\n")
    
    def search_recipes(self, query, n_results=3):
        """Search for relevant recipes"""
        # Convert query to embedding
        query_embedding = self.embedding_model.encode(query).tolist()
        
        # Search database
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return results
    
    def generate_answer(self, question, context_recipes):
        """Generate answer using LLM with context"""
        
        # Build context from retrieved recipes
        context = "\n\n---\n\n".join(context_recipes)
        
        # Create prompt
        prompt = f"""You are a helpful cooking assistant. Answer the user's question based on the recipes provided below.

Available Recipes:
{context}

User Question: {question}

Instructions:
- Answer naturally and conversationally
- Cite specific recipe names when relevant
- If asked for recommendations, suggest 2-3 options
- If the recipes don't contain the answer, say so politely

Answer:"""
        
        # Generate response
        response = ollama.chat(
            model=self.llm_model,
            messages=[{'role': 'user', 'content': prompt}]
        )
        
        return response['message']['content']
    
    def ask(self, question):
        """Main method to ask questions"""
        print(f"\n🔍 Searching recipes...")
        
        # Retrieve relevant recipes
        results = self.search_recipes(question, n_results=3)
        
        if not results['documents'][0]:
            return "Sorry, I couldn't find any relevant recipes in my database."
        
        # Show what was found
        print(f"📚 Found {len(results['documents'][0])} relevant recipes")
        
        # Generate answer
        print(f"🤔 Thinking...\n")
        answer = self.generate_answer(question, results['documents'][0])
        
        return answer
    
    def chat(self):
        """Interactive chat loop"""
        print("="*60)
        print("🍳 RECIPE AI ASSISTANT")
        print("="*60)
        print("\nAsk me anything about recipes!")
        print("Examples:")
        print("  - What chicken recipes do you have?")
        print("  - I need a vegetarian meal idea")
        print("  - Show me Italian desserts")
        print("  - What can I make with pasta?")
        print("\nType 'quit' or 'exit' to end the conversation.\n")
        print("="*60 + "\n")
        
        while True:
            # Get user input
            user_input = input("You: ").strip()
            
            # Check for exit
            if user_input.lower() in ['quit', 'exit', 'q', 'bye']:
                print("\n👋 Thanks for using Recipe AI Assistant. Happy cooking!")
                break
            
            # Skip empty input
            if not user_input:
                continue
            
            # Get answer
            try:
                answer = self.ask(user_input)
                print(f"\nAssistant: {answer}\n")
            except Exception as e:
                print(f"\n❌ Error: {e}\n")

if __name__ == "__main__":
    # Create assistant
    assistant = RecipeAssistant()
    
    # Start chat
    assistant.chat()
