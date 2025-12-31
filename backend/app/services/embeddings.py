import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from typing import List, Tuple
import pickle
import os
from ..config import settings


class EmbeddingService:
    """Service for creating and managing text embeddings using FAISS"""
    
    def __init__(self):
        self.model_name = settings.embedding_model
        self.model = None
        self.index = None
        self.documents = []
        self.embeddings_dir = "embeddings"
        self.index_path = os.path.join(self.embeddings_dir, "faiss.index")
        self.docs_path = os.path.join(self.embeddings_dir, "documents.pkl")
        
        # Create embeddings directory if it doesn't exist
        os.makedirs(self.embeddings_dir, exist_ok=True)
        
        # Load model
        self._load_model()
        
        # Try to load existing index
        self._load_index()
    
    def _load_model(self):
        """Load the sentence transformer model"""
        try:
            self.model = SentenceTransformer(self.model_name)
            print(f"✓ Loaded embedding model: {self.model_name}")
        except Exception as e:
            print(f"✗ Error loading model: {e}")
            raise
    
    def _load_index(self):
        """Load existing FAISS index and documents if available"""
        if os.path.exists(self.index_path) and os.path.exists(self.docs_path):
            try:
                self.index = faiss.read_index(self.index_path)
                with open(self.docs_path, 'rb') as f:
                    self.documents = pickle.load(f)
                print(f"✓ Loaded existing index with {len(self.documents)} documents")
            except Exception as e:
                print(f"✗ Error loading index: {e}")
                self.index = None
                self.documents = []
    
    def _save_index(self):
        """Save FAISS index and documents to disk"""
        try:
            if self.index is not None:
                faiss.write_index(self.index, self.index_path)
                with open(self.docs_path, 'wb') as f:
                    pickle.dump(self.documents, f)
                print(f"✓ Saved index with {len(self.documents)} documents")
        except Exception as e:
            print(f"✗ Error saving index: {e}")
    
    def create_embeddings(self, texts: List[str]) -> np.ndarray:
        """Create embeddings for a list of texts"""
        if not texts:
            return np.array([])
        embeddings = self.model.encode(texts, show_progress_bar=False)
        return np.array(embeddings).astype('float32')
    
    def build_index(self, documents: List[dict]):
        """Build FAISS index from documents
        
        Args:
            documents: List of dicts with 'content', 'type', and 'id' keys
        """
        if not documents:
            print("⚠ No documents to index")
            self.index = None
            self.documents = []
            return
        
        # Extract text content
        texts = [doc['content'] for doc in documents]
        
        # Create embeddings
        embeddings = self.create_embeddings(texts)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)  # L2 distance
        self.index.add(embeddings)
        
        # Store documents
        self.documents = documents
        
        # Save to disk
        self._save_index()
        
        print(f"✓ Built index with {len(documents)} documents")
    
    def search(self, query: str, top_k: int = 3) -> List[Tuple[dict, float]]:
        """Search for similar documents
        
        Args:
            query: Search query text
            top_k: Number of results to return
            
        Returns:
            List of (document, distance) tuples
        """
        if self.index is None or len(self.documents) == 0:
            return []
        
        # Create query embedding
        query_embedding = self.create_embeddings([query])
        
        # Search
        top_k = min(top_k, len(self.documents))
        distances, indices = self.index.search(query_embedding, top_k)
        
        # Return documents with distances
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                results.append((self.documents[idx], float(distance)))
        
        return results
    
    def clear_index(self):
        """Clear the index and documents"""
        self.index = None
        self.documents = []
        
        # Remove files
        if os.path.exists(self.index_path):
            os.remove(self.index_path)
        if os.path.exists(self.docs_path):
            os.remove(self.docs_path)
        
        print("✓ Cleared index")


# Global instance
embedding_service = EmbeddingService()
