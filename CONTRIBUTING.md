# Contributing to Personal AI Assistant

Thank you for your interest in contributing to the Personal AI Assistant project! This document provides guidelines for contributing.

## 🤝 How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. **Check existing issues** to avoid duplicates
2. **Create a new issue** with a clear title and description
3. **Include**:
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - System information (OS, Python version, Node version)
   - Screenshots (if applicable)

### Suggesting Features

We welcome feature suggestions! Please:

1. **Search existing feature requests** first
2. **Create a new issue** tagged with "enhancement"
3. **Describe**:
   - The problem it solves
   - Proposed solution
   - Any alternatives considered
   - Implementation ideas (optional)

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes**
4. **Test thoroughly**
5. **Commit with clear messages**: `git commit -m "Add: feature description"`
6. **Push to your fork**: `git push origin feature/your-feature-name`
7. **Create a Pull Request**

## 📝 Coding Standards

### Python (Backend)

```python
# Use type hints
def get_profile(db: Session) -> Optional[Profile]:
    """Get user profile with proper documentation"""
    return db.query(Profile).first()

# Follow PEP 8
# Use descriptive variable names
# Add docstrings to functions
# Keep functions focused and small
```

### JavaScript/React (Frontend)

```javascript
// Use functional components with hooks
const Chat = () => {
  const [messages, setMessages] = useState([]);
  
  // Clear component logic
  // Descriptive variable names
  // Comments for complex logic
  
  return <div>...</div>;
};

// Use PropTypes or TypeScript for type checking
```

### CSS

```css
/* Use BEM naming or clear class names */
.chat-container { }
.message-bubble { }

/* Keep styles modular and reusable */
/* Use CSS variables for colors/spacing */
```

## 🧪 Testing

Before submitting a PR:

1. **Run existing tests**: `./test.sh`
2. **Test manually**:
   - Start backend and frontend
   - Test affected features
   - Check in different browsers
   - Test error cases
3. **Add tests** for new features (when applicable)

## 📚 Documentation

Update documentation when:

- Adding new features
- Changing API endpoints
- Modifying configuration
- Adding dependencies
- Changing installation steps

Files to update:
- `README.md` - Main documentation
- `QUICKSTART.md` - If setup changes
- `DEVELOPMENT.md` - For development changes
- `ARCHITECTURE.md` - For structural changes
- Code comments and docstrings

## 🎯 Areas for Contribution

### High Priority

- [ ] Unit tests for backend
- [ ] Integration tests
- [ ] Frontend tests (Jest/React Testing Library)
- [ ] Docker support
- [ ] User authentication
- [ ] File upload functionality

### Medium Priority

- [ ] Database migrations (Alembic)
- [ ] Advanced error handling
- [ ] Monitoring and metrics
- [ ] Performance optimization
- [ ] Multi-language support
- [ ] Dark mode

### Low Priority (Nice to Have)

- [ ] Voice input/output
- [ ] Mobile app (React Native)
- [ ] Browser extension
- [ ] Slack/Discord bot integration
- [ ] Advanced analytics
- [ ] AI model fine-tuning

## 🔧 Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/personal-ai-assistant.git
cd personal-ai-assistant

# Run setup
./setup.sh

# Create a branch
git checkout -b feature/my-new-feature

# Make changes and test
# ...

# Commit and push
git add .
git commit -m "Add: description of changes"
git push origin feature/my-new-feature
```

## 📋 Commit Message Guidelines

Use clear, descriptive commit messages:

- `Add: new feature description`
- `Fix: bug description`
- `Update: what was updated`
- `Remove: what was removed`
- `Refactor: what was refactored`
- `Docs: documentation changes`
- `Test: test additions/changes`
- `Style: formatting changes`

Examples:
```
Add: user authentication with JWT tokens
Fix: chat scroll not working on mobile
Update: FAISS to version 1.8.0
Docs: add deployment guide to README
```

## 🐛 Bug Fix Process

1. **Reproduce the bug** locally
2. **Write a test** that fails (when possible)
3. **Fix the bug**
4. **Verify the test** now passes
5. **Test manually** to ensure no regressions
6. **Update documentation** if needed
7. **Submit PR** with clear description

## ✨ Feature Addition Process

1. **Discuss in an issue** first (for major features)
2. **Design the solution** - think through edge cases
3. **Implement incrementally** - small, focused commits
4. **Add tests**
5. **Update documentation**
6. **Test thoroughly**
7. **Submit PR** with:
   - Description of feature
   - Screenshots/GIFs (for UI changes)
   - Testing instructions
   - Any breaking changes

## 🚫 What Not to Do

- Don't submit PRs without testing
- Don't include unrelated changes in a PR
- Don't commit API keys or secrets
- Don't ignore code style guidelines
- Don't modify dependencies without discussion
- Don't break existing functionality

## ⚡ Quick Tips

- **Small PRs**: Easier to review and merge
- **One feature per PR**: Keeps things focused
- **Test first**: Write tests before or with your code
- **Comment complex code**: Help others understand
- **Be responsive**: Reply to PR feedback promptly
- **Be patient**: Reviews take time

## 🎓 Learning Resources

### Backend (Python/FastAPI)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Tutorial](https://docs.sqlalchemy.org/en/14/tutorial/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)

### Frontend (React)
- [React Documentation](https://react.dev/)
- [React Hooks Guide](https://react.dev/reference/react)
- [Vite Guide](https://vitejs.dev/guide/)

### AI/ML
- [FAISS Documentation](https://github.com/facebookresearch/faiss/wiki)
- [Sentence Transformers](https://www.sbert.net/)
- [RAG Techniques](https://www.pinecone.io/learn/retrieval-augmented-generation/)

## 💬 Communication

- **Be respectful** and constructive
- **Ask questions** if anything is unclear
- **Share knowledge** and help others
- **Give credit** where it's due
- **Assume good intentions**

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Thank You!

Every contribution, no matter how small, helps make this project better. We appreciate your time and effort!

---

Questions? Feel free to open an issue or start a discussion!
