# Orion's Arm: the worked-out parts (hunt of 2026-11-27)

## Tool status (read first)

**Embedding search did not work.** The Scry MCP server is connected and `sql`, `rerank`, `fetch` and the hosted
judge `jev()` all run, but:

- `mcp__scry__embed` refuses: "Embedding creation requires Scry embed scope" (the key has scopes `scry`, `read` only),
  and the account holds no stored vector handles to reuse.
- `embeddings.crawl_pages` has **zero** chunks for host `www.orionsarm.com` (counted from the metadata columns), and
  `forums.posts` has no Orion's Arm rows, so there would be nothing to search even with a handle.

Fallback used: lexical SQL over `crawl.pages` (host `www.orionsarm.com`: 71,878 text versions, 53,420 distinct URLs;
2,531 distinct Encyclopaedia Galactica article URLs, 329 topic pages, 33,820 forum `showthread` URLs), with the
hosted judge `jev()` as the semantic layer over lexical candidate sets. Method notes are at the end.

(finds follow; file is saved as the hunt proceeds)
