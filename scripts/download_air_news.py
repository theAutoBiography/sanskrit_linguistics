#!/usr/bin/env python3
"""
Script to download All India Radio Sanskrit news bulletins
This script provides a framework for downloading and organizing Sanskrit news transcripts
"""

import os
import sys
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from devanagari_to_slp1 import devanagari_to_slp1

class AIRNewsDownloader:
    """Download and process All India Radio Sanskrit news bulletins"""

    def __init__(self, output_dir="raw_data_news"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # AIR Sanskrit news broadcast times
        self.broadcast_times = {
            'morning': '06:55',
            'evening': '18:20'
        }

    def create_directory_structure(self, year, edition):
        """Create directory structure for organizing bulletins"""
        dir_path = self.output_dir / str(year) / edition
        dir_path.mkdir(parents=True, exist_ok=True)
        return dir_path

    def save_bulletin(self, date, edition, devanagari_text, metadata=None):
        """
        Save bulletin in both Devanagari and SLP1 format

        Args:
            date: datetime object
            edition: 'morning' or 'evening'
            devanagari_text: Sanskrit text in Devanagari script
            metadata: Optional dict with additional info (title, source, etc.)
        """
        year = date.year
        dir_path = self.create_directory_structure(year, edition)

        # Create filename
        date_str = date.strftime('%Y-%m-%d')
        base_filename = f"sanskrit_news_{date_str}_{edition}"

        # Convert to SLP1
        slp1_text = devanagari_to_slp1(devanagari_text)

        # Save Devanagari version
        devanagari_file = dir_path / f"{base_filename}_devanagari.txt"
        with open(devanagari_file, 'w', encoding='utf-8') as f:
            if metadata:
                f.write(f"# {metadata.get('title', 'Sanskrit News')}\n")
                f.write(f"# Date: {date_str}\n")
                f.write(f"# Edition: {edition.capitalize()}\n")
                f.write(f"# Source: {metadata.get('source', 'All India Radio')}\n")
                f.write(f"# Time: {self.broadcast_times.get(edition, 'N/A')}\n")
                f.write("#" + "="*70 + "\n\n")
            f.write(devanagari_text)

        # Save SLP1 version
        slp1_file = dir_path / f"{base_filename}_slp1.txt"
        with open(slp1_file, 'w', encoding='utf-8') as f:
            if metadata:
                f.write(f"# {metadata.get('title', 'Sanskrit News')}\n")
                f.write(f"# Date: {date_str}\n")
                f.write(f"# Edition: {edition.capitalize()}\n")
                f.write(f"# Source: {metadata.get('source', 'All India Radio')}\n")
                f.write(f"# Time: {self.broadcast_times.get(edition, 'N/A')}\n")
                f.write("#" + "="*70 + "\n\n")
            f.write(slp1_text)

        # Save metadata as JSON
        metadata_file = dir_path / f"{base_filename}_metadata.json"
        full_metadata = {
            'date': date_str,
            'edition': edition,
            'broadcast_time': self.broadcast_times.get(edition),
            'devanagari_file': str(devanagari_file.name),
            'slp1_file': str(slp1_file.name),
            **(metadata or {})
        }
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(full_metadata, f, ensure_ascii=False, indent=2)

        print(f"✓ Saved bulletin for {date_str} ({edition})")
        return devanagari_file, slp1_file, metadata_file

    def download_from_newsonair(self, date, edition='morning'):
        """
        Attempt to download from newsonair.gov.in
        NOTE: This may require manual intervention due to access restrictions

        Args:
            date: datetime object
            edition: 'morning' or 'evening'
        """
        # This is a placeholder - actual URLs would need to be discovered
        # through browser inspection as mentioned by the user

        print(f"⚠ Automated download from newsonair.gov.in is blocked")
        print(f"  Please manually download the bulletin for {date.strftime('%Y-%m-%d')} ({edition})")
        print(f"  Visit: https://www.newsonair.gov.in/bulletins-city/sanskrit/")
        print(f"  Or use the archive search: https://newsonair.gov.in/RNU-NSD-Audio-Archive-Search.aspx")

        return None

    def download_from_archive_org(self, identifier):
        """
        Download from Internet Archive

        Args:
            identifier: Archive.org identifier
        """
        print(f"⚠ Archive.org downloads are currently blocked")
        print(f"  Please manually download from: https://archive.org/details/{identifier}")

        return None

    def process_html_bulletin(self, html_file_path):
        """
        Process an HTML bulletin file (e.g., from archive.org or newsonair)

        Args:
            html_file_path: Path to HTML file
        """
        with open(html_file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        soup = BeautifulSoup(html_content, 'html.parser')

        # Extract Devanagari text (this is a generic parser - may need adjustment)
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()

        # Get text
        text = soup.get_text()

        # Clean up
        lines = (line.strip() for line in text.splitlines())
        text = '\n'.join(line for line in lines if line)

        return text

    def generate_date_range(self, start_date, end_date):
        """Generate list of dates between start and end"""
        dates = []
        current = start_date
        while current <= end_date:
            dates.append(current)
            current += timedelta(days=1)
        return dates


def main():
    parser = argparse.ArgumentParser(
        description='Download All India Radio Sanskrit news bulletins',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a downloaded HTML file
  python download_air_news.py --html bulletin.html --date 2024-01-15 --edition morning

  # Generate instructions for a date range
  python download_air_news.py --start 2024-01-01 --end 2024-12-31
        """
    )

    parser.add_argument('--html', help='Path to downloaded HTML bulletin file')
    parser.add_argument('--date', help='Date in YYYY-MM-DD format')
    parser.add_argument('--edition', choices=['morning', 'evening'], default='morning')
    parser.add_argument('--start', help='Start date for range (YYYY-MM-DD)')
    parser.add_argument('--end', help='End date for range (YYYY-MM-DD)')
    parser.add_argument('--output', default='raw_data_news', help='Output directory')

    args = parser.parse_args()

    downloader = AIRNewsDownloader(args.output)

    if args.html:
        # Process a downloaded HTML file
        if not args.date:
            print("Error: --date is required when processing HTML file")
            sys.exit(1)

        date = datetime.strptime(args.date, '%Y-%m-%d')
        devanagari_text = downloader.process_html_bulletin(args.html)

        metadata = {
            'title': 'Sanskrit News Bulletin',
            'source': 'All India Radio',
            'original_file': args.html
        }

        downloader.save_bulletin(date, args.edition, devanagari_text, metadata)

    elif args.start and args.end:
        # Generate instructions for date range
        start = datetime.strptime(args.start, '%Y-%m-%d')
        end = datetime.strptime(args.end, '%Y-%m-%d')
        dates = downloader.generate_date_range(start, end)

        print(f"\n📋 Instructions for downloading {len(dates)} days of Sanskrit news:\n")
        print("1. Visit: https://www.newsonair.gov.in/RNU-NSD-Audio-Archive-Search.aspx")
        print("2. Select Language: Sanskrit")
        print("3. For each date from {} to {}:".format(args.start, args.end))
        print("   - Download both morning (06:55) and evening (18:20) bulletins")
        print("   - Save the HTML/text content")
        print("   - Run: python download_air_news.py --html <file> --date <date> --edition <morning/evening>")
        print(f"\nTotal bulletins to download: {len(dates) * 2} (morning + evening)")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
