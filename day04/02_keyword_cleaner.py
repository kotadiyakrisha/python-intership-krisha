raw_keywords = [
    "  Python Course ", "SEO tips", "python course", "  digital marketing",
    "Best SEO tools  ", "DIGITAL MARKETING", "learn python online", "seo tips",
    "web design", "  Web Design ", "python for beginners", "free seo audit",
    "  How to learn python fast  ", "best digital marketing agency in india",
    "  Content Writing ", "content writing", "email marketing", "  EMAIL MARKETING",
    "social media", "Social Media", "google ads", "  Google Ads  ",
    "facebook ads", "instagram growth tips", "  Instagram Growth Tips",
    "youtube seo", "YOUTUBE SEO", "keyword research", "  Keyword Research ",
    "backlink building", "on page seo", "off page seo", "technical seo",
    "  Technical SEO  ", "local seo services", "ecommerce website development",
    "wordpress theme", "  WordPress Theme ", "shopify store setup",
    "affiliate marketing", "AFFILIATE MARKETING", "blogging tips",
    "  Blogging Tips  ", "freelance web developer", "ui ux design",
    "UI UX DESIGN", "data analytics", "  Data Analytics ", "ai tools", "AI TOOLS"
]

# Task 2: Clean, lowercase, unique, and sort
cleaned = sorted(list(set(k.strip().lower() for k in raw_keywords if k.strip())))
removed_count = len(raw_keywords) - len(cleaned)

print("Cleaned Keywords:", cleaned)
print("Total removed:", removed_count)

# Task 3: Longest, shortest, and long-tail (> 3 words)
longest = max(cleaned, key=len)
shortest = min(cleaned, key=len)
long_tail = [k for k in cleaned if len(k.split()) > 3]

print("\nLongest keyword:", longest)
print("Shortest keyword:", shortest)
print("Long-tail keywords (>3 words):", long_tail)