# Log Report Task

## Objective
Generate a JSON report from system logs.

## Output file
/app/report.json

## Required JSON format

{
  "total_requests": integer,
  "unique_ips": integer,
  "top_endpoint": string
}

## Rules
- Must be valid JSON
- Must include all required fields
- Must write output to /app/report.json