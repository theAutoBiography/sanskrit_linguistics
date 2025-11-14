#!/usr/bin/env python3
"""
Progress Tracker for Sanskrit News Collection
Tracks which bulletins have been downloaded and which are missing
"""

import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from collections import defaultdict


class ProgressTracker:
    """Track progress of Sanskrit news bulletin collection"""

    def __init__(self, data_dir="raw_data_news", start_date=None, end_date=None):
        self.data_dir = Path(data_dir)

        # Default to last 365 days
        if not end_date:
            end_date = datetime.now()
        if not start_date:
            start_date = end_date - timedelta(days=365)

        self.start_date = start_date if isinstance(start_date, datetime) else \
                         datetime.strptime(start_date, '%Y-%m-%d')
        self.end_date = end_date if isinstance(end_date, datetime) else \
                       datetime.strptime(end_date, '%Y-%m-%d')

        self.editions = ['morning', 'evening']

    def get_date_range(self):
        """Generate list of dates in range"""
        dates = []
        current = self.start_date
        while current <= self.end_date:
            dates.append(current)
            current += timedelta(days=1)
        return dates

    def check_bulletin_exists(self, date, edition):
        """Check if bulletin exists for given date and edition"""
        year = date.year
        date_str = date.strftime('%Y-%m-%d')

        # Check for metadata file
        metadata_file = self.data_dir / str(year) / edition / \
                       f"sanskrit_news_{date_str}_{edition}_metadata.json"

        if metadata_file.exists():
            # Verify all three files exist
            base_name = f"sanskrit_news_{date_str}_{edition}"
            dir_path = self.data_dir / str(year) / edition

            devanagari_file = dir_path / f"{base_name}_devanagari.txt"
            slp1_file = dir_path / f"{base_name}_slp1.txt"

            if devanagari_file.exists() and slp1_file.exists():
                return True, metadata_file
            else:
                return False, None

        return False, None

    def scan_progress(self):
        """Scan directory and generate progress report"""
        dates = self.get_date_range()
        total_bulletins = len(dates) * len(self.editions)

        collected = []
        missing = []

        for date in dates:
            for edition in self.editions:
                exists, metadata_file = self.check_bulletin_exists(date, edition)

                bulletin_info = {
                    'date': date.strftime('%Y-%m-%d'),
                    'edition': edition,
                    'exists': exists
                }

                if exists:
                    # Load metadata for additional info
                    try:
                        with open(metadata_file, 'r', encoding='utf-8') as f:
                            metadata = json.load(f)
                            bulletin_info['metadata'] = metadata
                    except:
                        pass
                    collected.append(bulletin_info)
                else:
                    missing.append(bulletin_info)

        return {
            'total_expected': total_bulletins,
            'collected': len(collected),
            'missing': len(missing),
            'percentage': (len(collected) / total_bulletins * 100) if total_bulletins > 0 else 0,
            'collected_bulletins': collected,
            'missing_bulletins': missing,
            'date_range': {
                'start': self.start_date.strftime('%Y-%m-%d'),
                'end': self.end_date.strftime('%Y-%m-%d'),
                'days': len(dates)
            }
        }

    def print_summary(self):
        """Print progress summary"""
        progress = self.scan_progress()

        print("\n" + "="*70)
        print("Sanskrit News Collection Progress Report")
        print("="*70)

        print(f"\n📅 Date Range: {progress['date_range']['start']} to {progress['date_range']['end']}")
        print(f"   Total Days: {progress['date_range']['days']}")

        print(f"\n📊 Progress:")
        print(f"   ✓ Collected: {progress['collected']} / {progress['total_expected']} bulletins")
        print(f"   ✗ Missing:   {progress['missing']} / {progress['total_expected']} bulletins")
        print(f"   📈 Complete:  {progress['percentage']:.1f}%")

        # Progress bar
        bar_length = 50
        filled = int(bar_length * progress['collected'] / progress['total_expected'])
        bar = '█' * filled + '░' * (bar_length - filled)
        print(f"\n   [{bar}] {progress['percentage']:.1f}%")

        # By edition
        print(f"\n📋 By Edition:")
        edition_stats = defaultdict(lambda: {'collected': 0, 'missing': 0})

        for b in progress['collected_bulletins']:
            edition_stats[b['edition']]['collected'] += 1
        for b in progress['missing_bulletins']:
            edition_stats[b['edition']]['missing'] += 1

        for edition in ['morning', 'evening']:
            total = edition_stats[edition]['collected'] + edition_stats[edition]['missing']
            pct = (edition_stats[edition]['collected'] / total * 100) if total > 0 else 0
            print(f"   {edition.capitalize():8} - {edition_stats[edition]['collected']:3}/{total:3} ({pct:5.1f}%)")

        # By year/month
        print(f"\n📅 By Month:")
        month_stats = defaultdict(lambda: {'collected': 0, 'missing': 0})

        for b in progress['collected_bulletins']:
            month = b['date'][:7]  # YYYY-MM
            month_stats[month]['collected'] += 1
        for b in progress['missing_bulletins']:
            month = b['date'][:7]
            month_stats[month]['missing'] += 1

        for month in sorted(month_stats.keys()):
            total = month_stats[month]['collected'] + month_stats[month]['missing']
            pct = (month_stats[month]['collected'] / total * 100) if total > 0 else 0
            bar_len = 20
            filled = int(bar_len * month_stats[month]['collected'] / total)
            mini_bar = '█' * filled + '░' * (bar_len - filled)
            print(f"   {month}: [{mini_bar}] {month_stats[month]['collected']:3}/{total:3} ({pct:5.1f}%)")

        print("\n" + "="*70)

        return progress

    def list_missing(self, output_file=None):
        """List all missing bulletins"""
        progress = self.scan_progress()

        lines = []
        lines.append("\nMissing Bulletins:\n")
        lines.append("="*70 + "\n")

        for bulletin in sorted(progress['missing_bulletins'],
                              key=lambda x: (x['date'], x['edition'])):
            lines.append(f"{bulletin['date']} - {bulletin['edition'].capitalize()}\n")

        output = ''.join(lines)

        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(output)
            print(f"\n✓ Missing bulletins list saved to: {output_file}")
        else:
            print(output)

        return progress['missing_bulletins']

    def export_json(self, output_file):
        """Export progress report as JSON"""
        progress = self.scan_progress()

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(progress, f, ensure_ascii=False, indent=2)

        print(f"\n✓ Progress report exported to: {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description='Track progress of Sanskrit news collection',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('--data-dir', default='raw_data_news',
                       help='Directory containing news bulletins')
    parser.add_argument('--start', help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end', help='End date (YYYY-MM-DD)')
    parser.add_argument('--list-missing', action='store_true',
                       help='List all missing bulletins')
    parser.add_argument('--export-json', metavar='FILE',
                       help='Export progress report as JSON')
    parser.add_argument('--missing-output', metavar='FILE',
                       help='Save missing bulletins list to file')

    args = parser.parse_args()

    # Parse dates
    start_date = datetime.strptime(args.start, '%Y-%m-%d') if args.start else None
    end_date = datetime.strptime(args.end, '%Y-%m-%d') if args.end else None

    # Default to last 365 days
    if not end_date:
        end_date = datetime.now()
    if not start_date:
        start_date = end_date - timedelta(days=365)

    tracker = ProgressTracker(args.data_dir, start_date, end_date)

    if args.export_json:
        tracker.export_json(args.export_json)
    elif args.list_missing:
        tracker.list_missing(args.missing_output)
    else:
        tracker.print_summary()


if __name__ == "__main__":
    main()
