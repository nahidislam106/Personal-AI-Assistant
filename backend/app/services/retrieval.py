from typing import List, Dict
from .embeddings import embedding_service


class RetrievalService:
    """Service for retrieving relevant context and generating responses"""
    
    def __init__(self):
        self.embedding_service = embedding_service
    
    def retrieve_context(self, query: str, top_k: int = 3) -> tuple[List[str], List[str]]:
        """Retrieve relevant context for a query
        
        Args:
            query: User's query
            top_k: Number of context pieces to retrieve
            
        Returns:
            Tuple of (context_list, sources_list)
        """
        # Search for similar documents
        results = self.embedding_service.search(query, top_k)
        
        if not results:
            return [], []
        
        contexts = []
        sources = set()
        
        for doc, distance in results:
            contexts.append(doc['content'])
            sources.add(doc['type'])
        
        return contexts, list(sources)
    
    def generate_response(self, query: str, contexts: List[str], sources: List[str]) -> str:
        """Generate a response based on query and retrieved contexts
        
        Args:
            query: User's query
            contexts: Retrieved context pieces
            sources: Data sources used
            
        Returns:
            Generated response string
        """
        query_lower = query.lower()
        
        # If no context, return a fallback response
        if not contexts:
            return self._fallback_response(query)
        
        # Build response based on contexts
        if any(keyword in query_lower for keyword in ['who are you', 'tell me about yourself', 'introduce']):
            return self._build_introduction(contexts)
        
        elif any(keyword in query_lower for keyword in ['education', 'degree', 'study', 'university', 'college']):
            return self._build_education_response(contexts)
        
        elif any(keyword in query_lower for keyword in ['project', 'built', 'worked on', 'portfolio']):
            return self._build_projects_response(contexts)
        
        elif any(keyword in query_lower for keyword in ['skill', 'technology', 'programming', 'language', 'tool']):
            return self._build_skills_response(contexts)
        
        elif any(keyword in query_lower for keyword in ['note', 'remember', 'wrote']):
            return self._build_notes_response(contexts)
        
        elif any(keyword in query_lower for keyword in ['contact', 'reach', 'email', 'phone']):
            return self._build_contact_response(contexts)
        
        else:
            # General response with context
            return self._build_general_response(query, contexts, sources)
    
    def _fallback_response(self, query: str) -> str:
        """Fallback response when no context is found"""
        return (
            "I don't have specific information about that in my personal data. "
            "You can ask me about my profile, education, projects, skills, or notes. "
            "Feel free to add more data to help me answer better!"
        )
    
    def _build_introduction(self, contexts: List[str]) -> str:
        """Build introduction response"""
        intro = "Based on my profile, "
        
        # Extract relevant info from contexts
        for context in contexts:
            if "Name:" in context:
                intro += context.split(".")[0] + ". "
                if "Bio:" in context:
                    bio_part = [part for part in context.split(".") if "Bio:" in part]
                    if bio_part:
                        intro += bio_part[0].replace("Bio:", "").strip() + ". "
                break
        
        return intro
    
    def _build_education_response(self, contexts: List[str]) -> str:
        """Build education-focused response"""
        edu_contexts = [c for c in contexts if "Education:" in c or "degree" in c.lower()]
        
        if not edu_contexts:
            return "I don't have education information stored yet."
        
        response = "Regarding my education: "
        for context in edu_contexts[:2]:  # Limit to 2 most relevant
            response += context + " "
        
        return response.strip()
    
    def _build_projects_response(self, contexts: List[str]) -> str:
        """Build projects-focused response"""
        project_contexts = [c for c in contexts if "Project:" in c]
        
        if not project_contexts:
            return "I don't have any projects stored yet."
        
        response = "Here are some of my projects: "
        for context in project_contexts[:3]:  # Limit to 3 projects
            response += context + " "
        
        return response.strip()
    
    def _build_skills_response(self, contexts: List[str]) -> str:
        """Build skills-focused response"""
        skill_contexts = [c for c in contexts if "Skill:" in c]
        
        if not skill_contexts:
            return "I don't have skills information stored yet."
        
        response = "My skills include: "
        for context in skill_contexts[:5]:  # Limit to 5 skills
            response += context + " "
        
        return response.strip()
    
    def _build_notes_response(self, contexts: List[str]) -> str:
        """Build notes-focused response"""
        note_contexts = [c for c in contexts if "Note:" in c]
        
        if not note_contexts:
            return "I don't have any notes stored yet."
        
        response = "From my notes: "
        for context in note_contexts[:2]:  # Limit to 2 notes
            response += context + " "
        
        return response.strip()
    
    def _build_contact_response(self, contexts: List[str]) -> str:
        """Build contact information response"""
        contact_info = []
        
        for context in contexts:
            if "Email:" in context:
                email = [part for part in context.split(".") if "Email:" in part]
                if email:
                    contact_info.append(email[0].strip())
            if "Website:" in context:
                website = [part for part in context.split(".") if "Website:" in part]
                if website:
                    contact_info.append(website[0].strip())
        
        if not contact_info:
            return "I don't have contact information stored yet."
        
        return "You can reach me: " + " ".join(contact_info)
    
    def _build_general_response(self, query: str, contexts: List[str], sources: List[str]) -> str:
        """Build a general response"""
        response = f"Based on my {', '.join(sources)} data: "
        
        # Add the most relevant contexts
        for context in contexts[:2]:
            response += context + " "
        
        return response.strip()
    
    def update_index(self, documents: List[dict]):
        """Update the embedding index with new documents"""
        self.embedding_service.build_index(documents)


# Global instance
retrieval_service = RetrievalService()
