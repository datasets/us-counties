Half of Americans live in 145 of the 3,144 US counties; Los Angeles County has 9.7 million people and Loving County, Texas, 52. Every US county with its FIPS code, land and water area, location and population for 2020-2025. From the US Census Bureau.

This is a frozen snapshot of the 2025 Gazetteer and the Vintage 2025 population estimates, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Concentrated.** Half of the 342 million people in the 50 states and DC live in the 145 most populous counties; the median county has about 26,000 people.
- **The extremes**: Los Angeles County (9.7 million) and Loving County, Texas (52).
- **Fastest growing**: Kaufman County, Texas, grew 42% between July 2020 and July 2025, ahead of Long County, Georgia (33%) and Jasper County, South Carolina (32%).

## Data

### data/us-counties.csv

One row per county or county-equivalent (3,222 rows): `fips` (five digits), `state_fips`, `county_fips`, `state_abbr`, `state`, `county`, `ansi_code`, land and water area (square miles and square metres), `latitude` and `longitude` of the internal point, and population: the April 2020 estimates base and 1 July estimates for 2020-2025.

County-equivalents include Louisiana's parishes, Alaska's boroughs and census areas, independent cities in Virginia and elsewhere, Connecticut's nine planning regions (which replaced its eight counties in Census geography from 2022) and Puerto Rico's 78 municipios, which have area but no population in these estimates.

Values come from the two Census files unchanged, joined on the FIPS code.

## Caveats

- **Estimates.** Population figures are the Census Bureau's Vintage 2025 estimates, which are revised each year.
- **Connecticut** uses planning regions, so its codes (091xx) do not match older county-based data.

## Source and licence

Sources: US Census Bureau, 2025 Gazetteer Files, Counties (https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_Gaz_counties_national.zip) and County Population Totals: 2020-2025, Vintage 2025 (https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv), retrieved 19 December 2026. `archive/` holds both files as downloaded and `SHA256SUMS`.

Licence: public domain. The data are a work of the US federal government and are not subject to copyright in the United States. Please credit the US Census Bureau.

## Upkeep

Frozen snapshot. The Census Bureau publishes a new Gazetteer and population vintage each year under new file names; to update, change the URLs in `scripts/fetch.sh`, run it and `python3 scripts/build.py`, and update the figures quoted here.
