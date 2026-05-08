# Web Scrape GUI 4.0

A lightweight, user-friendly desktop application for scraping websites and extracting structured data with a clean GUI interface.

## Features

✨ **Desktop GUI** - PySimpleGUI-based interface for easy use  
🔗 **Recursive Link Crawling** - Automatically discovers and crawls internal links  
📊 **Structured Output** - JSON metadata, consolidated text, and organized file structure  
⚙️ **Configurable** - Control max pages, thread count, timeout, and deduplication  
💾 **Preset Support** - Save and reuse your favorite scraping configurations  
🚀 **Background Processing** - Scrape in the background without freezing the UI  
⏹️ **Stop Control** - Safely stop scraping at any time  
📂 **Easy Output** - One-click access to results folder  

## System Requirements

- **Windows 10 or later** (Python 3.8+)
- **Python 3.8 or higher** installed and available in PATH
- **Internet connection** for scraping operations

## Quick Start (Windows)

### Option 1: Automated Setup (Recommended)

1. **Clone or Download** this repository
2. **Run the setup script** (double-click):
   ```
   setup.bat
   ```
3. **Run the application** (double-click):
   ```
   run.bat
   ```

### Option 2: Manual Setup

1. **Clone or Download** this repository

2. **Open PowerShell** in the project folder and run:
   ```powershell
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   
   *(If you get an execution policy error, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`)*

4. **Install dependencies**:
   ```powershell
   pip install -r requirements_gui.txt
   ```

5. **Run the GUI**:
   ```powershell
   python extractcombine_gui.py
   ```

## Usage

1. **Enter a URL**: Type the website URL you want to scrape (e.g., `https://example.com`)

2. **Configure Settings**:
   - **Max Pages**: How many pages to crawl (default: 5)
   - **Max Threads**: Concurrent scraping threads (default: 3)
   - **Timeout**: Seconds to wait per request (default: 10)
   - **Output Folder**: Where to save results

3. **Optional Advanced Settings**:
   - **Dedup Threshold**: Minimum similarity to skip duplicate text (0-100, default: 80)
   - **User-Agent**: Browser identification string

4. **Save Presets** (optional):
   - Click "Save Preset" to save your current configuration
   - Load presets with the dropdown menu

5. **Start Scraping**:
   - Click **Start** to begin
   - Watch the progress bar and logs in real-time
   - Click **Stop** to cancel at any time

6. **View Results**:
   - Click "Open Output Folder" to see all scraped data
   - Results include:
     - `consolidated_content.txt` - All text combined
     - `metadata.json` - Scrape statistics and structure
     - `text/` folder - Individual page text files
     - `links/` folder - Extracted links (internal/external)

## File Structure

```
Web_Scrape_GUI_4.0/
├── extractcombine.py          # Core scraping engine
├── extractcombine_gui.py       # Desktop GUI application
├── requirements_gui.txt        # Python dependencies
├── README.md                   # This file
├── setup.bat                   # Windows setup script
├── run.bat                     # Windows launcher
├── .gitignore                  # Git configuration
└── docs/
    ├── GTM_PRODUCT.md          # Product documentation
    ├── GTM_TEST_PLAN.md        # Testing strategy
    ├── GTM_TEST_RESULTS.md     # Validation results
    └── FINAL_PRODUCT_ARCHITECTURE.md  # Architecture details
```

## Troubleshooting

### Python Not Found
Ensure Python 3.8+ is installed and added to your PATH:
```powershell
python --version
```

### Permission Denied / Execution Policy Error
Run PowerShell as Administrator and execute:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Module Not Found Errors
Make sure you're in the virtual environment and dependencies are installed:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements_gui.txt
```

### GUI Doesn't Start
Try running from command line to see error messages:
```powershell
python extractcombine_gui.py
```

## Dependencies

- **requests** - HTTP requests for web scraping
- **beautifulsoup4** - HTML parsing
- **PySimpleGUI** - Lightweight GUI framework

All dependencies are listed in `requirements_gui.txt` and installed automatically by the setup script.

## Architecture

- **extractcombine.py**: Core scraping engine with:
  - URL normalization and validation
  - Recursive internal link discovery
  - Text deduplication
  - JSON metadata output
  - Callback support for GUI progress updates

- **extractcombine_gui.py**: Desktop GUI with:
  - Configuration input
  - Live progress monitoring
  - Background worker threading
  - Preset management
  - Results summary

For detailed architecture information, see [FINAL_PRODUCT_ARCHITECTURE.md](FINAL_PRODUCT_ARCHITECTURE.md).

## Testing

This product has been tested on:
- Windows 10 and Windows 11
- Python 3.8 - 3.12
- Multiple website types (corporate, documentation, e-commerce)

See [GTM_TEST_RESULTS.md](GTM_TEST_RESULTS.md) for detailed test results.

## Development & Contributing

For detailed product information and development roadmap, see:
- [GTM_PRODUCT.md](GTM_PRODUCT.md) - Product vision and features
- [GTM_TEST_PLAN.md](GTM_TEST_PLAN.md) - Testing methodology
- [FINAL_PRODUCT_ARCHITECTURE.md](FINAL_PRODUCT_ARCHITECTURE.md) - Technical architecture

## License

[Add your license here]

## Support

For issues or feature requests, please create an issue in the repository.

---

**Version**: 4.0  
**Last Updated**: May 2026  
**Status**: Production Ready
