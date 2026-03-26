import csv
import random
from datetime import datetime, timedelta

# --- Configuration ---
NUM_PROVIDERS = 5000
NUM_PATIENTS = 50000
NUM_CLAIMS = 100000

# Lookups to make the data realistic
SPECIALTIES = ['Diagnostics', 'General Surgery', 'Neurology', 'Internal Medicine', 'Endocrinology', 'Cardiology', 'Pediatrics', 'Orthopedics']
PROCEDURES = ['99213', '99214', '99215', '00100', '10021', '10060', 'J3490', 'J1020', 'J2000']
DIAGNOSES = ['D64.9', 'J01.90', 'R51', 'S82.8', 'E11.9', 'G43.909', 'K35.80', 'M54.5', 'G47.33']
STATUSES = ['paid', 'paid', 'paid', 'denied', 'pending', 'appealed']
STATES = ['NY', 'CA', 'TX', 'FL', 'IL', 'PA', 'OH', 'MI']

print("Generating massive healthcare dataset... This will take a few seconds.")

# --- 1. Generate Providers ---
providers = []
with open('seeds/providers.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['provider_id', 'provider_name', 'provider_specialty', 'npi'])
    for i in range(1, NUM_PROVIDERS + 1):
        pid = f"PRV-{i:05d}"
        providers.append(pid)
        writer.writerow([pid, f"Doctor_{i}", random.choice(SPECIALTIES), random.randint(1000000000, 9999999999)])
print("✅ Created 5,000 Providers")

# --- 2. Generate Patients ---
patients = []
with open('seeds/patients.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['patient_id', 'patient_name', 'dob', 'city', 'state', 'zip_code'])
    for i in range(1, NUM_PATIENTS + 1):
        pat_id = f"PAT-{i:06d}"
        patients.append(pat_id)
        dob = datetime(1940, 1, 1) + timedelta(days=random.randint(0, 25000))
        writer.writerow([pat_id, f"Patient_{i}", dob.strftime('%Y-%m-%d'), "Cityville", random.choice(STATES), random.randint(10000, 99999)])
print("✅ Created 50,000 Patients")

# --- 3. Generate Claims (WITH ~10% ERROR RATE) ---
error_count = 0

with open('seeds/claims.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['claim_id', 'patient_id', 'provider_id', 'diagnosis_code', 'procedure_code', 'billed_amount', 'allowed_amount', 'claim_date', 'status'])
    
    for i in range(1, NUM_CLAIMS + 1):
        cid = f"CLM-{i:07d}"
        billed = round(random.uniform(100.0, 5000.0), 2)
        
        # 10% chance to generate an ERROR row
        if random.random() < 0.10:
            # Bad Data: Allowed is 110% to 200% of Billed
            allowed = round(billed * random.uniform(1.1, 2.0), 2)
            error_count += 1
        else:
            # Good Data: Allowed is 40% to 90% of Billed
            allowed = round(billed * random.uniform(0.4, 0.9), 2) 
            
        c_date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 450))
        
        writer.writerow([
            cid, 
            random.choice(patients), 
            random.choice(providers), 
            random.choice(DIAGNOSES), 
            random.choice(PROCEDURES), 
            billed, 
            allowed, 
            c_date.strftime('%Y-%m-%d'), 
            random.choice(STATUSES)
        ])
    
print(f"✅ Created {NUM_CLAIMS} Claims")
print(f"🚨 Injected exactly {error_count} error rows (allowed > billed) into the dataset.")
print("\nDone! You can now run 'dbt seed' to load the data into DuckDB.")