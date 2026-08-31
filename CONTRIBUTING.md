# Contributing to Update Manager

Thank you for your interest in contributing to the Update Manager project! This document provides guidelines and instructions for contributing.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/Update_Manager.git`
3. Add the upstream repository: `git remote add upstream https://github.com/Mydrynn/Update_Manager.git`
4. Create a new branch: `git checkout -b feature/your-feature-name`

## Development Process

### Before you start
- Check existing issues to avoid duplicating work
- Discuss major changes in an issue before starting work

### Making changes
1. Write clear, descriptive commit messages
2. Follow the existing code style
3. Add tests for new functionality
4. Update documentation as needed

### Testing
Run the project tests to ensure your changes don't break functionality:
```bash
# Run tests directly
python tests/test_update_manager.py

# Or using pytest
pip install -r requirements-dev.txt
pytest tests/ -v
```

## Submitting Changes

1. Push your changes to your fork: `git push origin feature/your-feature-name`
2. Open a Pull Request with a clear title and description
3. Address any review feedback
4. Once approved, your PR will be merged

## Code of Conduct

- Be respectful and inclusive
- Welcome feedback and different perspectives
- Help others learn and grow

## Questions?

Feel free to open an issue or reach out to the maintainers.

## License

By contributing to this project, you agree that your contributions will be licensed under its MIT License.
