# Contributing to Bellevue TDM Dashboard

Thank you for your interest in contributing to the Bellevue Transportation Demand Management Dashboard project!

## How to Contribute

### Reporting Issues
- Use the GitHub Issues tab to report bugs
- Include detailed description and steps to reproduce
- Specify your Python version and operating system
- Include error messages if applicable

### Suggesting Enhancements
- Open an issue with the "enhancement" label
- Clearly describe the proposed feature
- Explain the use case and benefits
- Provide examples if possible

### Pull Requests

#### Before Submitting
1. Fork the repository
2. Create a new branch for your feature/fix
3. Test your changes thoroughly
4. Update documentation as needed

#### Code Standards
- Follow PEP 8 style guidelines for Python
- Include docstrings for functions and classes
- Add comments for complex logic
- Keep functions focused and modular

#### Testing
- Test with the included sample data
- Verify charts display correctly
- Check export functionality
- Ensure mobile responsiveness

#### Documentation
- Update README.md if adding features
- Add examples for new functionality
- Update DATASET_CATALOG.md for data changes
- Include inline comments

### Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/bellevue-tdm-dashboard.git
cd bellevue-tdm-dashboard

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run tdm_visualization_app.py
```

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove)
- Reference issue numbers when applicable
- Keep messages under 72 characters

Example:
```
Add filter for date range selection (#12)
Fix chart rendering issue on mobile
Update documentation for new export feature
```

### Code Review Process
1. Submit pull request with clear description
2. Wait for maintainer review
3. Address any requested changes
4. Once approved, changes will be merged

## Areas for Contribution

### High Priority
- [ ] Mobile responsiveness improvements
- [ ] Additional chart types
- [ ] Performance optimization for large datasets
- [ ] Accessibility features (WCAG compliance)

### Medium Priority
- [ ] PDF export functionality
- [ ] Predictive modeling features
- [ ] Goal tracking visualizations
- [ ] API endpoints for data access

### Documentation
- [ ] Video tutorials
- [ ] Use case examples
- [ ] API documentation
- [ ] Translation to other languages

## Questions?

Open an issue with the "question" label or contact the maintainers.

## Code of Conduct

### Our Pledge
We are committed to providing a welcoming and inclusive environment for all contributors.

### Expected Behavior
- Be respectful and considerate
- Accept constructive criticism gracefully
- Focus on what's best for the project
- Show empathy toward others

### Unacceptable Behavior
- Harassment or discrimination
- Trolling or insulting comments
- Personal or political attacks
- Publishing private information

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for helping improve the Bellevue TDM Dashboard! 🚌📊
