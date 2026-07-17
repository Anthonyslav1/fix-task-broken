There is an `access.log` in the working directory. Analyze the traffic and output a JSON summary to `/app/report.json`.

Success criteria:
1. Write a JSON object to `/app/report.json`.
2. The JSON object must contain exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` must equal the number of log lines in the access log.
4. `unique_ips` must equal the number of distinct client IP addresses in the log.
5. `top_path` must equal the single most frequently requested path.
