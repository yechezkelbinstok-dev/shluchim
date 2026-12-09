import json, sys, urllib.request, urllib.parse, time
def fts(q, n=10):
    u = 'https://archive.org/services/search/beta/page_production/?' + urllib.parse.urlencode(
        {'user_query': q, 'service_backend': 'fts', 'hits_per_page': n, 'page_type': 'search_results'})
    for a in range(3):
        try:
            d = json.load(urllib.request.urlopen(u, timeout=90))
            return d['response']['body']['hits']['hits']
        except Exception as e:
            err = e; time.sleep(3)
    raise err
if __name__ == '__main__':
    for x in fts(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10):
        f = x['fields']; print('##', f['identifier'], f.get('year'), f.get('page_num'))
        for h in (x.get("highlight") or {}).get("text", []): print('   ', h.replace('\n', ' | ')[:300])
