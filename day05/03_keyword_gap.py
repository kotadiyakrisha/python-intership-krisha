our_keywords = {
    "seo", "blog", "content", "marketing", "traffic", "backlinks", "audit",
    "ranking", "google", "search", "analytics", "leads", "conversion",
    "website", "speed", "mobile", "ux", "branding", "social", "email"
}

competitor_keywords = {
    "seo", "marketing", "traffic", "backlinks", "google", "search",
    "analytics", "website", "social", "email", "ppc", "ads", "video",
    "youtube", "influencer", "ecommerce", "shopify", "local", "maps", "reviews"
}

common = our_keywords & competitor_keywords
our_gap = competitor_keywords - our_keywords
only_ours = our_keywords - competitor_keywords

print("Common Keywords:", common)
print("\nOur Gap (Only Competitor Ranks):", our_gap)
print("\nOnly We Have:", only_ours)