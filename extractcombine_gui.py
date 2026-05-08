import json
import os
import threading
import time
import webbrowser

import PySimpleGUI as sg

from extractcombine import scrape_domain

CONFIG_FILENAME = 'gui_presets.json'


def get_config_path():
    return os.path.join(os.path.dirname(__file__), CONFIG_FILENAME)


def load_presets():
    path = get_config_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save_presets(presets):
    with open(get_config_path(), 'w', encoding='utf-8') as f:
        json.dump(presets, f, indent=2)


def validate_url(url):
    return url.startswith('http://') or url.startswith('https://')


def build_layout(presets):
    preset_names = sorted(presets.keys())
    left_layout = [
        [sg.Text('Base URL:', size=(12, 1)), sg.Input(key='-URL-', size=(42, 1))],
        [sg.Text('Max Pages:', size=(12, 1)), sg.Spin([i for i in range(1, 501)], initial_value=50, key='-MAX-', size=(8, 1))],
        [sg.Text('Threads:', size=(12, 1)), sg.Spin([i for i in range(1, 25)], initial_value=4, key='-THREADS-', size=(8, 1))],
        [sg.Text('Timeout (s):', size=(12, 1)), sg.Input('10', key='-TIMEOUT-', size=(8, 1))],
        [sg.Text('Output Folder:', size=(12, 1)), sg.Input(key='-OUTDIR-', size=(32, 1)), sg.FolderBrowse('Browse')],
        [sg.Text('Dedup Threshold:', size=(12, 1)), sg.Slider(range=(0, 1), resolution=0.05, default_value=0.95, orientation='h', size=(34, 1), key='-DEDUPE-')],
        [sg.Text('User Agent:', size=(12, 1)), sg.Input('Mozilla/5.0 (Windows NT 10.0; Win64; x64)', key='-UA-', size=(42, 1))],
        [
            sg.Text('Preset:', size=(12, 1)),
            sg.Combo(values=preset_names, key='-PRESET-', size=(28, 1), enable_events=True, readonly=True),
            sg.Button('Save Preset', key='-SAVE_PRESET-'),
            sg.Button('Delete Preset', key='-DEL_PRESET-'),
        ],
        [sg.Button('Start', key='-START-', size=(10, 1), button_color=('white', '#4caf50')), sg.Button('Stop', key='-STOP-', size=(10, 1), button_color=('white', '#f44336'), disabled=True), sg.Button('Open Output', key='-OPEN_OUT-', size=(10, 1)), sg.Button('Clear Log', key='-CLEAR_LOG-', size=(10, 1))],
    ]

    right_layout = [
        [sg.Frame('Status', [[sg.Text('Ready', key='-STATUS-', size=(48, 1))]])],
        [sg.Frame('Progress', [[sg.ProgressBar(100, orientation='h', size=(48, 20), key='-PROGRESS-')]])],
        [sg.Frame('Summary', [[sg.Multiline('', key='-SUMMARY-', size=(58, 10), disabled=True, autoscroll=True)]])],
    ]

    layout = [
        [sg.Column(left_layout), sg.VerticalSeparator(), sg.Column(right_layout)],
        [sg.Frame('Log', [[sg.Multiline('', key='-LOG-', size=(105, 15), disabled=True, autoscroll=True)]])],
    ]

    return layout


def append_log(window, message):
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    window['-LOG-'].print(f'[{timestamp}] {message}')


def update_summary(window, metadata):
    summary_lines = [
        f"Scraped pages: {metadata.get('pages_scraped', 0)}",
        f"Total links: {metadata.get('total_links', 0)}",
        f"Internal links: {metadata.get('internal_links', 0)}",
        f"External links: {metadata.get('external_links', 0)}",
        f"Subdomains: {metadata.get('subdomains', 0)}",
        f"Output folder: {metadata.get('output_dir', '')}",
        f"Consolidated file: {metadata.get('consolidated_path', '')}",
        f"Metadata file: {metadata.get('metadata_path', '')}",
    ]
    window['-SUMMARY-'].update('\n'.join(summary_lines))


def load_preset(window, presets, name):
    preset = presets.get(name)
    if not preset:
        return
    window['-URL-'].update(preset.get('url', ''))
    window['-MAX-'].update(preset.get('max_pages', 50))
    window['-THREADS-'].update(preset.get('num_threads', 4))
    window['-TIMEOUT-'].update(preset.get('timeout', 10))
    window['-OUTDIR-'].update(preset.get('output_dir', ''))
    window['-DEDUPE-'].update(preset.get('dedupe_threshold', 0.95))
    window['-UA-'].update(preset.get('user_agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'))


def make_scrape_thread(window, values, stop_event):
    base_url = values['-URL-'].strip()
    max_pages = int(values['-MAX-'])
    num_threads = int(values['-THREADS-'])
    timeout = float(values['-TIMEOUT-'])
    output_dir = values['-OUTDIR-'].strip() or 'scraped_extractcombine_gui'
    dedupe_threshold = float(values['-DEDUPE-'])
    user_agent = values['-UA-'].strip() or None

    def progress_callback(count, maximum):
        window.write_event_value('-PROGRESS-', (count, maximum))

    def log_callback(message):
        window.write_event_value('-LOGMSG-', message)

    def worker_thread():
        try:
            metadata = scrape_domain(
                base_url,
                max_pages=max_pages,
                num_threads=num_threads,
                output_dir=output_dir,
                timeout=timeout,
                user_agent=user_agent,
                dedupe_threshold=dedupe_threshold,
                stop_event=stop_event,
                progress_callback=progress_callback,
                log_callback=log_callback,
            )
            window.write_event_value('-DONE-', metadata)
        except Exception as exc:
            window.write_event_value('-ERROR-', str(exc))

    return threading.Thread(target=worker_thread, daemon=True)


def main():
    sg.theme('DarkBlue3')
    presets = load_presets()
    layout = build_layout(presets)
    window = sg.Window('ExtractCombine GUI', layout, resizable=True, finalize=True)

    worker = None
    stop_event = threading.Event()
    running = False

    while True:
        event, values = window.read(timeout=100)
        if event in (sg.WIN_CLOSED, 'Exit'):
            break

        if event == '-SAVE_PRESET-':
            preset_name = sg.popup_get_text('Preset name:', 'Save Preset')
            if preset_name:
                presets[preset_name] = {
                    'url': values['-URL-'].strip(),
                    'max_pages': int(values['-MAX-']),
                    'num_threads': int(values['-THREADS-']),
                    'timeout': float(values['-TIMEOUT-']),
                    'output_dir': values['-OUTDIR-'].strip(),
                    'dedupe_threshold': float(values['-DEDUPE-']),
                    'user_agent': values['-UA-'].strip(),
                }
                save_presets(presets)
                window['-PRESET-'].update(values=sorted(presets.keys()))
                append_log(window, f"Preset '{preset_name}' saved.")

        if event == '-DEL_PRESET-':
            preset_name = values['-PRESET-']
            if preset_name and preset_name in presets:
                del presets[preset_name]
                save_presets(presets)
                window['-PRESET-'].update(values=sorted(presets.keys()), value='')
                append_log(window, f"Preset '{preset_name}' deleted.")

        if event == '-PRESET-':
            load_preset(window, presets, values['-PRESET-'])
            append_log(window, f"Preset '{values['-PRESET-']}' loaded.")

        if event == '-OPEN_OUT-':
            output_dir = values['-OUTDIR-'].strip() or 'scraped_extractcombine_gui'
            if not os.path.exists(output_dir):
                sg.popup('Output folder does not exist yet.', title='Open Output')
            else:
                try:
                    webbrowser.open(os.path.abspath(output_dir))
                except Exception as exc:
                    sg.popup_error(f'Unable to open folder: {exc}')

        if event == '-CLEAR_LOG-':
            window['-LOG-'].update('')

        if event == '-START-' and not running:
            url = values['-URL-'].strip()
            if not validate_url(url):
                sg.popup_error('Please enter a valid URL starting with http:// or https://')
                continue
            running = True
            stop_event.clear()
            worker = make_scrape_thread(window, values, stop_event)
            worker.start()
            window['-STATUS-'].update('Running...')
            window['-START-'].update(disabled=True)
            window['-STOP-'].update(disabled=False)
            append_log(window, f'Started scraping {url}')

        if event == '-STOP-' and running:
            stop_event.set()
            window['-STATUS-'].update('Stopping...')
            append_log(window, 'Stop request sent. Waiting for current tasks to finish...')
            window['-STOP-'].update(disabled=True)

        if event == '-PROGRESS-':
            count, maximum = values['-PROGRESS-']
            progress = int(min(100, max(0, (count / maximum) * 100))) if maximum else 0
            window['-PROGRESS-'].update(progress)
            window['-STATUS-'].update(f'Scraped {count} of {maximum} pages')

        if event == '-LOGMSG-':
            append_log(window, values['-LOGMSG-'])

        if event == '-DONE-':
            metadata = values['-DONE-']
            running = False
            window['-STATUS-'].update('Completed')
            window['-START-'].update(disabled=False)
            window['-STOP-'].update(disabled=True)
            append_log(window, f"Finished scraping. Saved to {metadata.get('output_dir')}")
            update_summary(window, metadata)
            window['-PROGRESS-'].update(100)

        if event == '-ERROR-':
            error_text = values['-ERROR-']
            running = False
            window['-STATUS-'].update('Error')
            window['-START-'].update(disabled=False)
            window['-STOP-'].update(disabled=True)
            append_log(window, f'Error: {error_text}')
            sg.popup_error(f'An error occurred: {error_text}')

    window.close()


if __name__ == '__main__':
    main()
