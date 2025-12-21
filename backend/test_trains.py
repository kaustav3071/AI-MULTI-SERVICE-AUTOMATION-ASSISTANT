import sys
sys.path.insert(0, r'k:\AI MULTI-SERVICE AUTOMATION ASSISTANT\backend')
from tools.train_data import TRAIN_DATABASE
from tools.train_search import train_search

# Test Vadodara to Surat
print("=== Testing Vadodara to Surat ===")
vad_surat = [t for t in TRAIN_DATABASE if t['source']=='Vadodara' and t['destination']=='Surat']
print(f"Found {len(vad_surat)} trains")
for t in vad_surat:
    print(f"  {t['name']} (#{t['train_no']}) - Rs.{t['price']}")

print("\n=== Testing Howrah to Mumbai ===")
how_mum = [t for t in TRAIN_DATABASE if t['source']=='Howrah' and t['destination']=='Mumbai']
print(f"Found {len(how_mum)} trains")
for t in how_mum:
    print(f"  {t['name']} (#{t['train_no']}) - Rs.{t['price']}")

print("\n=== Using train_search function ===")
print(train_search('Vadodara', 'Surat'))
