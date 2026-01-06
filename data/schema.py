# data/schema.py

SCHEMA = """
CREATE TABLE linkedin_filtered_data (
  id TEXT, source_id TEXT, company_name TEXT, company_name_alias TEXT,
  company_legal_name TEXT, company_logo TEXT, company_updates_collection TEXT,
  website TEXT, twitter_url TEXT, facebook_url TEXT, instagram_url TEXT,
  youtube_url TEXT, github_url TEXT, financial_website_url TEXT,
  stock_ticker TEXT, top_previous_companies TEXT, top_next_companies TEXT,
  is_b2b TEXT, industry TEXT, categories_and_keywords TEXT, description TEXT,
  type TEXT, status TEXT, founded_year TEXT, size_range TEXT, employees_count TEXT,
  followers_count_professional_network TEXT, hq_region TEXT, hq_country TEXT,
  hq_city TEXT, hq_state TEXT, hq_full_address TEXT, is_public TEXT,
  ipo_date TEXT, ipo_share_price TEXT, ipo_share_price_currency TEXT,
  revenue_annual TEXT, income_statements TEXT, stock_information TEXT,
  competitors TEXT, company_phone_numbers TEXT, company_emails TEXT,
  active_job_postings_count TEXT, active_job_postings_titles TEXT,
  base_salary TEXT, key_executives TEXT, num_technologies_used TEXT,
  technologies_used TEXT, total_website_visits_monthly TEXT, bounce_rate TEXT,
  pages_per_visit TEXT, average_visit_duration_seconds TEXT
);
""".strip()