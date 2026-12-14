import json
from pathlib import Path
import sqlite3
import sys


source = Path(sys.argv[1]).resolve().as_uri() + '?mode=ro'
with sqlite3.connect(source, uri=True) as db:
    rows = db.execute('''
        SELECT c.id, c.name, r.id, r.name, f.id, f.name
        FROM sp_city AS c
        JOIN sp_region AS r ON r.id = c.sp_region_id
        JOIN sp_fo AS f ON f.id = r.sp_fo_id
        ORDER BY c.id
    ''').fetchall()
    count = db.execute('SELECT count(*) FROM sp_city').fetchone()[0]

if not count or len(rows) != count:
    raise SystemExit('The join must return exactly one row per city.')

for city_id, city, region_id, region, district_id, district in rows:
    print(json.dumps({
        '_id': city_id,
        'city': city,
        'region': {'id': region_id, 'name': region},
        'district': {'id': district_id, 'name': district},
    }, ensure_ascii=False))
