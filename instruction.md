An Apache-style access log is at /app/access.log. Analyze it and write a summary
report to /app/report.json as a single JSON object.

Success criteria:

1. /app/report.json exists, is valid JSON, and contains exactly the keys
   total_requests, unique_ips, and top_path.
2. total_requests is an integer equal to the number of non-empty lines in
   /app/access.log.
3. unique_ips is an integer equal to the number of distinct client IP addresses
   in the log (the first field of each line).
4. top_path is the request path that appears most frequently in the log's
   request lines.