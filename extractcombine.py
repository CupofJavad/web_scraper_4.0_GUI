import requests
from bs4 import BeautifulSoup
import urllib.parse
import os
import json
import threading
import queue
from collections import Counter
import re
from bs4 import XMLParsedAsHTMLWarning
import warnings

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)


def sanitize_filename(filename):
    """Remove invalid characters for filenames."""
    return re.sub(r'[<>:"/\\|?*]', '_', filename)


def clean_text(text):
    """Normalize whitespace and collapse repeated blank lines."""
    lines = [re.sub(r'\s+', ' ', line).strip() for line in text.splitlines()]
    cleaned = []
    for line in lines:
        if not line:
            if cleaned and cleaned[-1] == '':
                continue
            cleaned.append('')
        else:
            cleaned.append(line)
    return '\n'.join(cleaned).strip()


def normalize_url(base_url, url):
    """Normalize URL by removing fragments and enforcing the base scheme/netloc."""
    base_parsed = urllib.parse.urlparse(base_url)
    parsed_url = urllib.parse.urlparse(url)

    scheme = base_parsed.scheme
    netloc = parsed_url.netloc or base_parsed.netloc
    path = parsed_url.path.rstrip('/')
    params = parsed_url.params
    query = parsed_url.query
    fragment = ''

    normalized_url = urllib.parse.urlunparse((scheme, netloc, path, params, query, fragment))
    return normalized_url


def get_domain(url):
    return urllib.parse.urlparse(url).netloc


def is_internal_link(link, base_domain):
    try:
        parsed = urllib.parse.urlparse(link)
        return parsed.scheme in ('http', 'https') and parsed.netloc == base_domain
    except Exception:
        return False


def categorize_links(base_url, links):
    base_domain = get_domain(base_url)
    internal_pages = set()
    external_links = set()
    subdomains = set()

    for link in links:
        try:
            parsed = urllib.parse.urlparse(link)
            if parsed.scheme not in ('http', 'https'):
                continue
            if parsed.netloc == base_domain:
                internal_pages.add(link)
            elif parsed.netloc and parsed.netloc.endswith('.' + base_domain.split('.', 1)[1]):
                subdomains.add(link)
            else:
                external_links.add(link)
        except Exception:
            continue

    return internal_pages, external_links, subdomains


def scrape_page(url, timeout=10, user_agent=None, log_callback=None):
    try:
        headers = {
            'User-Agent': user_agent or 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        for tag in soup(['script', 'style']):
            tag.extract()

        raw_text = soup.get_text(separator='\n')
        text = clean_text(raw_text)

        links = set()
        for a in soup.find_all('a', href=True):
            full_url = urllib.parse.urljoin(url, a['href'])
            normalized = normalize_url(url, full_url)
            links.add(normalized)

        return text, links, None
    except Exception as e:
        message = f"Error scraping {url}: {e}"
        if log_callback:
            log_callback(message)
        else:
            print(message)
        return "", set(), str(e)


def worker(q, results, visited, pending, lock, base_domain, max_pages, timeout, user_agent, stop_event, progress_callback, log_callback):
    while True:
        url = q.get()
        if url is None:
            q.task_done()
            break
        if stop_event and stop_event.is_set():
            q.task_done()
            continue
        with lock:
            if url in visited:
                q.task_done()
                continue
            visited.add(url)
            pending.discard(url)

        if log_callback:
            log_callback(f"Scraping: {url}")

        text, links, error = scrape_page(url, timeout=timeout, user_agent=user_agent, log_callback=log_callback)
        with lock:
            results[url] = {'text': text, 'links': list(links), 'error': error}

            if progress_callback:
                progress_callback(len(results), max_pages)

            for link in sorted(links):
                if len(visited) + len(pending) >= max_pages:
                    break
                if is_internal_link(link, base_domain):
                    if link not in visited and link not in pending:
                        pending.add(link)
                        q.put(link)

        q.task_done()


def deduplicate_texts(results, threshold=0.95):
    if not results:
        return

    texts = [data['text'] for data in results.values()]
    num_texts = len(texts)
    if num_texts < 2:
        return

    line_counts = Counter()
    for text in texts:
        unique_lines = set(line for line in text.split('\n') if line.strip())
        for line in unique_lines:
            line_counts[line] += 1

    common_lines = {line for line, count in line_counts.items() if count / num_texts > threshold}

    for url, data in results.items():
        lines = data['text'].split('\n')
        unique_lines = [line for line in lines if line not in common_lines]
        data['text'] = clean_text('\n'.join(unique_lines))


def scrape_domain(
    base_url,
    max_pages=50,
    num_threads=4,
    output_dir="scraped_extractcombine",
    timeout=10,
    user_agent=None,
    dedupe_threshold=0.95,
    stop_event=None,
    progress_callback=None,
    log_callback=None,
):
    os.makedirs(output_dir, exist_ok=True)

    normalized_base = normalize_url(base_url, base_url)
    base_domain = get_domain(base_url)
    visited = set()
    pending = {normalized_base}
    results = {}
    q = queue.Queue()
    q.put(normalized_base)

    lock = threading.Lock()
    threads = []
    for _ in range(num_threads):
        t = threading.Thread(
            target=worker,
            args=(
                q,
                results,
                visited,
                pending,
                lock,
                base_domain,
                max_pages,
                timeout,
                user_agent,
                stop_event,
                progress_callback,
                log_callback,
            ),
            daemon=True,
        )
        t.start()
        threads.append(t)

    q.join()

    for _ in range(num_threads):
        q.put(None)
    for t in threads:
        t.join()

    all_links = set()
    for data in results.values():
        all_links.update(data['links'])

    internal, external, subdomains = categorize_links(base_url, all_links)

    deduplicate_texts(results, threshold=dedupe_threshold)
    metadata = save_organized_data(results, internal, external, subdomains, output_dir)

    metadata.update(
        {
            'success': True,
            'pages_scraped': len(results),
            'total_links': len(all_links),
            'output_dir': output_dir,
        }
    )
    return metadata


def save_organized_data(results, internal, external, subdomains, output_dir):
    text_dir = os.path.join(output_dir, 'text')
    links_dir = os.path.join(output_dir, 'links')
    metadata_dir = os.path.join(output_dir, 'metadata')

    os.makedirs(text_dir, exist_ok=True)
    os.makedirs(links_dir, exist_ok=True)
    os.makedirs(metadata_dir, exist_ok=True)

    for url, data in results.items():
        filename = urllib.parse.urlparse(url).path.replace('/', '_').strip('_') or 'homepage'
        filename = sanitize_filename(filename)
        filename += '.txt'
        filepath = os.path.join(text_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(clean_text(data['text']))

    with open(os.path.join(links_dir, 'internal_links.json'), 'w', encoding='utf-8') as f:
        json.dump(sorted(internal), f, indent=2)
    with open(os.path.join(links_dir, 'external_links.json'), 'w', encoding='utf-8') as f:
        json.dump(sorted(external), f, indent=2)
    with open(os.path.join(links_dir, 'subdomains.json'), 'w', encoding='utf-8') as f:
        json.dump(sorted(subdomains), f, indent=2)

    all_links = sorted(set(internal) | set(external) | set(subdomains))
    with open(os.path.join(links_dir, 'all_links.txt'), 'w', encoding='utf-8') as f:
        for link in all_links:
            f.write(link + '\n')

    consolidated_path = os.path.join(output_dir, 'consolidated_content.txt')
    with open(consolidated_path, 'w', encoding='utf-8') as f:
        for url in sorted(results.keys()):
            data = results[url]
            filename = urllib.parse.urlparse(url).path.replace('/', '_').strip('_') or 'homepage'
            f.write(f"=== {filename} ({url}) ===\n")
            f.write(clean_text(data['text']) + '\n\n')

    with open(os.path.join(metadata_dir, 'scraped_data.json'), 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)

    print(f"Scraped {len(results)} pages. Data saved in {output_dir}")

    return {
        'pages': len(results),
        'internal_links': len(internal),
        'external_links': len(external),
        'subdomains': len(subdomains),
        'metadata_path': os.path.join(metadata_dir, 'scraped_data.json'),
        'consolidated_path': os.path.join(output_dir, 'consolidated_content.txt'),
    }


if __name__ == "__main__":
    print("ExtractCombine: Clean Web Scraper and Consolidator")
    base_url = input("Enter base URL (e.g., https://example.com): ").strip()
    max_pages = int(input("Max pages to scrape (default 50): ") or 50)
    num_threads = int(input("Number of threads (default 4): ") or 4)
    output_dir = input("Output directory (default scraped_extractcombine): ").strip() or "scraped_extractcombine"

    scrape_domain(base_url, max_pages, num_threads, output_dir)
