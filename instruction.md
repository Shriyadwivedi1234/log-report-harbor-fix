Read the Apache-style access log located at `/app/access.log`.

Generate a JSON report at `/app/report.json`.

Your report must satisfy all of the following:

1. Include `total_requests`, equal to the total number of log entries.
2. Include `unique_ips`, equal to the number of distinct client IP addresses.
3. Include `top_path`, equal to the most frequently requested request path.

Output must be valid JSON.