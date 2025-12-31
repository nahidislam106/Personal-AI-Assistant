from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db
from ..services.retrieval import retrieval_service

router = APIRouter()


@router.post("/chat", response_model=schemas.ChatResponse)
async def chat(request: schemas.ChatRequest, db: Session = Depends(get_db)):
    """
    Chat endpoint that retrieves relevant personal data and generates a response
    
    Args:
        request: ChatRequest with user message
        db: Database session
        
    Returns:
        ChatResponse with reply, sources, and context used
    """
    try:
        # Get user message
        user_message = request.message.strip()
        
        if not user_message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")
        
        # Retrieve relevant context
        contexts, sources = retrieval_service.retrieve_context(user_message, top_k=5)
        
        # Generate response
        reply = retrieval_service.generate_response(user_message, contexts, sources)
        
        # Save to chat history
        crud.save_chat_history(db, user_message, reply, sources)
        
        return schemas.ChatResponse(
            reply=reply,
            sources=sources,
            context_used=contexts[:3]  # Return top 3 contexts used
        )
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")
