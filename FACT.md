# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=[x for x in csv.DictReader(open('data/us-counties.csv')) if x['population_2025']]
p=lambda x: int(x['population_2025']); s=sorted(r, key=p)
tot=sum(map(p, r)); cum=0
for i, v in enumerate(sorted(map(p, r), reverse=True)):
    cum+=v
    if cum>=tot/2: print('half in', i+1); break
print(len(r), tot, s[-1]['county'], p(s[-1]), s[0]['county'], s[0]['state'], p(s[0]), sorted(map(p, r))[len(r)//2])
g=sorted(r, key=lambda x: p(x)/int(x['population_2020'])); print([(x['county'], x['state'], p(x)/int(x['population_2020'])-1) for x in g[-3:]])
PY
```

Expected: 3,144 counties with population (50 states + DC), total 341,784,857; half in 145 counties; LA 9,694,934; Loving County TX 52; median 26,230.5. Growth 2020-2025 (July to July): Kaufman TX +42.2%, Long GA +32.6%, Jasper SC +32.2%. 3,222 rows incl. 78 PR municipios and 9 CT planning regions.
