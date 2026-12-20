# Custom domain: nabeeghkhan.com

GitHub Pages docs checked December 20, 2026: "Managing a custom domain for your GitHub Pages site" and
"Securing your GitHub Pages site with HTTPS" (docs.github.com).

## State on December 20, 2026
- Pages custom domain set to `nabeeghkhan.com` (18:13). GitHub committed `CNAME` (one line: `nabeeghkhan.com`) to
  main as 0692a54. Keep that file: the site is built locally and pushed, so every push must include it
  (`git pull --rebase` before pushing). Never delete it.
- DNS added at the registrar by Nabeegh (18:15). Until `https://nabeeghkhan.com` answers 200, the site and resume
  keep the `nabeegh-khan.github.io` links.

## DNS records (apex plus www)
| Type | Host | Value |
| --- | --- | --- |
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | nabeegh-khan.github.io |

Remove any default records the registrar created at @ or www (parking pages): extra records stop the HTTPS
certificate from being issued. No wildcard records (`*.nabeeghkhan.com`).

## Steps
1. Verify the domain for the account first (GitHub recommends it against takeover): GitHub, Settings, Pages,
   "Add a domain", add the TXT record it shows.
2. Repository nabeegh-khan.github.io, Settings, Pages, Custom domain: `nabeeghkhan.com`, Save (done; this creates the
   `CNAME` commit).
3. Add the DNS records above. Propagation can take up to 24 hours.
4. Check from PowerShell:
   `Resolve-DnsName nabeeghkhan.com -Type A`
   `Resolve-DnsName www.nabeeghkhan.com -Type CNAME`
5. When the DNS check passes, tick "Enforce HTTPS" in Settings, Pages (GitHub says it can take up to 24 hours to
   become available). If the certificate has not appeared several minutes after saving, Remove the domain and save
   it again.
6. Then switch every link to `https://nabeeghkhan.com`: site footer and README, LinkedIn website field, the master
   resume header and the public PDF (rebuild with the pipeline; both test builds must pass).
