# SEO & Link Audit

Lightweight Apify Actor that audits public webpages and returns structured SEO metadata and links.

## Features
- HTTP status code
- Page title and meta description
- All H1 headings
- Deduplicated internal and external links

## Input
Pass a JSON object with a urls list, for example https://example.com.

## Output
Each processed URL pushes one JSON item containing url, status, title, description, h1, internal_links, and external_links.
