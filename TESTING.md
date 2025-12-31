# Testing Guide

This guide explains how to test the Personal AI Assistant.

## Manual Testing

### 1. Backend API Testing

#### Test Health Endpoint
```bash
curl http://localhost:8000/health
```
Expected response: `{"status":"healthy"}`

#### Test Root Endpoint
```bash
curl http://localhost:8000/
```
Expected: JSON with API information and endpoints list

#### Test Profile Creation
```bash
curl -X POST http://localhost:8000/api/profile \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "bio": "Test bio"
  }'
```

#### Test Profile Retrieval
```bash
curl http://localhost:8000/api/profile
```

#### Test Chat Endpoint
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me about yourself"}'
```

Expected response includes: `reply`, `sources`, and `context_used` fields

### 2. Frontend Testing

#### Manual UI Tests

1. **Chat Interface**
   - Open http://localhost:5173
   - Verify chat interface loads
   - Check suggested questions appear
   - Click a suggested question
   - Verify it populates the input field

2. **Sending Messages**
   - Type a message
   - Click send button (or press Enter)
   - Verify loading animation appears
   - Verify response appears
   - Check source tags display correctly

3. **Auto-scroll**
   - Send multiple messages
   - Verify chat auto-scrolls to latest message

4. **Error Handling**
   - Stop the backend
   - Try sending a message
   - Verify error message appears

5. **Responsive Design**
   - Resize browser window
   - Check layout adapts to different sizes

## API Endpoint Testing Checklist

### Profile Endpoints
- [ ] POST /api/profile (create)
- [ ] POST /api/profile (update existing)
- [ ] GET /api/profile
- [ ] GET /api/profile (when none exists - should 404)

### Education Endpoints
- [ ] POST /api/education
- [ ] GET /api/education
- [ ] DELETE /api/education/{id}

### Projects Endpoints
- [ ] POST /api/projects
- [ ] GET /api/projects
- [ ] DELETE /api/projects/{id}

### Skills Endpoints
- [ ] POST /api/skills
- [ ] GET /api/skills
- [ ] DELETE /api/skills/{id}

### Notes Endpoints
- [ ] POST /api/notes
- [ ] GET /api/notes
- [ ] DELETE /api/notes/{id}

### Chat Endpoint
- [ ] POST /api/chat (with data)
- [ ] POST /api/chat (without data - should use fallback)
- [ ] POST /api/chat (empty message - should error)
- [ ] POST /api/chat (very long message)

### Index Management
- [ ] POST /api/rebuild-index

## Integration Tests

### Test Complete Workflow

1. **Setup Phase**
   ```bash
   # Start backend
   cd backend && source venv/bin/activate
   uvicorn app.main:app --reload &
   
   # Wait for startup
   sleep 5
   
   # Populate data
   python populate_data.py
   ```

2. **Test CRUD Operations**
   ```bash
   # Create profile
   curl -X POST http://localhost:8000/api/profile -H "Content-Type: application/json" -d '{"name":"Test","bio":"Test Bio"}'
   
   # Verify profile
   curl http://localhost:8000/api/profile
   
   # Add education
   curl -X POST http://localhost:8000/api/education -H "Content-Type: application/json" -d '{"institution":"Test Uni","degree":"BS","field_of_study":"CS"}'
   
   # Verify education
   curl http://localhost:8000/api/education
   ```

3. **Test Chat with Context**
   ```bash
   # Test profile question
   curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"What is your name?"}'
   
   # Test education question
   curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"Where did you study?"}'
   
   # Test projects question
   curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"What projects have you built?"}'
   ```

4. **Test Index Updates**
   ```bash
   # Add new skill
   curl -X POST http://localhost:8000/api/skills -H "Content-Type: application/json" -d '{"category":"Language","name":"Go","proficiency":"Beginner"}'
   
   # Ask about it
   curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"Do you know Go?"}'
   
   # Should mention Go in response
   ```

## Performance Testing

### Response Time Tests

```bash
# Test chat endpoint response time
time curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Tell me about your skills"}'
```

Expected: < 2 seconds for first request (includes model loading)
Expected: < 500ms for subsequent requests

### Load Testing (Simple)

```bash
# Send 10 concurrent requests
for i in {1..10}; do
  curl -X POST http://localhost:8000/api/chat \
    -H "Content-Type: application/json" \
    -d '{"message":"Test message '$i'"}' &
done
wait
```

## Security Testing

### Input Validation

```bash
# Test empty message
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":""}'
# Should return 400 error

# Test very long message (>1000 chars)
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"'$(python3 -c 'print("a"*1001)')'"}'
# Should return 422 validation error

# Test invalid JSON
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d 'invalid json'
# Should return 422 error
```

### Rate Limiting

```bash
# Send many requests quickly
for i in {1..70}; do
  curl http://localhost:8000/
done
```
Expected: Should start returning 429 (Too Many Requests) after 60 requests per minute

### CORS Testing

```bash
# Test CORS headers
curl -I -X OPTIONS http://localhost:8000/api/profile \
  -H "Origin: http://localhost:5173" \
  -H "Access-Control-Request-Method: POST"
```
Expected: Should include CORS headers

## Debugging Tips

### Enable Debug Logging

In `backend/.env`:
```env
LOG_LEVEL=DEBUG
```

### Check Database Contents

```bash
cd backend
source venv/bin/activate
python3 << EOF
from app.database import SessionLocal
from app import models

db = SessionLocal()

print("Profiles:", db.query(models.Profile).count())
print("Education:", db.query(models.Education).count())
print("Projects:", db.query(models.Project).count())
print("Skills:", db.query(models.Skill).count())
print("Notes:", db.query(models.Note).count())

db.close()
EOF
```

### Check Embeddings Index

```bash
cd backend
source venv/bin/activate
python3 << EOF
from app.services.embeddings import embedding_service

print(f"Documents in index: {len(embedding_service.documents)}")
print(f"Index exists: {embedding_service.index is not None}")
EOF
```

### Monitor API Logs

```bash
# In backend directory with server running
tail -f app.log  # if logging to file

# Or check console output
```

## Common Test Scenarios

### Scenario 1: Fresh Installation
1. Clone repository
2. Run setup scripts
3. Start backend
4. Verify API docs load
5. Add sample data
6. Start frontend
7. Send test message

### Scenario 2: Update Existing Data
1. Create initial profile
2. Chat about profile
3. Update profile data
4. Chat again - should reflect updates

### Scenario 3: No Data
1. Start with empty database
2. Send chat message
3. Should receive fallback response

### Scenario 4: Mixed Data Sources
1. Add profile, education, project
2. Ask general question
3. Should retrieve from multiple sources

## Automated Testing (Future Enhancement)

For production use, consider adding:

### Backend Tests (pytest)
```python
# tests/test_api.py
def test_create_profile():
    response = client.post("/api/profile", json={"name": "Test"})
    assert response.status_code == 200
```

### Frontend Tests (Jest + React Testing Library)
```javascript
// tests/Chat.test.jsx
test('sends message on button click', () => {
  // Test implementation
});
```

### E2E Tests (Playwright/Cypress)
```javascript
test('complete chat workflow', async () => {
  // Navigate to app
  // Send message
  // Verify response
});
```
