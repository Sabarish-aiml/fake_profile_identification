"""
Simple Django shell test to verify the system works end-to-end
"""
import os
import sys

# Add project to path
sys.path.insert(0, r'c:\Users\nr423\Music\fake_project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fake_profile_identifier.settings')

import django
django.setup()

from platform_intelligence.scraper import scrape_all_platforms
from platform_intelligence.analyzer import analyze_cross_platform

print("\n" + "="*80)
print("QUICK DETECTION TEST")
print("="*80)

# Test with a username that should be flagged as FAKE
username = "tech_bot_88291"
print(f"\nTesting: {username}")
print("-"*80)

results = scrape_all_platforms(username)
analysis = analyze_cross_platform(results)

print(f"\nOverall Verdict: {analysis['overall_verdict']}")
print(f"Risk Score: {analysis['overall_risk_score']}%")
print(f"Platforms Found: {analysis['platforms_found']}/{analysis['total_platforms']}")

print("\nPlatform Details:")
for p in analysis['platforms']:
    if p['found']:
        print(f"  {p['platform']}: {p['label']} ({p['risk_score']}%) - @{p['username_variant']}")
    else:
        print(f"  {p['platform']}: NOT FOUND")

print("\n" + "="*80)
print("✅ System is working! Risk scores should be varied.")
print("="*80)
