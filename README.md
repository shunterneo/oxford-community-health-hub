# Oxford Community Hub

Local knowledge. Connected care.

Independent, unofficial public-information resource for Oxford County and Tillsonburg healthcare professionals. No patient information, accounts or analytics. Candidate resources are not verified for current availability. Do not use as a substitute for provider confirmation.

## Deploy
In repository Settings → Pages, select Deploy from a branch, main, / (root), Save. The anticipated site URL is https://shunterneo.github.io/oxford-community-health-hub/ . Check deployment before sharing.

## Editorial workflow
Edit resources.json through a reviewed pull request. Confirm each original provider page, eligibility, cost, geography, application deadline and current intake before adding a verification date. Set verifiedAt to YYYY-MM-DD only after review. Keep candidate records explicitly unverified. Remove expired time-sensitive offers from active listings. Never publish client details, private practice referral incentives or unapproved OCCHC branding.

## Development
Serve the directory with any static HTTP server (e.g. python -m http.server). No build step needed. Search, filters and local bookmarks run in the browser. Automated source discovery, priority alerts, expiry and editorial review workflow are future work.
