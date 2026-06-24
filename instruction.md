Parse /app/access.log and write a JSON report to /app/report.json.

Success criteria:

1. The output file exists at exactly /app/report.json.
2. The file contains valid JSON with exactly these keys:
	- total_requests (integer)
	- unique_ips (integer)
	- top_path (string)
3. For the provided input log, the JSON must be exactly:
	- total_requests: 6
	- unique_ips: 3
	- top_path: /index.html
