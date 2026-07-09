An Apache-style access log is at /app/access.log. Read it and write a JSON summary to /app/report.json.

Every non-empty line of the log is one request. A line starts with the client IP address, and the requested path is the token after the HTTP method inside the quoted request. For example, the path in "GET /index.html HTTP/1.1" is /index.html.

Write /app/report.json as a single JSON object with exactly these three keys:

  total_requests  integer  the number of request lines in the log
  unique_ips      integer  the number of distinct client IP addresses
  top_path        string   the path requested most often; if two or more paths are tied for the most, use the one that sorts first lexicographically

Success criteria:
1. /app/report.json exists and is a JSON object whose keys are exactly total_requests, unique_ips, and top_path, with types integer, integer, and string.
2. total_requests equals the number of request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path is the most-requested path, ties broken by lexicographic order.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
