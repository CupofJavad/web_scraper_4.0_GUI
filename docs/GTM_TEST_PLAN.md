# ExtractCombine GUI - Testing & Measurement Plan

## Objective
Validate that the final product works reliably, produces correct output, and delivers a market-ready experience with no errors.

## Test Categories

### 1. Functional Testing
- Verify URL validation and error messages
- Confirm scraping works for a valid site
- Confirm output directory is created and files are written
- Confirm progress updates in the GUI
- Confirm summary and log display correct information
- Confirm presets can be saved, loaded, and deleted
- Confirm output folder opens successfully

### 2. Integration Testing
- Run GUI with the scraper backend end-to-end
- Validate that `extractcombine_gui.py` and `extractcombine.py` work together
- Confirm `scraped_extractcombine_gui` folder structure is produced
- Confirm `consolidated_content.txt` includes expected page sections
- Confirm `all_links.txt` and JSON files are generated

### 3. Usability Testing
- Ensure the interface is intuitive for a non-technical user
- Validate button states and status changes
- Confirm log messages are clear and useful
- Verify summary output is easy to read

### 4. Performance Testing
- Confirm the UI remains responsive during scraping
- Validate threading behavior on multi-page scrape
- Confirm the app can scrape at least 10 pages without freezing
- Validate timeout handling

### 5. Regression Testing
- Re-run all functional tests after any code changes
- Confirm no syntax or import errors
- Confirm the product still launches and scrapes

### 6. Market Accuracy Validation
- Cross-reference tool design and positioning with PySimpleGUI documentation
- Confirm `PySimpleGUI` is a stable lightweight framework
- Confirm application packaging approach matches standard Python GUI distribution practices
- Validate that the chosen UX pattern is consistent with comparable scraper tools

## Test Execution Plan

### A. Local product test
1. Install requirements in `.venv`
2. Launch `extractcombine_gui.py`
3. Input `https://example.com`
4. Set `Max Pages = 1`, `Threads = 2`
5. Choose an output folder
6. Start scraping
7. Confirm folder contents and consolidated output
8. Verify no GUI errors occur

### B. Extended product test
1. Launch `extractcombine_gui.py`
2. Input `https://example.com`
3. Set `Max Pages = 5`, `Threads = 4`
4. Start scraping and watch progress
5. Confirm app remains responsive
6. Review output summary and logs
7. Validate `all_links.txt` and JSON output

### C. Accuracy cross-check
1. Confirm PySimpleGUI is recommended for lightweight GUI apps
2. Confirm package requirements are minimal
3. Confirm `requests` and `beautifulsoup4` are standard for scraping
4. Confirm output file structure is sensible for users
5. Compare against existing browser-based scraper UIs

## Success Criteria
- All functional tests pass
- GUI launches and completes a scrape without errors
- Output files are generated and populated
- Logs are visible and contain informative messages
- Presets function correctly
- No syntax or runtime errors in code
- Product documentation is available

## Measurement
- Record pass/fail status for each test step
- Record time taken for each scrape run
- Note any unexpected behavior or UX issues
- Confirm the final state of output files
- Confirm the chosen framework and packaging approach align with docs

## Repeat Process
1. Apply any fixes found during testing
2. Re-run the same test set
3. Verify all previously passing tests still pass
4. Repeat until no errors remain

## Reporting
- Log each test run in a results file
- Track defects and resolution status
- Summarize final result in `GTM_TEST_RESULTS.md` once complete
