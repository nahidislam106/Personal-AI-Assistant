#!/bin/bash

# Comprehensive test script for the Personal AI Assistant

echo "🧪 Running Personal AI Assistant Tests"
echo "======================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if backend is running
echo "📡 Checking backend connectivity..."
if curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓${NC} Backend is running"
else
    echo -e "${RED}✗${NC} Backend is not running at http://localhost:8000"
    echo "Please start the backend first:"
    echo "  cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
    exit 1
fi
echo ""

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0

# Helper function to run tests
run_test() {
    local test_name=$1
    local command=$2
    local expected_status=$3
    
    echo -n "Testing: $test_name... "
    
    response=$(eval $command 2>/dev/null)
    status=$?
    
    if [ $status -eq 0 ] || [ $status -eq $expected_status ]; then
        echo -e "${GREEN}✓ PASS${NC}"
        ((TESTS_PASSED++))
        return 0
    else
        echo -e "${RED}✗ FAIL${NC}"
        ((TESTS_FAILED++))
        return 1
    fi
}

# API Tests
echo "🔍 API Endpoint Tests"
echo "--------------------"

# Health check
run_test "Health endpoint" \
    "curl -s http://localhost:8000/health | grep -q 'healthy'" \
    0

# Root endpoint
run_test "Root endpoint" \
    "curl -s http://localhost:8000/ | grep -q 'Personal AI Assistant API'" \
    0

# Profile endpoints
echo ""
echo "👤 Profile Tests"
run_test "Create profile" \
    "curl -s -X POST http://localhost:8000/api/profile -H 'Content-Type: application/json' -d '{\"name\":\"Test User\",\"bio\":\"Test Bio\"}' | grep -q 'Test User'" \
    0

run_test "Get profile" \
    "curl -s http://localhost:8000/api/profile | grep -q 'Test User'" \
    0

# Education endpoints
echo ""
echo "🎓 Education Tests"
run_test "Create education" \
    "curl -s -X POST http://localhost:8000/api/education -H 'Content-Type: application/json' -d '{\"institution\":\"Test University\",\"degree\":\"BS\",\"field_of_study\":\"Computer Science\"}' | grep -q 'Test University'" \
    0

run_test "List education" \
    "curl -s http://localhost:8000/api/education | grep -q 'Test University'" \
    0

# Projects endpoints
echo ""
echo "💼 Projects Tests"
run_test "Create project" \
    "curl -s -X POST http://localhost:8000/api/projects -H 'Content-Type: application/json' -d '{\"name\":\"Test Project\",\"description\":\"A test project\",\"technologies\":[\"Python\",\"React\"]}' | grep -q 'Test Project'" \
    0

run_test "List projects" \
    "curl -s http://localhost:8000/api/projects | grep -q 'Test Project'" \
    0

# Skills endpoints
echo ""
echo "🛠️  Skills Tests"
run_test "Create skill" \
    "curl -s -X POST http://localhost:8000/api/skills -H 'Content-Type: application/json' -d '{\"category\":\"Programming\",\"name\":\"Python\",\"proficiency\":\"Expert\"}' | grep -q 'Python'" \
    0

run_test "List skills" \
    "curl -s http://localhost:8000/api/skills | grep -q 'Python'" \
    0

# Notes endpoints
echo ""
echo "📝 Notes Tests"
run_test "Create note" \
    "curl -s -X POST http://localhost:8000/api/notes -H 'Content-Type: application/json' -d '{\"title\":\"Test Note\",\"content\":\"Test content\",\"tags\":[\"test\"]}' | grep -q 'Test Note'" \
    0

run_test "List notes" \
    "curl -s http://localhost:8000/api/notes | grep -q 'Test Note'" \
    0

# Chat endpoint
echo ""
echo "💬 Chat Tests"
run_test "Chat about profile" \
    "curl -s -X POST http://localhost:8000/api/chat -H 'Content-Type: application/json' -d '{\"message\":\"What is your name?\"}' | grep -q 'reply'" \
    0

run_test "Chat about education" \
    "curl -s -X POST http://localhost:8000/api/chat -H 'Content-Type: application/json' -d '{\"message\":\"Where did you study?\"}' | grep -q 'reply'" \
    0

run_test "Chat about skills" \
    "curl -s -X POST http://localhost:8000/api/chat -H 'Content-Type: application/json' -d '{\"message\":\"What are your skills?\"}' | grep -q 'reply'" \
    0

# Index rebuild
echo ""
echo "🔄 Index Management Tests"
run_test "Rebuild index" \
    "curl -s -X POST http://localhost:8000/api/rebuild-index | grep -q 'rebuilt'" \
    0

# Error handling tests
echo ""
echo "⚠️  Error Handling Tests"
run_test "Empty chat message" \
    "curl -s -X POST http://localhost:8000/api/chat -H 'Content-Type: application/json' -d '{\"message\":\"\"}' | grep -q 'detail'" \
    0

run_test "Invalid JSON" \
    "curl -s -X POST http://localhost:8000/api/chat -H 'Content-Type: application/json' -d 'invalid' 2>&1 | grep -q '4'" \
    0

# Summary
echo ""
echo "======================================"
echo "📊 Test Summary"
echo "======================================"
echo -e "Tests Passed: ${GREEN}$TESTS_PASSED${NC}"
echo -e "Tests Failed: ${RED}$TESTS_FAILED${NC}"
echo -e "Total Tests:  $(($TESTS_PASSED + $TESTS_FAILED))"
echo ""

if [ $TESTS_FAILED -eq 0 ]; then
    echo -e "${GREEN}✅ All tests passed!${NC}"
    exit 0
else
    echo -e "${RED}❌ Some tests failed!${NC}"
    exit 1
fi
