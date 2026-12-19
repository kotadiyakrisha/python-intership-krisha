imp = int(input("Impressions: "))
clicks = int(input("Clicks: "))
spend = float(input("Spend: "))
leads = int(input("Leads: "))

ctr = (clicks / imp) * 100
cpc = spend / clicks
cpl = spend /leads
 
print(f"CTR: {ctr:.2f}% CPC: {cpc:.2f}, CPL:{cpl:>2f}")