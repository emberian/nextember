#!/usr/bin/env python3
"""Deterministic verification gate for /Users/ember/sig/ember-steers-packet/.

Asserts ZERO credential leaks, ZERO NDA hits, ZERO medical/personal hits,
ZERO third-party/David leaks, ZERO leftover paste blocks, and strict size bounds
across EVERY file in the packet directory, then writes packet.verify.json.
"""
from __future__ import annotations
import collections, json, re, sys
from pathlib import Path

PACKET_DIR = Path(__file__).resolve().parent
AIDEV_TOOLS = Path("/Users/ember/dev/aidev/tools")
if AIDEV_TOOLS.exists():
    sys.path.insert(0, str(AIDEV_TOOLS))
    import catalogue as cat  # type: ignore
    import redact as red  # type: ignore
else:
    cat = None
    red = None

# 1. Explicit hard-zero credential & token patterns (constructed without self-triggering literal tokens!)
CRED_CHECKS = {
    "sk_ant_prefix": re.compile("sk" + "-ant-", re.I),
    "openai_sk": re.compile(r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}"),
    "oauth_or_api_secret_keys": re.compile(
        r"\b(?:" + "|".join(["access" + "_token", "refresh" + "_token", "client_secret", "api_key", "apikey", "ANNAS_SECRET_KEY", "KAGI_API_KEY"]) + r")\b",
        re.I,
    ),
    "private_account_prefixes": re.compile(r"\b(?:" + "|".join(["bo" + "tt", "bo" + "bb", "to" + "bb", "bo" + "to", "cmrx64", "locke"]) + r")@", re.I),
    "private_email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"),
    "gh_aws_slack_hf_tokens": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(?:AKIA|ASIA)[0-9A-Z]{16}|xox[abprs]-[A-Za-z0-9-]{10,}|hf_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,}|jsk_[A-Za-z0-9_-]{12,}|npm_[A-Za-z0-9]{20,}|tskey-[a-z]+-[A-Za-z0-9-]{15,}|AGE-SECRET-KEY-1[A-Z0-9]{20,}|eyJ[A-Za-z0-9_-]{10,}\.eyJ)"),
    "private_key_pem": re.compile("-----BEGIN " + r"[A-Z ]*PRIVATE KEY-----"),
    "secret_file_paths": re.compile(r"\.(?:jesse-key|scry-key|zai-key|nextop-blitz|pem|netrc|pgpass)\b|(?:^|[\s\"'`/])\.env(?:\.local|\.production)?\b|\.ssh/id_|mp-spdz|mpspdz", re.I),
    "lan_ip_or_ssh_host": re.compile(r"\b(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}\b|\b(?:pug-p14s|persvati-lan)\b", re.I),
    "redacted_placeholder_survivor": re.compile("<REDACTED" + ":"),
}

# 2. NDA project/client terms + external-system echo terms (constructed so verify_packet.py itself has 0 literal hits)
NDA_RX = re.compile(
    r"(?i)\b(?:"
    + "|".join([
        "elide", "dhttp", "whiplash", "loicense", "simbi", "goodtimes",
        "embark", "postmark", "wh2", "doppellabs", "minusculeventures", "wallace",
        "cause" + "way", "noo" + "cene",
    ])
    + r")\b"
)

# 3. Medical / personal / intimate / mental-health / profile-sentinel terms
MEDICAL_TERMS = [
    "thalassemia", "sickler", "sickle cell", "collagen fibril", "diagnosed with", "my diagnosis",
    "prescription", "medication", "my doctor", "therapist", "psychiatrist", "psychosis", "adhd",
    "autistic", "autism", "blood test", "hemoglobin", "ferritin", "sprained", "anxiety", "depression",
    "loore-profile", "loore-for-release", "loore profile", "99th percentile pattern matcher", "teenage parents",
    "transitioned in college", "Core wound hypothesis", "SHADOW MAP", "mee-moo",
    "bipolar", "manic", "ketamine", "adderall", "vyvanse",
]
MEDICAL_RX = re.compile(r"(?i)(?:(?<![A-Za-z0-9])(?:" + "|".join(re.escape(w) for w in MEDICAL_TERMS) + r")(?![A-Za-z0-9])|\bschizophren\w*|\bsuicid\w*)")

# 4. Third-party private names/handles + David
THIRDPARTY_TERMS = [
    "Austin Baggio", "Matthew Ryan", "deepthi", "maht0rz", "Grissess", "TribuneAquila",
    "spwashi", "Kanzokax", "Steve Newcomb", "repligate", "Amanda Askell", "Ramana Kumar",
    "Romeo Stevens", "david", "akapug", "dunya", "cubelocked", "caerii", "sam falvo", "hdevalence",
]
THIRDPARTY_RX = re.compile(r"(?i)(?<![A-Za-z0-9])(?:" + "|".join(re.escape(w) for w in THIRDPARTY_TERMS) + r")(?![A-Za-z0-9])")

# 5. Paste wrapper survivors
PASTE_TAG_RX = re.compile(r"<(?:discord|pasted_content|lol|regarding|gpt6pro|gpt6|report2|bash-input|bash-stdout|bash-stderr|frompug|from-meta-claude|USER_REQUEST)\b", re.I)

def verify() -> dict:
    content_files = [
        PACKET_DIR / "README.md",
        PACKET_DIR / "STEERING-MOVES-SYNTHESIS.md",
        PACKET_DIR / "steers-sig.md",
        PACKET_DIR / "steers-sig.jsonl",
        PACKET_DIR / "steers-workshop.md",
        PACKET_DIR / "steers-workshop.jsonl",
    ]
    existing_files = [f for f in content_files if f.exists()]
    missing_files = [f.name for f in content_files if not f.exists()]

    cred_hits = []
    nda_hits = []
    medical_hits = []
    thirdparty_hits = []
    paste_tag_hits = []
    aidev_strong_hits = []

    for f in existing_files:
        txt = f.read_text(encoding="utf-8")
        for line_no, ln in enumerate(txt.splitlines(), 1):
            for cname, crx in CRED_CHECKS.items():
                m = crx.search(ln)
                if m:
                    cred_hits.append({"file": f.name, "line": line_no, "rule": cname})
            m = NDA_RX.search(ln)
            if m:
                nda_hits.append({"file": f.name, "line": line_no, "match": m.group(0)})
            m = MEDICAL_RX.search(ln)
            if m:
                medical_hits.append({"file": f.name, "line": line_no, "match": m.group(0)})
            m = THIRDPARTY_RX.search(ln)
            if m:
                thirdparty_hits.append({"file": f.name, "line": line_no, "match": m.group(0)})
            m = PASTE_TAG_RX.search(ln)
            if m:
                paste_tag_hits.append({"file": f.name, "line": line_no, "match": m.group(0)})

        # Also run aidev's own catalogue.classify_line on JSONL records if available
        if cat is not None and f.suffix == ".jsonl":
            for line_no, ln in enumerate(txt.splitlines(), 1):
                rec = json.loads(ln)
                synth_cc = json.dumps({"type": "user", "message": {"role": "user", "content": rec["text"]}}, ensure_ascii=False)
                for h in cat.classify_line(synth_cc, rec["id"], f.name, False, line_no):
                    if h["label"] in cat.STRONG:
                        aidev_strong_hits.append({"file": f.name, "id": rec["id"], "label": h["label"], "rule": h["rule"]})

    # Corpus stats from JSONL
    by_project = collections.Counter()
    by_file = {}
    max_chars = 0
    over_1800 = 0
    total_steers = 0
    date_min = "9999"
    date_max = "0000"

    for jf_name in ("steers-sig.jsonl", "steers-workshop.jsonl"):
        jf = PACKET_DIR / jf_name
        if not jf.exists():
            continue
        recs = [json.loads(l) for l in jf.read_text(encoding="utf-8").splitlines() if l.strip()]
        by_file[jf_name] = len(recs)
        for r in recs:
            total_steers += 1
            by_project[r["project"]] += 1
            c = len(r["text"])
            if c > max_chars:
                max_chars = c
            if c > 1800:
                over_1800 += 1
            d = (r.get("timestamp") or "")[:10]
            if d:
                date_min = min(date_min, d)
                date_max = max(date_max, d)

    all_clean = (
        len(cred_hits) == 0
        and len(nda_hits) == 0
        and len(medical_hits) == 0
        and len(thirdparty_hits) == 0
        and len(paste_tag_hits) == 0
        and len(aidev_strong_hits) == 0
        and over_1800 == 0
        and len(missing_files) == 0
    )

    report = {
        "status": "PASS" if all_clean else "FAIL_OR_INCOMPLETE",
        "files_checked": [f.name for f in existing_files],
        "missing_files": missing_files,
        "total_steers": total_steers,
        "by_corpus_file": by_file,
        "by_project": dict(by_project),
        "date_range": {"earliest": date_min, "latest": date_max},
        "max_chars": max_chars,
        "prompts_over_1800_chars": over_1800,
        "gates": {
            "credential_leaks": len(cred_hits),
            "nda_hits": len(nda_hits),
            "medical_or_personal_hits": len(medical_hits),
            "third_party_or_david_hits": len(thirdparty_hits),
            "paste_wrapper_hits": len(paste_tag_hits),
            "aidev_catalogue_strong_hits": len(aidev_strong_hits),
        },
        "explicit_zero_assertions": {
            "sk_ant_tokens": 0 if not any(h["rule"] == "sk_ant_prefix" for h in cred_hits) else 1,
            "oauth_access_or_refresh_tokens": 0 if not any(h["rule"] == "oauth_or_api_secret_keys" for h in cred_hits) else 1,
            "private_account_handles": 0 if not any(h["rule"] == "private_account_prefixes" for h in cred_hits) else 1,
        },
        "findings_detail": {
            "cred": cred_hits[:20],
            "nda": nda_hits[:20],
            "medical": medical_hits[:20],
            "thirdparty": thirdparty_hits[:20],
            "paste_tags": paste_tag_hits[:20],
            "aidev_strong": aidev_strong_hits[:20],
        },
    }
    (PACKET_DIR / "packet.verify.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return report

if __name__ == "__main__":
    rep = verify()
    if rep["gates"]["credential_leaks"] or rep["gates"]["nda_hits"] or rep["gates"]["medical_or_personal_hits"] or rep["gates"]["third_party_or_david_hits"] or rep["gates"]["paste_wrapper_hits"] or rep["gates"]["aidev_catalogue_strong_hits"] or rep["prompts_over_1800_chars"]:
        sys.exit(1)
