"""
RoyalWheels DevOps Project Report Generator.
Redirects to the complete 20-page report generator in build_full_report.py.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))
import build_full_report

if __name__ == "__main__":
    build_full_report.main()
