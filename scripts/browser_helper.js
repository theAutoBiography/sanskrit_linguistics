/**
 * Browser Helper Script for Downloading Sanskrit News Bulletins
 *
 * Usage:
 * 1. Open the Sanskrit news bulletin page in your browser
 * 2. Open Developer Tools (F12)
 * 3. Go to Console tab
 * 4. Paste and run this script
 * 5. The bulletin text will be copied to your clipboard
 */

(function() {
    'use strict';

    console.log('🔍 Sanskrit News Bulletin Extractor');
    console.log('=' .repeat(50));

    // Try different selectors to find the bulletin content
    const selectors = [
        '.bulletin-content',
        '.entry-content',
        '.post-content',
        '.news-content',
        '.article-content',
        'article',
        '.content',
        'main'
    ];

    let bulletinElement = null;
    let bulletinText = '';

    // Try each selector
    for (const selector of selectors) {
        bulletinElement = document.querySelector(selector);
        if (bulletinElement) {
            console.log(`✓ Found content using selector: ${selector}`);
            break;
        }
    }

    if (!bulletinElement) {
        console.warn('⚠ Could not find bulletin content automatically');
        console.log('📋 Attempting to extract from body...');
        bulletinElement = document.body;
    }

    // Extract text
    bulletinText = bulletinElement.innerText;

    // Try to find the date
    let dateMatch = bulletinText.match(/\d{1,2}[-/]\d{1,2}[-/]\d{4}/);
    let date = dateMatch ? dateMatch[0] : 'Unknown';

    // Try to determine edition (morning/evening)
    let edition = 'unknown';
    if (bulletinText.includes('06:55') || bulletinText.includes('0655') ||
        bulletinText.includes('प्रातः') || bulletinText.includes('morning')) {
        edition = 'morning';
    } else if (bulletinText.includes('18:20') || bulletinText.includes('1820') ||
               bulletinText.includes('सायं') || bulletinText.includes('evening')) {
        edition = 'evening';
    }

    // Create formatted output
    const output = `# संस्कृत समाचारः
# Date: ${date}
# Edition: ${edition}
# Source: ${window.location.href}
# Extracted: ${new Date().toISOString()}
#======================================================================

${bulletinText}`;

    // Copy to clipboard
    if (navigator.clipboard) {
        navigator.clipboard.writeText(output).then(() => {
            console.log('✓ Bulletin text copied to clipboard!');
        }).catch(err => {
            console.error('✗ Failed to copy to clipboard:', err);
            console.log('\n📋 Bulletin text:\n');
            console.log(output);
        });
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = output;
        document.body.appendChild(textArea);
        textArea.select();
        try {
            document.execCommand('copy');
            console.log('✓ Bulletin text copied to clipboard!');
        } catch (err) {
            console.error('✗ Failed to copy to clipboard:', err);
            console.log('\n📋 Bulletin text:\n');
            console.log(output);
        }
        document.body.removeChild(textArea);
    }

    // Display summary
    console.log('\n📊 Summary:');
    console.log(`   Date: ${date}`);
    console.log(`   Edition: ${edition}`);
    console.log(`   Length: ${bulletinText.length} characters`);
    console.log(`   Source: ${window.location.href}`);
    console.log('\n💾 Next steps:');
    console.log('   1. Save the copied text to a file');
    console.log('   2. Process with: python3 scripts/download_air_news.py --html <file> --date <date> --edition <edition>');

    // Return the data for further processing if needed
    return {
        date: date,
        edition: edition,
        text: bulletinText,
        formatted: output,
        url: window.location.href
    };
})();
