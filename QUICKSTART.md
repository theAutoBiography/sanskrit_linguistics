# Quick Start Guide: Sanskrit News Collection

## Goal
Collect 365 days of Sanskrit news bulletins from All India Radio in both Devanagari and SLP1 format.

## Setup (One-time)

```bash
# Install dependencies
pip install -r requirements.txt

# Verify scripts are working
python3 scripts/devanagari_to_slp1.py to_slp1 "संस्कृत"
# Should output: sMskfta
```

## Collection Methods

### Method 1: Browser Console (Easiest)

1. **Visit the bulletin page**:
   - Go to: https://newsonair.gov.in/bulletins-city/sanskrit/
   - Or: https://newsonair.gov.in/RNU-NSD-Audio-Archive-Search.aspx

2. **Open Developer Tools**:
   - Press `F12` or right-click → "Inspect"

3. **Run the extractor**:
   - Copy the contents of `scripts/browser_helper.js`
   - Paste into the Console tab
   - Press Enter

4. **Save the bulletin**:
   - The text is now in your clipboard
   - Save to a file: `bulletin_YYYY-MM-DD_morning.txt`

5. **Process the bulletin**:
   ```bash
   python3 scripts/download_air_news.py \
     --html bulletin_2024-01-15_morning.txt \
     --date 2024-01-15 \
     --edition morning
   ```

6. **Repeat** for evening edition and other dates

### Method 2: Manual Copy-Paste

1. Visit the bulletin page
2. Copy the Sanskrit text
3. Save to a text file
4. Process with the script (step 5 above)

### Method 3: Archive.org Collections

For historical data (2018-2020):

1. Visit: https://archive.org/details/AIR_SanskritNews
2. Browse available dates
3. Download HTML files
4. Process with our scripts

## Target Date Range

**Last 365 days from 2024-11-14:**
- Start: 2023-11-15
- End: 2024-11-14
- Total: 366 days (2024 is leap year)
- Total bulletins: 732 (morning + evening)

## Progress Tracking

Create a simple tracking file:

```bash
# Generate checklist
python3 scripts/download_air_news.py --start 2023-11-15 --end 2024-11-14 > download_checklist.txt
```

## Automation Tips

### Batch Processing

If you download multiple files at once:

```bash
# Process all files in a directory
for file in downloads/*.txt; do
  # Extract date from filename (adjust pattern as needed)
  date=$(basename "$file" | grep -oP '\d{4}-\d{2}-\d{2}')
  edition=$(basename "$file" | grep -oP '(morning|evening)')

  if [ -n "$date" ] && [ -n "$edition" ]; then
    python3 scripts/download_air_news.py \
      --html "$file" \
      --date "$date" \
      --edition "$edition"
  fi
done
```

### Using Selenium (Advanced)

For automated browser control, see `README_news_download.md` for Selenium examples.

## Verification

Check your progress:

```bash
# Count downloaded bulletins
find raw_data_news -name "*_devanagari.txt" | wc -l
find raw_data_news -name "*_slp1.txt" | wc -l

# List all dates collected
find raw_data_news -name "*_metadata.json" | xargs -I {} basename {} | \
  grep -oP '\d{4}-\d{2}-\d{2}' | sort | uniq
```

## File Organization

After processing, your directory will look like:

```
raw_data_news/
├── 2023/
│   ├── morning/
│   │   ├── sanskrit_news_2023-11-15_morning_devanagari.txt
│   │   ├── sanskrit_news_2023-11-15_morning_slp1.txt
│   │   └── sanskrit_news_2023-11-15_morning_metadata.json
│   └── evening/
│       ├── sanskrit_news_2023-11-15_evening_devanagari.txt
│       ├── sanskrit_news_2023-11-15_evening_slp1.txt
│       └── sanskrit_news_2023-11-15_evening_metadata.json
└── 2024/
    ├── morning/
    └── evening/
```

## Common Issues

### "Access Denied" errors
→ Use a regular browser, not automated tools

### Character encoding problems
→ Ensure files are saved as UTF-8

### Missing dates
→ Some dates may not have bulletins due to holidays or technical issues

### Conversion errors
→ Check the sample files to verify the script is working correctly

## Getting Help

See `README_news_download.md` for detailed documentation.

## Next Steps

After collecting all bulletins:
1. Verify data completeness
2. Create analysis scripts
3. Build a searchable corpus
4. Extract linguistic patterns
