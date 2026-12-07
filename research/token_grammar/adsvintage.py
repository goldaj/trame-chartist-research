"""Metadata-only audit. No worksheet data is read."""
import argparse
import collections
import hashlib
import io
import json
import pathlib
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

URL = ('https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/'
       'ads/ADS_All_Vintages-zip.zip?hash=4E6B77E5055CA510D1E653F4DD7395C2&la=en&sc_lang=en')
LIMIT = 8 * 1024**2
MEMBER = 24 * 1024**2
XML = 256 * 1024

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def read_cap(stream, n):
    b = stream.read(n + 1)
    if len(b) > n:
        raise ValueError('size cap exceeded')
    return b

def fetch():
    request = urllib.request.Request(URL, headers={'User-Agent':'TRAME-source-audit/1.0'})
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=16) as r:
        return read_cap(r, LIMIT)

def inspect(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        members = [x for x in z.infolist() if not x.is_dir()]
        extensions = dict(collections.Counter(pathlib.PurePosixPath(x.filename).suffix.lower()
                                              for x in members))
        xlsx = [x for x in members if x.filename.lower().endswith('.xlsx')]
        result = {'archive_bytes':len(data), 'archive_sha256':hashlib.sha256(data).hexdigest(),
                  'member_types':extensions,'worksheet_values_read':0}
        if len(xlsx) != 1 or xlsx[0].file_size > MEMBER:
            return dict(result, workbook_inventory='skipped: cardinality or size')
        with z.open(xlsx[0]) as stream:
            nested = read_cap(stream, MEMBER)
        with zipfile.ZipFile(io.BytesIO(nested)) as book:
            x = book.getinfo('xl/workbook.xml')
            if x.file_size > XML:
                return dict(result, workbook_inventory='skipped: metadata size')
            with book.open(x) as stream:
                root = ET.fromstring(read_cap(stream, XML))
            names = [e.get('name') for e in root.findall('.//{*}sheets/{*}sheet')]
            return dict(result, workbook_inventory='read',
                        worksheet_parts=sum(n.startswith('xl/worksheets/sheet') and
                                            n.endswith('.xml') for n in book.namelist()),
                        sheet_names=names)

def packed(rows):
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w') as z:
        for path, data in rows.items():
            z.writestr(path, data)
    return out.getvalue()

def fixtures():
    nested = packed({'xl/workbook.xml':'<workbook><sheets><sheet name="Vintage"/></sheets></workbook>',
                     'xl/worksheets/sheet1.xml':'deliberately invalid XML'})
    r = inspect(packed({'test.xlsx':nested}))
    assert r['sheet_names'] == ['Vintage'] and r['worksheet_values_read'] == 0
    assert r['worksheet_parts'] == 1
    assert inspect(packed({'x.txt':'vintage unknown'}))['workbook_inventory'].startswith('skipped')
    try:
        read_cap(io.BytesIO(b'1234'), 3)
    except ValueError:
        pass
    else:
        raise AssertionError('cap ignored')
    try:
        inspect(b'html')
    except zipfile.BadZipFile:
        pass
    else:
        raise AssertionError('non-ZIP accepted')
    return 4

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cache', type=pathlib.Path, required=True)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    passed = fixtures()
    marker = args.cache.with_suffix('.failure.json')
    if args.fetch and not (marker.exists() or args.cache.exists()):
        try:
            args.cache.write_bytes(fetch())
        except urllib.error.HTTPError as ex:
            marker.write_text(json.dumps({'http_error':ex.code}))
        except (urllib.error.URLError, TimeoutError, ValueError) as ex:
            marker.write_text(json.dumps({'fetch_failure':str(ex)}))
    if marker.exists():
        r = json.loads(marker.read_text())
    else:
        try:
            with args.cache.open('rb') as stream:
                r = inspect(read_cap(stream, LIMIT))
        except (zipfile.BadZipFile, KeyError, ValueError, ET.ParseError) as ex:
            r = {'inventory_failure':str(ex)}
    print(json.dumps(dict(r, fixtures_passed=passed, btc_fit=False), sort_keys=True,
                     ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
