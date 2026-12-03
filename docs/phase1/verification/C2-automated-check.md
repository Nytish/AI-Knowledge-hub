# C2 automated check (independent) - 2026-11-20

Method: (a) `curl -sS -L -m 20 -o /dev/null -w "%{http_code} %{url_effective}\n" <url>` via Bash; (b) WebFetch tool. Not browser-verified. NO page content was received for any URL, so title, heading, expected-chapter, paywall, licence and suitability fields below are all "not determined".

## Raw results

curl (UTC timestamps 2026-11-20T12:19:53Z to 12:19:56Z). Every URL returned: `curl: (56) CONNECT tunnel failed, response 403` and `000 <requested URL>` (no redirect followed; final URL = requested URL). Proxy log: "connect_rejected, HTTP 403 (the egress proxy refused the connection...)" for docs.python.org, www.py4e.com (1 more), books.trinket.io, allendowney.github.io, www.w3schools.com, realpython.com.

URLs curl-tested (all failed identically):
- https://docs.python.org/3/tutorial/introduction.html
- https://docs.python.org/3/license.html
- https://www.py4e.com/
- https://www.py4e.com/book
- https://www.py4e.com/html3/02-variables
- https://www.py4e.com/lessons/memory
- https://books.trinket.io/pfe/02-variables.html
- https://docs.python.org/3/library/stdtypes.html
- https://docs.python.org/3/tutorial/index.html
- https://allendowney.github.io/ThinkPython/chap02.html
- https://www.w3schools.com/python/python_variables.asp
- https://realpython.com/python-variables/

WebFetch (run after curl, same day), verbatim error, same pattern for each:
- https://docs.python.org/3/tutorial/introduction.html, https://docs.python.org/3/license.html: `getaddrinfo ENOTFOUND docs.python.org. In this cloud session a host fails to resolve like this when it is outside the session's allowed network domains, or does not exist.`
- https://www.py4e.com/: `getaddrinfo ENOTFOUND www.py4e.com.` (same explanation)
- https://books.trinket.io/pfe/02-variables.html: `getaddrinfo ENOTFOUND books.trinket.io.` (same explanation)
- Remaining fallback hosts were not tried via WebFetch because the tool's error said to stop trying more sites once another host failed the same way; they did fail via curl (403 above).

## Per-URL table (all identical outcome)

| Field | URL 1 docs.python.org/3/tutorial/introduction.html | URL 2 py4e.com (/, /book, /html3/02-variables, /lessons/memory) and books.trinket.io/pfe/02-variables.html |
|---|---|---|
| URL requested | as listed | as listed |
| Final URL | same as requested (no redirect; connection refused) | same as requested |
| Content received | NO | NO |
| Title / heading | not determined (expected "An Informal Introduction to Python" is UNCONFIRMED) | not determined |
| Expected chapter | not determined | not determined; real chapter-2 URL NOT discovered |
| Paywall / sign-in / cookie wall | not determined | not determined |
| Licence / copyright statement | none observed (no page received); /3/license.html also unfetched | none observed; trinket host licence also unknown |
| Suitability for absolute beginners | cannot be judged from received content (none received) | cannot be judged |
| Method / timestamp | curl + WebFetch, 2026-11-20 ~12:19-12:20Z | same |

Fallbacks (stdtypes.html, tutorial/index.html, ThinkPython chap02, w3schools python_variables.asp, realpython python-variables): same table, all "NO content", curl 403 CONNECT tunnel failure; w3schools proprietary/link-only status not verified by fetch.

## Summary

- Genuinely fetched with content: NONE.
- Failed: all 12 URLs. curl: proxy CONNECT 403 (host not allowed). WebFetch: ENOTFOUND (host outside session's allowed network domains).
- To retry, docs.python.org, www.py4e.com, books.trinket.io (and fallback hosts) must be allowed in the session's network settings.
- Catalogue claims for these pages remain unverified by this check; no evidence for or against them.
