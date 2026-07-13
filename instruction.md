There is an Apache-style access log at /app/access.log. Parse it and write a JSON summary report to /app/report.json.

The report must be a JSON object with these keys:

{
  "total_requests": int,
  "unique_ips": int,
  "top_path": "string"
}

top_path is the request path (e.g. "/index.html") that appears most often.

The file should not be empty, and produce accurate data.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.

