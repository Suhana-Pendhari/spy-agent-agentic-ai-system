# Contributing to SPY-AGENT

Thank you for your interest in contributing to SPY-AGENT! This document provides guidelines and instructions for contributing.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone <your-fork-url>`
3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and modular

### Project Structure
- `app.py`: Main Flask application
- `agents/`: Agent modules (detection, decision, explainer, action, memory)
- `static/`: Frontend files (HTML, CSS, JavaScript)

### Making Changes
1. Create a new branch: `git checkout -b feature/your-feature-name`
2. Make your changes
3. Test your changes locally
4. Commit with clear messages: `git commit -m "Add: description of changes"`
5. Push to your fork: `git push origin feature/your-feature-name`
6. Create a Pull Request

## Areas for Contribution

- Improving detection algorithms
- Adding new detection indicators
- Enhancing the UI/UX
- Performance optimization
- Documentation improvements
- Bug fixes
- Integration with real deepfake detection models

## Reporting Issues

When reporting issues, please include:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- System information (OS, Python version)
- Error messages or logs (if applicable)

## Questions?

Feel free to open an issue for questions or discussions.

Thank you for contributing! 🎉

