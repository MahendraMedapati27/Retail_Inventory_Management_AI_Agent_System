from pinecone import Pinecone, ServerlessSpec
from sentence_transformers import SentenceTransformer
import os
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class PineconeDB:
    def __init__(self):
        self.pc = None
        self.index = None
        self.index_name = os.getenv("PINECONE_INDEX_NAME", "retail-inventory")
        self.embedding_model = None
        self._initialized = False
    
    def _ensure_initialized(self):
        """Initialize client only when needed"""
        if not self._initialized:
            api_key = os.getenv("PINECONE_API_KEY")
            if not api_key:
                self.pc = None
                self.index = None
                self._initialized = True
                return
            try:
                self.pc = Pinecone(api_key=api_key)
                # Initialize embedding model lazily
                try:
                    self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
                except Exception as e:
                    print(f"Error loading embedding model: {e}")
                    self.embedding_model = None
                
                # Create index if it doesn't exist
                try:
                    existing_indexes = [idx.name for idx in self.pc.list_indexes()]
                    if self.index_name not in existing_indexes:
                        self.pc.create_index(
                            name=self.index_name,
                            dimension=384,  # all-MiniLM-L6-v2 dimension
                            metric='cosine',
                            spec=ServerlessSpec(cloud='aws', region='us-east-1')
                        )
                except Exception as e:
                    print(f"Error creating Pinecone index: {e}")
                
                # Access index
                try:
                    self.index = self.pc.Index(self.index_name)
                except Exception as e:
                    print(f"Error accessing Pinecone index: {e}")
                    self.index = None
                
                self._initialized = True
            except Exception as e:
                print(f"Error initializing Pinecone client: {e}")
                self.pc = None
                self.index = None
                self._initialized = True
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embeddings for text"""
        self._ensure_initialized()
        if not self.embedding_model:
            return []
        try:
            return self.embedding_model.encode(text).tolist()
        except Exception as e:
            print(f"Error embedding text: {e}")
            return []
    
    def upsert_product(self, product_id: str, product_data: Dict):
        """Store product information as vector"""
        self._ensure_initialized()
        if not self.index:
            return
        try:
            text = f"{product_data.get('name', '')} {product_data.get('category', '')} {product_data.get('description', '')}"
            embedding = self.embed_text(text)
            
            if embedding:
                self.index.upsert(vectors=[{
                    "id": product_id,
                    "values": embedding,
                    "metadata": product_data
                }])
        except Exception as e:
            print(f"Error upserting product: {e}")
    
    def semantic_search(self, query: str, top_k: int = 10) -> List[Dict]:
        """Semantic search for products"""
        self._ensure_initialized()
        if not self.index:
            return []
        try:
            query_embedding = self.embed_text(query)
            if not query_embedding:
                return []
            results = self.index.query(vector=query_embedding, top_k=top_k, include_metadata=True)
            return [{"id": match.id, "score": match.score, "metadata": match.metadata} 
                    for match in results.matches]
        except Exception as e:
            print(f"Error in semantic search: {e}")
            return []
    
    def store_forecast_pattern(self, pattern_id: str, pattern_data: Dict):
        """Store demand forecast patterns"""
        self._ensure_initialized()
        if not self.index:
            return
        try:
            text = f"Pattern: {pattern_data.get('description', '')} Season: {pattern_data.get('season', '')}"
            embedding = self.embed_text(text)
            
            if embedding:
                self.index.upsert(vectors=[{
                    "id": f"pattern_{pattern_id}",
                    "values": embedding,
                    "metadata": {**pattern_data, "type": "pattern"}
                }])
        except Exception as e:
            print(f"Error storing forecast pattern: {e}")
    
    def find_similar_patterns(self, query: str, top_k: int = 5) -> List[Dict]:
        """Find similar demand patterns"""
        self._ensure_initialized()
        if not self.index:
            return []
        try:
            query_embedding = self.embed_text(query)
            if not query_embedding:
                return []
            results = self.index.query(
                vector=query_embedding, 
                top_k=top_k, 
                filter={"type": {"$eq": "pattern"}},
                include_metadata=True
            )
            return [{"id": match.id, "score": match.score, "metadata": match.metadata} 
                    for match in results.matches]
        except Exception as e:
            print(f"Error finding similar patterns: {e}")
            return []

pinecone_db = PineconeDB()

