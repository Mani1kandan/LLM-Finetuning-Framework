# data/fewshot_examples.py
from data.schema import SCHEMA

FEWSHOT_EXAMPLES = [
     {
        "question": "List all companies founded before the year 2000.",
        "sql": "SELECT company_name, founded_year FROM linkedin_filtered_data WHERE CAST(founded_year AS INT) < 2000;",
        "explanation": "We filter the companies where `founded_year` is less than 2000.",
        "schema": SCHEMA
    },
    {
        "question": "What is the total number of employees for companies in the Semiconductors industry?",
        "sql": "SELECT SUM(CAST(employees_count AS INT)) FROM linkedin_filtered_data WHERE industry = 'Semiconductors';",
        "explanation": "This sums up the employee count for all companies in the 'Semiconductors' industry.",
        "schema": SCHEMA
    },
    {
        "question": "List the company names and stock tickers of all public companies.",
        "sql": "SELECT company_name, stock_ticker FROM linkedin_filtered_data WHERE is_public = '1';",
        "explanation": "The filter is applied on `is_public = 1`, which indicates the company is publicly listed.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies have more than 1 billion monthly website visits?",
        "sql": "SELECT company_name, total_website_visits_monthly FROM linkedin_filtered_data WHERE CAST(total_website_visits_monthly AS INT) > 1000000000;",
        "explanation": "We filter rows where total monthly visits exceed 1 billion.",
        "schema": SCHEMA
    },
    {
        "question": "Show the top 5 companies with the highest employee count.",
        "sql": "SELECT company_name, employees_count FROM linkedin_filtered_data ORDER BY CAST(employees_count AS INT) DESC LIMIT 5;",
        "explanation": "This sorts companies by employee count and selects the top 5.",
        "schema": SCHEMA
    },
    {
        "question": "Get all public companies founded after 2010.",
        "sql": "SELECT company_name, founded_year FROM linkedin_filtered_data WHERE is_public = '1' AND CAST(founded_year AS INT) > 2010;",
        "explanation": "Filters companies by public status and founded year.",
        "schema": SCHEMA
    },
    {
        "question": "What companies are located in California?",
        "sql": "SELECT company_name, hq_state FROM linkedin_filtered_data WHERE hq_state = 'California';",
        "explanation": "Filters companies based on headquarter state.",
        "schema": SCHEMA
    },
    {
        "question": "List the names and URLs of companies with YouTube channels.",
        "sql": "SELECT company_name, youtube_url FROM linkedin_filtered_data WHERE youtube_url IS NOT NULL;",
        "explanation": "Selects companies that have non-null YouTube URLs.",
        "schema": SCHEMA
    },
    {
        "question": "Find companies in the Banking & Financial Services industry.",
        "sql": "SELECT company_name FROM linkedin_filtered_data WHERE industry = 'Banking & Financial Services';",
        "explanation": "Filters for rows with industry set to 'Banking & Financial Services'.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies have more than 1000 job postings?",
        "sql": "SELECT company_name, active_job_postings_count FROM linkedin_filtered_data WHERE CAST(active_job_postings_count AS INT) > 1000;",
        "explanation": "Filters based on job postings count > 1000.",
        "schema": SCHEMA
    },
    {
        "question": "Get names and HQ cities of all companies in India.",
        "sql": "SELECT company_name, hq_city FROM linkedin_filtered_data WHERE hq_country = 'India';",
        "explanation": "Filters for companies headquartered in India.",
        "schema": SCHEMA
    },
    {
        "question": "List companies with a bounce rate lower than 30%.",
        "sql": "SELECT company_name, bounce_rate FROM linkedin_filtered_data WHERE CAST(bounce_rate AS FLOAT) < 30;",
        "explanation": "Filters for bounce rate < 30.",
        "schema": SCHEMA
    },
    {
        "question": "Find companies where the average visit duration is over 5 minutes.",
        "sql": "SELECT company_name, average_visit_duration_seconds FROM linkedin_filtered_data WHERE CAST(average_visit_duration_seconds AS FLOAT) > 300;",
        "explanation": "5 minutes = 300 seconds. Filters accordingly.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies are in the Food & Beverage industry?",
        "sql": "SELECT company_name FROM linkedin_filtered_data WHERE industry = 'Food & Beverage';",
        "explanation": "Simple filter on the `industry` column.",
        "schema": SCHEMA
    },
    {
        "question": "Get company names and emails for public companies.",
        "sql": "SELECT company_name, company_emails FROM linkedin_filtered_data WHERE is_public = '1';",
        "explanation": "Only selects public companies with email info.",
        "schema": SCHEMA
    },
    {
        "question": "List companies with a stock ticker on NASDAQ.",
        "sql": "SELECT company_name, stock_ticker FROM linkedin_filtered_data WHERE stock_ticker LIKE '%NASDAQ%';",
        "explanation": "Filters `stock_ticker` for NASDAQ entries using LIKE.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies have more than 10 million followers on LinkedIn?",
        "sql": "SELECT company_name, followers_count_professional_network FROM linkedin_filtered_data WHERE CAST(followers_count_professional_network AS INT) > 10000000;",
        "explanation": "Uses CAST to filter follower count.",
        "schema": SCHEMA
    },
    {
        "question": "Show the company names and phone numbers of companies in the United States.",
        "sql": "SELECT company_name, company_phone_numbers FROM linkedin_filtered_data WHERE hq_country = 'United States';",
        "explanation": "Filters by `hq_country` for 'United States'.",
        "schema": SCHEMA
    },
    {
        "question": "List companies with IPOs before the year 2000.",
        "sql": "SELECT company_name, ipo_date FROM linkedin_filtered_data WHERE CAST(SUBSTRING(ipo_date, 1, 4) AS INT) < 2000;",
        "explanation": "Extracts year from `ipo_date` and filters.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies are classified as 'Public Company' type?",
        "sql": "SELECT company_name FROM linkedin_filtered_data WHERE type = 'Public Company';",
        "explanation": "Checks `type` field for matching value.",
        "schema": SCHEMA
    },
    {
        "question": "Get names and Twitter URLs of all companies with Twitter presence.",
        "sql": "SELECT company_name, twitter_url FROM linkedin_filtered_data WHERE twitter_url IS NOT NULL;",
        "explanation": "Simple presence check for Twitter URLs.",
        "schema": SCHEMA
    },
    {
        "question": "Which companies were founded between 1990 and 2010?",
        "sql": "SELECT company_name, founded_year FROM linkedin_filtered_data WHERE CAST(founded_year AS INT) BETWEEN 1990 AND 2010;",
        "explanation": "Uses BETWEEN on casted `founded_year`.",
        "schema": SCHEMA
    },
    {
        "question": "List companies using more than 40 technologies.",
        "sql": "SELECT company_name, num_technologies_used FROM linkedin_filtered_data WHERE CAST(num_technologies_used AS INT) > 40;",
        "explanation": "Casts and compares number of technologies.",
        "schema": SCHEMA
    },
    {
        "question": "Show company names and descriptions for companies in California.",
        "sql": "SELECT company_name, description FROM linkedin_filtered_data WHERE hq_state = 'California';",
        "explanation": "Gets company description for California HQs.",
        "schema": SCHEMA
    },
]
