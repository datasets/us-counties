#!/bin/sh
# Download the Census Bureau 2025 county Gazetteer and Vintage 2025 county population estimates (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -sSf -A "$UA" -o 2025_Gaz_counties_national.zip https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2025_Gazetteer/2025_Gaz_counties_national.zip
curl -sSf -A "$UA" -o co-est2025-alldata.csv https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv
shasum -a 256 2025_Gaz_counties_national.zip co-est2025-alldata.csv > SHA256SUMS
