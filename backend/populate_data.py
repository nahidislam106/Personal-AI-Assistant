"""
Example script to populate the Personal AI Assistant with sample data.
Run this after starting the backend to add some initial data.
"""

import requests
import json

API_URL = "http://localhost:8000"


def create_profile():
    """Create a sample profile"""
    profile_data = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "bio": "Full-stack developer with 5 years of experience in building scalable web applications. Passionate about AI, machine learning, and creating innovative solutions.",
        "location": "San Francisco, CA",
        "phone": "+1 (555) 123-4567",
        "website": "https://johndoe.dev",
        "linkedin": "https://linkedin.com/in/johndoe",
        "github": "https://github.com/johndoe"
    }
    
    response = requests.post(f"{API_URL}/api/profile", json=profile_data)
    print(f"✓ Profile created: {response.status_code}")
    return response.json()


def create_education():
    """Create sample education entries"""
    education_data = [
        {
            "institution": "Stanford University",
            "degree": "Master of Science",
            "field_of_study": "Computer Science",
            "start_date": "2016-09",
            "end_date": "2018-06",
            "description": "Specialized in Artificial Intelligence and Machine Learning. Completed thesis on neural network optimization.",
            "achievements": [
                "GPA: 3.9/4.0",
                "Dean's List all semesters",
                "Published 2 research papers on deep learning"
            ]
        },
        {
            "institution": "UC Berkeley",
            "degree": "Bachelor of Science",
            "field_of_study": "Computer Engineering",
            "start_date": "2012-09",
            "end_date": "2016-05",
            "description": "Strong foundation in computer systems, algorithms, and software engineering.",
            "achievements": [
                "Graduated Summa Cum Laude",
                "President of CS Student Association",
                "Won university hackathon 2015"
            ]
        }
    ]
    
    for edu in education_data:
        response = requests.post(f"{API_URL}/api/education", json=edu)
        print(f"✓ Education added: {edu['institution']} - {response.status_code}")


def create_projects():
    """Create sample projects"""
    projects_data = [
        {
            "name": "Personal AI Assistant",
            "description": "A conversational AI assistant that answers questions using personal data. Features RAG-based retrieval, vector embeddings, and a modern chat interface.",
            "technologies": ["React", "FastAPI", "FAISS", "SQLite", "Sentence Transformers"],
            "github_url": "https://github.com/johndoe/personal-ai-assistant",
            "start_date": "2024-01",
            "end_date": "Present",
            "highlights": [
                "Implemented RAG system with FAISS for semantic search",
                "Built responsive React frontend with real-time chat",
                "Designed extensible API architecture"
            ]
        },
        {
            "name": "E-Commerce Platform",
            "description": "Full-stack e-commerce platform with payment processing, inventory management, and analytics dashboard.",
            "technologies": ["Next.js", "Node.js", "PostgreSQL", "Stripe", "Redis"],
            "url": "https://demo-store.example.com",
            "github_url": "https://github.com/johndoe/ecommerce-platform",
            "start_date": "2023-03",
            "end_date": "2023-12",
            "highlights": [
                "Handled 10K+ daily active users",
                "Integrated Stripe for payment processing",
                "Implemented real-time inventory tracking"
            ]
        },
        {
            "name": "ML Model Deployment Pipeline",
            "description": "Automated CI/CD pipeline for deploying machine learning models to production with monitoring and A/B testing capabilities.",
            "technologies": ["Python", "Docker", "Kubernetes", "MLflow", "FastAPI"],
            "github_url": "https://github.com/johndoe/ml-pipeline",
            "start_date": "2022-06",
            "end_date": "2023-02",
            "highlights": [
                "Reduced model deployment time from days to hours",
                "Implemented automated model performance monitoring",
                "Built A/B testing framework for model comparison"
            ]
        }
    ]
    
    for project in projects_data:
        response = requests.post(f"{API_URL}/api/projects", json=project)
        print(f"✓ Project added: {project['name']} - {response.status_code}")


def create_skills():
    """Create sample skills"""
    skills_data = [
        {
            "category": "Programming Languages",
            "name": "Python",
            "proficiency": "Expert",
            "years_of_experience": 5,
            "description": "Primary language for backend development, data science, and ML applications"
        },
        {
            "category": "Programming Languages",
            "name": "JavaScript/TypeScript",
            "proficiency": "Advanced",
            "years_of_experience": 5,
            "description": "Full-stack web development with React, Node.js, and modern frameworks"
        },
        {
            "category": "Web Frameworks",
            "name": "React.js",
            "proficiency": "Expert",
            "years_of_experience": 4,
            "description": "Building modern, responsive user interfaces with hooks and state management"
        },
        {
            "category": "Web Frameworks",
            "name": "FastAPI",
            "proficiency": "Advanced",
            "years_of_experience": 3,
            "description": "High-performance API development with async capabilities"
        },
        {
            "category": "Databases",
            "name": "PostgreSQL",
            "proficiency": "Advanced",
            "years_of_experience": 4,
            "description": "Relational database design, optimization, and management"
        },
        {
            "category": "Machine Learning",
            "name": "PyTorch",
            "proficiency": "Advanced",
            "years_of_experience": 3,
            "description": "Deep learning model development and training"
        },
        {
            "category": "DevOps",
            "name": "Docker",
            "proficiency": "Advanced",
            "years_of_experience": 4,
            "description": "Container orchestration and microservices deployment"
        },
        {
            "category": "Cloud Platforms",
            "name": "AWS",
            "proficiency": "Intermediate",
            "years_of_experience": 3,
            "description": "EC2, S3, Lambda, RDS deployment and management"
        }
    ]
    
    for skill in skills_data:
        response = requests.post(f"{API_URL}/api/skills", json=skill)
        print(f"✓ Skill added: {skill['name']} - {response.status_code}")


def create_notes():
    """Create sample notes"""
    notes_data = [
        {
            "title": "AI Project Ideas",
            "content": "1. Voice-controlled home automation system\n2. Personalized news aggregator with sentiment analysis\n3. Real-time language translation app\n4. AI-powered code review assistant",
            "category": "Learning",
            "tags": ["AI", "projects", "ideas"]
        },
        {
            "title": "Interview Preparation",
            "content": "Key topics to review:\n- System design patterns\n- Database optimization\n- REST API best practices\n- React performance optimization\n- Algorithm complexity analysis",
            "category": "Work",
            "tags": ["interview", "career", "preparation"]
        },
        {
            "title": "Tech Stack for Next Project",
            "content": "Considering:\nFrontend: Next.js 14 with App Router\nBackend: FastAPI or Go\nDatabase: PostgreSQL with Prisma\nCache: Redis\nDeployment: Vercel + Railway",
            "category": "Personal",
            "tags": ["tech", "planning", "architecture"]
        }
    ]
    
    for note in notes_data:
        response = requests.post(f"{API_URL}/api/notes", json=note)
        print(f"✓ Note added: {note['title']} - {response.status_code}")


def rebuild_index():
    """Rebuild the embeddings index"""
    response = requests.post(f"{API_URL}/api/rebuild-index")
    print(f"✓ Index rebuilt: {response.status_code}")
    print(f"  {response.json()['message']}")


def main():
    """Main function to populate all data"""
    print("🚀 Populating Personal AI Assistant with sample data...\n")
    
    try:
        # Create profile
        print("📝 Creating profile...")
        create_profile()
        print()
        
        # Create education
        print("🎓 Creating education entries...")
        create_education()
        print()
        
        # Create projects
        print("💼 Creating projects...")
        create_projects()
        print()
        
        # Create skills
        print("🛠️  Creating skills...")
        create_skills()
        print()
        
        # Create notes
        print("📒 Creating notes...")
        create_notes()
        print()
        
        # Rebuild index
        print("🔄 Rebuilding embeddings index...")
        rebuild_index()
        print()
        
        print("✅ All sample data created successfully!")
        print("\nYou can now chat with the assistant at http://localhost:5173")
        print("Try asking questions like:")
        print("  - Tell me about yourself")
        print("  - What are your skills?")
        print("  - What projects have you worked on?")
        print("  - What's your education background?")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API.")
        print("Make sure the backend is running at http://localhost:8000")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()
