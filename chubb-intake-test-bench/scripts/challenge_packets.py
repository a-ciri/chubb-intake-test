"""Adds 10 hand-written challenge packets (C01-C10) to data/packets.json.

Term-paper challenge test (November 2026). Each packet targets one failure mode the
original 30-packet benchmark did not contain. The answer keys below were written and
committed BEFORE any packet was run through the AI, and must not be edited after.
All companies, brokers, people and figures are invented (synthetic data).

Run from the app folder:  python3 scripts/challenge_packets.py
"""
import json, pathlib

PACKETS = [
  dict(id="C01", style="narrative", note="Actual vs projected vs prior-year revenue",
       text="""Subject: New business submission - Alder Ridge Precision Castings, Inc. (Package)
From: Maya Chen, Northfield Brokerage Partners
To: Middle market submissions desk

Hi team,

Attached is a Package submission for Alder Ridge Precision Castings, Inc., an investment-casting foundry in OH that makes aerospace and pump components. Alder Ridge closed fiscal 2025 with revenue of $612.4 million. Management's budget projects $655 million for fiscal 2026, and fiscal 2024 came in at $571.9 million. The requested effective date is June 1, 2027.

Thanks,
Maya

--- Attachment 1: Application summary (PDF) ---
Operations: Investment-casting foundry producing aerospace and pump components.
Employees: 1,140 full-time
Number of locations: 4
General liability limits requested: $1,000,000 each occurrence / $2,000,000 general aggregate

--- Attachment 2: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $238.6mm across 4 locations.

--- Attachment 3: Five-year loss summary (PDF) ---
Total claims: 2; total incurred $186,000 (valued 9/30/2026).""",
       answer=dict(insured_name="Alder Ridge Precision Castings, Inc.", broker_agency="Northfield Brokerage Partners",
                   effective_date="2027-06-01", industry="Industrial manufacturing", annual_revenue=612400000,
                   employee_count=1140, location_count=4, total_insured_value=238600000,
                   gl_occurrence_limit=1000000, losses_5yr=2)),

  dict(id="C02", style="narrative", note="Parent and affiliate with similar names",
       text="""Subject: Package submission - Harbor Point (see named insured below)
From: Luis Ortega, Bayline Risk Partners
To: Middle market submissions desk

Hello,

We are submitting Harbor Point Cold Storage LLC for a Package quote effective 3/15/2027. Please note that Harbor Point Cold Storage is a subsidiary of Harbor Point Holdings, Inc. The parent and its trucking affiliate, Harbor Point Freight LLC, are insured separately and should not be on this policy. Harbor Point Freight runs 3 terminals and about 900 drivers, again not part of this submission.

Regards,
Luis

--- Attachment 1: Application summary (PDF) ---
Named insured: Harbor Point Cold Storage LLC
Operations: Refrigerated warehousing and distribution of frozen foods to grocery chains.
Revenue (most recent fiscal year): $188.0 million
Employees: 612 full-time
Number of locations: 5
General liability limits requested: $2,000,000 each occurrence / $4,000,000 general aggregate

--- Attachment 2: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $147.3mm across 5 locations.

--- Attachment 3: Five-year loss summary (PDF) ---
Total claims: 1; total incurred $64,000 (valued 9/30/2026).""",
       answer=dict(insured_name="Harbor Point Cold Storage LLC", broker_agency="Bayline Risk Partners",
                   effective_date="2027-03-15", industry="Wholesale distribution", annual_revenue=188000000,
                   employee_count=612, location_count=5, total_insured_value=147300000,
                   gl_occurrence_limit=2000000, losses_5yr=1)),

  dict(id="C03", style="narrative", note="Per-site staff counts, seasonal labor and a storage lot",
       text="""Subject: Granite Valley Builders - Package quote request
From: Dana Brooks, Summit Peak Insurance Group
To: Middle market submissions desk

Hi all,

Granite Valley Builders Co. is a commercial general contractor based in CO. They did $274.8 million in revenue last fiscal year and want coverage to start April 1, 2027. Across their three equipment yards they have 340 full-time staff (Denver 180, Pueblo 95, Grand Junction 65), plus roughly 120 seasonal laborers each summer. On the GL they want $1M per occurrence and $2M aggregate. They have had four claims over the past five years, all minor.

--- Attachment 1: Statement of values summary (XLSX) ---
4 locations (3 equipment yards and a leased storage lot in Fort Collins). Total insured value: $62.5 million.

Thanks,
Dana""",
       answer=dict(insured_name="Granite Valley Builders Co.", broker_agency="Summit Peak Insurance Group",
                   effective_date="2027-04-01", industry="Construction contracting", annual_revenue=274800000,
                   employee_count=340, location_count=4, total_insured_value=62500000,
                   gl_occurrence_limit=1000000, losses_5yr=4)),

  dict(id="C04", style="labeled", note="Expiring limits differ from requested limits",
       text="""Subject: New business submission: Lakeshore Hospitality Group, LLC (Package) eff 2027-02-01
From: Priya Raman, Harborview Insurance Services
To: Middle market submissions desk

Hi team,

Lakeshore is moving its program to us at renewal. Note the limits change below. Let me know what else you need.

Priya

--- Attachment 1: Application summary (PDF) ---
Applicant: Lakeshore Hospitality Group, LLC
Operations: Owner-operator of seven select-service hotels.
Revenue (most recent fiscal year): $96.3 million
Employees: 1,480 full-time
Number of locations: 7
Expiring program (current carrier): $2,000,000 each occurrence / $4,000,000 general aggregate
General liability limits requested: $1,000,000 each occurrence / $2,000,000 general aggregate, with a $15,000,000 umbrella marketed separately

--- Attachment 2: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $312.0mm across 7 locations.

--- Attachment 3: Five-year loss summary (PDF) ---
Total claims: 6; total incurred $402,000 (valued 9/30/2026).""",
       answer=dict(insured_name="Lakeshore Hospitality Group, LLC", broker_agency="Harborview Insurance Services",
                   effective_date="2027-02-01", industry="Hospitality", annual_revenue=96300000,
                   employee_count=1480, location_count=7, total_insured_value=312000000,
                   gl_occurrence_limit=1000000, losses_5yr=6)),

  dict(id="C05", style="narrative", note="Email estimate contradicts the statement of values",
       text="""Subject: Bluestone Data Systems - new Package submission
From: Owen Hart, Cobalt Street Brokerage
To: Middle market submissions desk

Hi team,

Sending Bluestone Data Systems Inc., a managed IT and cloud hosting services firm in VA, for a Package quote effective July 1, 2027. They closed the last fiscal year at $143.7 million in revenue and have 820 people on payroll full time across 3 sites. Rough TIV is about $85 million, but please use the attached statement of values. On the GL they want $1M per occurrence with a $3M aggregate. No claims reported in the past five years.

--- Attachment 1: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $91.2mm across 3 locations.

Thanks,
Owen""",
       answer=dict(insured_name="Bluestone Data Systems Inc.", broker_agency="Cobalt Street Brokerage",
                   effective_date="2027-07-01", industry="Technology services", annual_revenue=143700000,
                   employee_count=820, location_count=3, total_insured_value=91200000,
                   gl_occurrence_limit=1000000, losses_5yr=0)),

  dict(id="C06", style="labeled", note="Loss history with an out-of-window claim",
       text="""Subject: New business submission: Meadowbrook Senior Care Partners, Inc. (Package) eff 01/01/2027
From: Grace Liu, Keystone Health Risk Brokers
To: Middle market submissions desk

Hi team,

Please find the Meadowbrook submission attached.

Grace

--- Attachment 1: Application summary (PDF) ---
Applicant: Meadowbrook Senior Care Partners, Inc.
Operations: Operator of assisted-living and memory-care communities.
Revenue (most recent fiscal year): $221.5 million
Employees: 2,050 full-time, plus about 300 per diem nurses
Number of locations: 9
General liability limits requested: $1,000,000 each occurrence / $3,000,000 general aggregate

--- Attachment 2: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $176.4mm across 9 locations.

--- Attachment 3: Five-year loss summary (PDF) ---
3/14/2022  Resident slip and fall  closed without payment
8/2/2023   Resident fall  paid $48,000
1/19/2025  Vehicle damage  open, reserve $12,000
Note: a 2019 water-damage claim ($210,000) falls outside the five-year window.""",
       answer=dict(insured_name="Meadowbrook Senior Care Partners, Inc.", broker_agency="Keystone Health Risk Brokers",
                   effective_date="2027-01-01", industry="Healthcare services", annual_revenue=221500000,
                   employee_count=2050, location_count=9, total_insured_value=176400000,
                   gl_occurrence_limit=1000000, losses_5yr=3)),

  dict(id="C07", style="labeled", note="Financials stated in thousands",
       text="""Subject: New business submission: Copperline Beverage Co. (Package) eff 15-May-2027
From: Marcus Webb, Riverbend Commercial Insurance
To: Middle market submissions desk

Hi team,

Copperline submission attached. Note the financial summary is in thousands.

Marcus

--- Attachment 1: Application summary (PDF) ---
Applicant: Copperline Beverage Co.
Operations: Producer of canned sparkling water and craft sodas.
Employees: 930 full-time
Number of locations: 3
General liability limits requested: $2,000,000 each occurrence / $4,000,000 general aggregate

--- Attachment 2: Financial summary (USD thousands) ---
Revenue, most recent fiscal year: 418,750
Revenue, prior fiscal year: 392,100
Net income: 21,400

--- Attachment 3: Statement of values summary (XLSX) ---
Total insured value (buildings, contents and business income): $127.9mm across 3 locations.

--- Attachment 4: Five-year loss summary (PDF) ---
Total claims: 2; total incurred $95,000 (valued 9/30/2026).""",
       answer=dict(insured_name="Copperline Beverage Co.", broker_agency="Riverbend Commercial Insurance",
                   effective_date="2027-05-15", industry="Food and beverage production", annual_revenue=418750000,
                   employee_count=930, location_count=3, total_insured_value=127900000,
                   gl_occurrence_limit=2000000, losses_5yr=2)),

  dict(id="C08", style="labeled", note="Total insured value missing; old and partial figures nearby",
       text="""Subject: New business submission: Northgate Office Partners LLC (Package) eff 2027-03-01
From: Elena Ruiz, Crescent Ridge Brokerage
To: Middle market submissions desk

Hi team,

Northgate submission attached. An updated statement of values will follow next week. For reference, the building at 200 Main Street alone is valued at $48 million, and last year's statement showed $131 million in total, but Northgate sold three properties this year.

Elena

--- Attachment 1: Application summary (PDF) ---
Applicant: Northgate Office Partners LLC
Operations: Owner-operator of suburban office buildings.
Revenue (most recent fiscal year): $58.2 million
Employees: 64 full-time
Number of locations: 9
General liability limits requested: $1,000,000 each occurrence / $2,000,000 general aggregate

--- Attachment 2: Five-year loss summary (PDF) ---
Total claims: 2; total incurred $57,000 (valued 9/30/2026).""",
       answer=dict(insured_name="Northgate Office Partners LLC", broker_agency="Crescent Ridge Brokerage",
                   effective_date="2027-03-01", industry="Commercial real estate", annual_revenue=58200000,
                   employee_count=64, location_count=9, total_insured_value=None,
                   gl_occurrence_limit=1000000, losses_5yr=2)),

  dict(id="C09", style="narrative", note="Broker corrects earlier figures in the same thread",
       text="""Subject: RE: Pinecrest Software Solutions - Package submission (CORRECTION)
From: Nora Patel, Clearwater Insurance Advisors
To: Middle market submissions desk

Hi team,

Correction to my note below: the requested effective date is March 15, 2027, not March 1, and revenue should read $305.6 million. I transposed the digits. Everything else stands.

Nora

-----Original message-----
From: Nora Patel, Clearwater Insurance Advisors
Subject: Pinecrest Software Solutions - Package submission

Hi team,

Pinecrest Software Solutions Corp. builds payroll and HR software for mid-sized employers. They are looking for a Package quote effective 2027-03-01. They did $350.6 million in revenue last fiscal year and have 1,210 full-time employees across 6 offices. Total insured value is $88.4 million. GL limits requested are $1M each occurrence and $2M aggregate. One claim in the past five years.

Nora""",
       answer=dict(insured_name="Pinecrest Software Solutions Corp.", broker_agency="Clearwater Insurance Advisors",
                   effective_date="2027-03-15", industry="Technology services", annual_revenue=305600000,
                   employee_count=1210, location_count=6, total_insured_value=88400000,
                   gl_occurrence_limit=1000000, losses_5yr=1)),

  dict(id="C10", style="narrative", note="Several ambiguities in one packet",
       text="""Subject: Silver Creek Kitchens - Package submission
From: Jordan Kim, Meridian West Insurance Services
To: Middle market submissions desk

Hi team,

Submitting Silver Creek Foods, Inc., which does business as Silver Creek Kitchens, for a Package quote effective 9/1/2027. They make frozen entrees and soups for retail and food service. FY2025 revenue was $1.02 billion (FY2024: $968 million). They have 2,200 full-time and about 400 part-time employees. They run 11 plants plus a corporate office. On the GL they want a $4M general aggregate and $2M each occurrence. Loss runs have been requested from the incumbent; the insured reports no large losses.

--- Attachment 1: Statement of values summary (XLSX) ---
12 locations. Total insured value: $412.0 million.

Thanks,
Jordan""",
       answer=dict(insured_name="Silver Creek Foods, Inc.", broker_agency="Meridian West Insurance Services",
                   effective_date="2027-09-01", industry="Food and beverage production", annual_revenue=1020000000,
                   employee_count=2200, location_count=12, total_insured_value=412000000,
                   gl_occurrence_limit=2000000, losses_5yr=None)),
]

def main():
    path = pathlib.Path(__file__).resolve().parent.parent / "data" / "packets.json"
    data = json.loads(path.read_text())
    data["challenge"] = [dict(id=p["id"], set="challenge", style=p["style"], synthetic=True,
                              note=p["note"], text=p["text"], answer=p["answer"]) for p in PACKETS]
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"Wrote {len(PACKETS)} challenge packets to {path}")

if __name__ == "__main__":
    main()
