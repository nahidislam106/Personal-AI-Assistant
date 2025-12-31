from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas


# Profile CRUD
def get_profile(db: Session) -> Optional[models.Profile]:
    """Get the user's profile (assuming single user)"""
    return db.query(models.Profile).first()


def create_or_update_profile(db: Session, profile: schemas.ProfileCreate) -> models.Profile:
    """Create or update profile"""
    db_profile = get_profile(db)
    if db_profile:
        for key, value in profile.model_dump().items():
            setattr(db_profile, key, value)
    else:
        db_profile = models.Profile(**profile.model_dump())
        db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    return db_profile


# Education CRUD
def get_education(db: Session, skip: int = 0, limit: int = 100) -> List[models.Education]:
    """Get all education entries"""
    return db.query(models.Education).offset(skip).limit(limit).all()


def create_education(db: Session, education: schemas.EducationCreate) -> models.Education:
    """Create new education entry"""
    db_education = models.Education(**education.model_dump())
    db.add(db_education)
    db.commit()
    db.refresh(db_education)
    return db_education


def delete_education(db: Session, education_id: int) -> bool:
    """Delete education entry"""
    db_education = db.query(models.Education).filter(models.Education.id == education_id).first()
    if db_education:
        db.delete(db_education)
        db.commit()
        return True
    return False


# Project CRUD
def get_projects(db: Session, skip: int = 0, limit: int = 100) -> List[models.Project]:
    """Get all projects"""
    return db.query(models.Project).offset(skip).limit(limit).all()


def create_project(db: Session, project: schemas.ProjectCreate) -> models.Project:
    """Create new project"""
    db_project = models.Project(**project.model_dump())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def delete_project(db: Session, project_id: int) -> bool:
    """Delete project"""
    db_project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if db_project:
        db.delete(db_project)
        db.commit()
        return True
    return False


# Skill CRUD
def get_skills(db: Session, skip: int = 0, limit: int = 100) -> List[models.Skill]:
    """Get all skills"""
    return db.query(models.Skill).offset(skip).limit(limit).all()


def create_skill(db: Session, skill: schemas.SkillCreate) -> models.Skill:
    """Create new skill"""
    db_skill = models.Skill(**skill.model_dump())
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill


def delete_skill(db: Session, skill_id: int) -> bool:
    """Delete skill"""
    db_skill = db.query(models.Skill).filter(models.Skill.id == skill_id).first()
    if db_skill:
        db.delete(db_skill)
        db.commit()
        return True
    return False


# Note CRUD
def get_notes(db: Session, skip: int = 0, limit: int = 100) -> List[models.Note]:
    """Get all notes"""
    return db.query(models.Note).offset(skip).limit(limit).all()


def create_note(db: Session, note: schemas.NoteCreate) -> models.Note:
    """Create new note"""
    db_note = models.Note(**note.model_dump())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


def delete_note(db: Session, note_id: int) -> bool:
    """Delete note"""
    db_note = db.query(models.Note).filter(models.Note.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
        return True
    return False


# Chat History CRUD
def save_chat_history(db: Session, user_message: str, assistant_reply: str, sources: List[str]):
    """Save chat interaction to history"""
    db_chat = models.ChatHistory(
        user_message=user_message,
        assistant_reply=assistant_reply,
        sources=sources
    )
    db.add(db_chat)
    db.commit()
    return db_chat


def get_all_data_for_embeddings(db: Session) -> List[dict]:
    """Get all personal data for creating embeddings"""
    data = []
    
    # Profile
    profile = get_profile(db)
    if profile:
        data.append({
            "type": "profile",
            "id": profile.id,
            "content": f"Name: {profile.name}. Bio: {profile.bio or 'N/A'}. Location: {profile.location or 'N/A'}. Email: {profile.email or 'N/A'}. Website: {profile.website or 'N/A'}. LinkedIn: {profile.linkedin or 'N/A'}. GitHub: {profile.github or 'N/A'}."
        })
    
    # Education
    for edu in get_education(db):
        content = f"Education: {edu.degree} in {edu.field_of_study or 'N/A'} from {edu.institution}. Period: {edu.start_date or 'N/A'} to {edu.end_date or 'N/A'}. {edu.description or ''}"
        if edu.achievements:
            content += f" Achievements: {', '.join(edu.achievements)}"
        data.append({
            "type": "education",
            "id": edu.id,
            "content": content
        })
    
    # Projects
    for project in get_projects(db):
        content = f"Project: {project.name}. Description: {project.description}. Technologies: {', '.join(project.technologies or [])}. Period: {project.start_date or 'N/A'} to {project.end_date or 'N/A'}."
        if project.highlights:
            content += f" Highlights: {', '.join(project.highlights)}"
        data.append({
            "type": "projects",
            "id": project.id,
            "content": content
        })
    
    # Skills
    for skill in get_skills(db):
        content = f"Skill: {skill.name} ({skill.category}). Proficiency: {skill.proficiency or 'N/A'}. Years of experience: {skill.years_of_experience or 'N/A'}. {skill.description or ''}"
        data.append({
            "type": "skills",
            "id": skill.id,
            "content": content
        })
    
    # Notes
    for note in get_notes(db):
        content = f"Note: {note.title}. Category: {note.category or 'General'}. Content: {note.content}"
        if note.tags:
            content += f" Tags: {', '.join(note.tags)}"
        data.append({
            "type": "notes",
            "id": note.id,
            "content": content
        })
    
    return data
