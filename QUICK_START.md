# QUICK START - Windows Users

## The Easiest Way (60 seconds)

1. **Double-click `setup.bat`**
   - Creates Python virtual environment
   - Installs all required dependencies
   - Shows completion message when done

2. **Double-click `run.bat`**
   - Launches the GUI application
   - Done! Start scraping websites

## What These Scripts Do

**setup.bat**:
- ✅ Checks if Python is installed
- ✅ Creates a virtual environment (`venv` folder)
- ✅ Installs: PySimpleGUI, requests, beautifulsoup4

**run.bat**:
- ✅ Activates the virtual environment
- ✅ Launches `extractcombine_gui.py`
- ✅ Opens the desktop GUI application

## Troubleshooting

### "Python is not installed"
- Download Python 3.8+ from https://www.python.org/downloads/
- **Important**: Check "Add Python to PATH" during installation
- Restart your computer
- Run `setup.bat` again

### "Permission Denied" when running scripts
- Right-click `setup.bat` → "Run as administrator"

### GUI doesn't start / crashes
- Run `run.bat` again to see error messages
- Make sure `setup.bat` completed successfully first

## Manual Setup (if scripts don't work)

```powershell
# Open PowerShell in the project folder and run:
python -m venv venv
.\venv\Scripts\activate.ps1
pip install -r requirements_gui.txt
python extractcombine_gui.py
```

## Need Help?

- See `README.md` for detailed documentation
- Check `docs/` folder for technical details
- Read `.github/CONTRIBUTING.md` for development

---

**That's it!** The GUI should now be running. Start scraping! 🚀
