from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud
from ..database import get_db
from ..services.retrieval import retrieval_service

router = APIRouter()


# Profile Endpoints
@router.post("/profile", response_model=schemas.ProfileResponse)
def create_or_update_profile(profile: schemas.ProfileCreate, db: Session = Depends(get_db)):
    """Create or update user profile"""
    db_profile = crud.create_or_update_profile(db, profile)
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return db_profile


@router.get("/profile", response_model=schemas.ProfileResponse)
def get_profile(db: Session = Depends(get_db)):
    """Get user profile"""
    profile = crud.get_profile(db)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


# Education Endpoints
@router.post("/education", response_model=schemas.EducationResponse)
def create_education(education: schemas.EducationCreate, db: Session = Depends(get_db)):
    """Add education entry"""
    db_education = crud.create_education(db, education)
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return db_education


@router.get("/education", response_model=List[schemas.EducationResponse])
def get_education(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all education entries"""
    return crud.get_education(db, skip=skip, limit=limit)


@router.delete("/education/{education_id}", response_model=schemas.MessageResponse)
def delete_education(education_id: int, db: Session = Depends(get_db)):
    """Delete education entry"""
    success = crud.delete_education(db, education_id)
    if not success:
        raise HTTPException(status_code=404, detail="Education entry not found")
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return {"message": "Education entry deleted successfully"}


# Project Endpoints
@router.post("/projects", response_model=schemas.ProjectResponse)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    """Add project"""
    db_project = crud.create_project(db, project)
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return db_project


@router.get("/projects", response_model=List[schemas.ProjectResponse])
def get_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all projects"""
    return crud.get_projects(db, skip=skip, limit=limit)


@router.delete("/projects/{project_id}", response_model=schemas.MessageResponse)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    """Delete project"""
    success = crud.delete_project(db, project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return {"message": "Project deleted successfully"}


# Skill Endpoints
@router.post("/skills", response_model=schemas.SkillResponse)
def create_skill(skill: schemas.SkillCreate, db: Session = Depends(get_db)):
    """Add skill"""
    db_skill = crud.create_skill(db, skill)
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return db_skill


@router.get("/skills", response_model=List[schemas.SkillResponse])
def get_skills(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all skills"""
    return crud.get_skills(db, skip=skip, limit=limit)


@router.delete("/skills/{skill_id}", response_model=schemas.MessageResponse)
def delete_skill(skill_id: int, db: Session = Depends(get_db)):
    """Delete skill"""
    success = crud.delete_skill(db, skill_id)
    if not success:
        raise HTTPException(status_code=404, detail="Skill not found")
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return {"message": "Skill deleted successfully"}


# Note Endpoints
@router.post("/notes", response_model=schemas.NoteResponse)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    """Add note"""
    db_note = crud.create_note(db, note)
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return db_note


@router.get("/notes", response_model=List[schemas.NoteResponse])
def get_notes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all notes"""
    return crud.get_notes(db, skip=skip, limit=limit)


@router.delete("/notes/{note_id}", response_model=schemas.MessageResponse)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """Delete note"""
    success = crud.delete_note(db, note_id)
    if not success:
        raise HTTPException(status_code=404, detail="Note not found")
    
    # Rebuild embeddings index
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    
    return {"message": "Note deleted successfully"}


# Index rebuild endpoint
@router.post("/rebuild-index", response_model=schemas.MessageResponse)
def rebuild_index(db: Session = Depends(get_db)):
    """Manually rebuild the embeddings index"""
    documents = crud.get_all_data_for_embeddings(db)
    retrieval_service.update_index(documents)
    return {"message": f"Index rebuilt with {len(documents)} documents"}
