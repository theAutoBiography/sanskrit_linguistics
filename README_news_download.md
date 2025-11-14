# Sanskrit News Bulletins Collection Guide

This guide explains how to collect and organize Sanskrit news bulletins from All India Radio and other sources.

## Overview

All India Radio broadcasts Sanskrit news bulletins twice daily:
- **Morning Edition**: 06:55 AM IST (5 minutes)
- **Evening Edition**: 06:20 PM IST (10 minutes)

## Folder Structure

```
raw_data_news/
├── 2024/
│   ├── morning/
│   └── evening/
├── 2025/
│   ├── morning/
│   └── evening/
└── SAMPLE_bulletin_*.txt (examples)
```

Each bulletin is saved in three files:
1. `sanskrit_news_YYYY-MM-DD_edition_devanagari.txt` - Original Devanagari script
2. `sanskrit_news_YYYY-MM-DD_edition_slp1.txt` - SLP1 transliteration
3. `sanskrit_news_YYYY-MM-DD_edition_metadata.json` - Metadata

## Sources

### 1. All India Radio (Primary Source)

#### Method A: Direct from News on Air Website

1. Visit: https://www.newsonair.gov.in/bulletins-city/sanskrit/
2. Find the bulletin for your desired date
3. Save the page or copy the text content
4. Process using our scripts (see below)

#### Method B: Audio Archive with Transcripts

1. Visit: https://newsonair.gov.in/RNU-NSD-Audio-Archive-Search.aspx
2. Filter:
   - Language: Sanskrit (संस्कृत)
   - Date: Select desired date
   - Programme Type: News
3. Download both audio and text (if available)
4. Process using our scripts

### 2. Internet Archive Collections

Several collections archive AIR Sanskrit news:

- **Main Collection**: https://archive.org/details/AIR_SanskritNews
  - Files from June 2018 onwards

- **2014 Collection**: https://archive.org/details/AIRSanskritNews2014
  - Historical bulletins from 2014

- **Text Bulletins (Dec 2020)**:
  - Morning: https://archive.org/details/sanskrit-news-december-2020-morning-text
  - Evening: https://archive.org/details/writereaddata_Bulletins_Text_NSD_2020_Dec_NSD-Sanskrit-Sanskrit-1810-1815-2020121219455

### 3. Other Sanskrit News Sources

- **Samprativartah**: https://www.samprativartah.in/ (Online newspaper)
- **Hindusthan Samachar Sanskrit**: https://sanskrit.hindusthansamachar.in/
- **Navavani**: https://navavani.org.in/wp/news/
- **Sanskrit Samachar**: https://sanskritsamachar.com/
- **Sudharma Daily**: Mysore-based Sanskrit newspaper with e-paper

## Scripts

### 1. Devanagari ↔ SLP1 Converter

Convert between Devanagari and SLP1 (Sanskrit Library Phonetic Basic) transliteration:

```bash
# Convert Devanagari to SLP1
python3 scripts/devanagari_to_slp1.py to_slp1 "संस्कृत समाचारः"
# Output: sMskfta smAcArH

# Convert SLP1 to Devanagari
python3 scripts/devanagari_to_slp1.py to_devanagari "sMskfta smAcArH"
# Output: संस्कृत समाचारः
```

### 2. News Bulletin Processor

Process and organize downloaded bulletins:

```bash
# Process a downloaded HTML file
python3 scripts/download_air_news.py \
  --html bulletin.html \
  --date 2024-01-15 \
  --edition morning

# Generate download instructions for a date range
python3 scripts/download_air_news.py \
  --start 2024-01-01 \
  --end 2024-12-31
```

## Manual Download Process (Recommended)

Since automated downloads are blocked by most sources, here's the manual process:

### For Last 365 Days (from 2024-11-14)

1. **Date Range**: 2023-11-15 to 2024-11-14

2. **For Each Date**:

   a. Visit the AIR Audio Archive:
      - Go to: https://newsonair.gov.in/RNU-NSD-Audio-Archive-Search.aspx
      - Select Language: संस्कृत (Sanskrit)
      - Select Date
      - Find morning (06:55) and evening (18:20) bulletins

   b. Download the transcript:
      - Right-click on the page
      - Select "Inspect" or "Inspect Element" (F12)
      - Find the text content in the HTML
      - Copy the Devanagari text
      - Save to a text file

   c. Process the bulletin:
      ```bash
      # Save copied text to a temporary file
      echo "[paste text here]" > /tmp/bulletin.txt

      # Process it
      python3 scripts/download_air_news.py \
        --html /tmp/bulletin.txt \
        --date 2024-01-15 \
        --edition morning
      ```

3. **Batch Processing**:
   If you have multiple HTML files downloaded:

   ```bash
   for file in downloads/*.html; do
     # Extract date from filename (adjust pattern as needed)
     date=$(echo $file | grep -oP '\d{4}-\d{2}-\d{2}')

     python3 scripts/download_air_news.py \
       --html "$file" \
       --date "$date" \
       --edition morning
   done
   ```

## Browser Automation (Alternative)

For those comfortable with browser automation tools:

### Using Browser Console

1. Open https://newsonair.gov.in/bulletins-city/sanskrit/
2. Press F12 to open Developer Tools
3. Go to Console tab
4. Run JavaScript to extract bulletin text:

```javascript
// Extract Sanskrit bulletin text
let bulletinText = document.querySelector('.bulletin-content')?.innerText ||
                   document.querySelector('.entry-content')?.innerText ||
                   document.body.innerText;

// Copy to clipboard
copy(bulletinText);

console.log('Bulletin text copied to clipboard!');
```

### Using Selenium (Python)

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get('https://newsonair.gov.in/bulletins-city/sanskrit/')

# Wait for content to load
wait = WebDriverWait(driver, 10)
content = wait.until(EC.presence_of_element_located((By.CLASS_NAME, 'bulletin-content')))

# Extract text
bulletin_text = content.text

# Save to file
with open('bulletin.txt', 'w', encoding='utf-8') as f:
    f.write(bulletin_text)

driver.quit()
```

## Data Format

### Devanagari Format
```
# संस्कृत समाचारः
# Date: 2024-11-14
# Edition: Morning
# Source: All India Radio
# Time: 06:55
#======================================================================

आकाशवाणी संस्कृत समाचारः।
[bulletin content in Devanagari]
```

### SLP1 Format
```
# sMskfta smAcArH
# Date: 2024-11-14
# Edition: Morning
# Source: All India Radio
# Time: 06:55
#======================================================================

AkASvARI sMskfta smAcArH।
[bulletin content in SLP1]
```

### Metadata JSON
```json
{
  "date": "2024-11-14",
  "edition": "morning",
  "broadcast_time": "06:55",
  "devanagari_file": "sanskrit_news_2024-11-14_morning_devanagari.txt",
  "slp1_file": "sanskrit_news_2024-11-14_morning_slp1.txt",
  "title": "Sanskrit News Bulletin",
  "source": "All India Radio"
}
```

## SLP1 Transliteration Reference

SLP1 (Sanskrit Library Phonetic Basic) is a ASCII transliteration scheme:

### Vowels
- अ=a, आ=A, इ=i, ई=I, उ=u, ऊ=U
- ऋ=f, ॠ=F, ऌ=x, ॡ=X
- ए=e, ऐ=E, ओ=o, औ=O

### Consonants
- क=k, ख=K, ग=g, घ=G, ङ=N
- च=c, छ=C, ज=j, झ=J, ञ=Y
- ट=w, ठ=W, ड=q, ढ=Q, ण=R
- त=t, थ=T, द=d, ध=D, न=n
- प=p, फ=P, ब=b, भ=B, म=m
- य=y, र=r, ल=l, व=v
- श=S, ष=z, स=s, ह=h

### Special
- ं=M, ः=H, ँ=~
- क्ष=kz, ज्ञ=jY

## Tips

1. **Consistency**: Always save both Devanagari and SLP1 versions
2. **Metadata**: Include date, edition, and source in every file
3. **Verification**: Spot-check conversions for accuracy
4. **Backup**: Keep original downloaded files before processing
5. **Organization**: Follow the YYYY/edition/filename structure

## Troubleshooting

### Access Denied Errors
- Use a regular browser to access the sites
- Don't use automated tools that get blocked
- Consider browser extensions for bulk downloading

### Character Encoding Issues
- Always use UTF-8 encoding
- Test with sample text before bulk processing

### Missing Bulletins
- Check multiple sources (AIR, Archive.org, YouTube)
- Some dates may not have bulletins (holidays, technical issues)

## Contact & Resources

- **All India Radio News**: https://newsonair.gov.in/
- **Prasar Bharati**: https://prasarbharati.gov.in/air-news/
- **Sanskrit Documents**: https://sanskritdocuments.org/sanskritnews/
- **Internet Archive**: https://archive.org/details/AIR_SanskritNews

## Progress Tracking

For the last 365 days (2023-11-15 to 2024-11-14):
- Total days: 366 (2024 is a leap year)
- Total bulletins: 732 (2 per day)
- Morning bulletins: 366
- Evening bulletins: 366

Create a checklist or use the provided scripts to track your progress.
