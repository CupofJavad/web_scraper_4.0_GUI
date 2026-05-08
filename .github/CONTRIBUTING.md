# Contributing Guide

Thank you for your interest in contributing to Web Scrape GUI 4.0!

## Development Setup

### Prerequisites
- Windows 10 or later
- Python 3.8 or higher
- Git

### Local Development Environment

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/Web_Scrape_GUI_4.0.git
   cd Web_Scrape_GUI_4.0
   ```

2. **Run the setup script**:
   ```bash
   setup.bat
   ```

3. **Activate the virtual environment**:
   ```bash
   venv\Scripts\activate.bat
   ```

4. **Run the application**:
   ```bash
   python extractcombine_gui.py
   ```

## Project Structure

```
.
├── extractcombine.py           # Core scraping engine
├── extractcombine_gui.py       # PySimpleGUI wrapper
├── requirements_gui.txt        # Python dependencies
├── README.md                   # User documentation
├── setup.bat                   # Windows setup script
├── run.bat                     # Windows launcher
├── .gitignore                  # Git configuration
└── docs/                       # Documentation
    ├── GTM_PRODUCT.md
    ├── GTM_TEST_PLAN.md
    ├── GTM_TEST_RESULTS.md
    └── FINAL_PRODUCT_ARCHITECTURE.md
```

## Code Style & Standards

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and single-purpose

## Testing

Before submitting a pull request:
1. Test on Windows 10 and Windows 11 if possible
2. Test with different website types
3. Verify all dependencies are installed
4. Run the GUI and test major features:
   - URL input validation
   - Preset save/load
   - Scraping with various configurations
   - Stop functionality
   - Output generation

## Submitting Changes

1. Create a branch for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and test thoroughly

3. Commit with clear messages:
   ```bash
   git commit -m "Add: descriptive message of changes"
   ```

4. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

5. Open a pull request with a detailed description

## Reporting Issues

When reporting a bug, please include:
- Windows version (10/11)
- Python version (output of `python --version`)
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages or logs

## Feature Requests

Feature requests are welcome! Please describe:
- The desired functionality
- Use cases and benefits
- Any implementation suggestions
- Alternative solutions you've considered

## Questions?

Feel free to open an issue or discussion for questions about the codebase or development process.

---

Thank you for contributing! 🎉
