#!/bin/sh
# Re-collect the source directories into this repository. Sources are never modified.
set -eu
N=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
R="rsync -a --delete --delete-excluded --exclude .git --exclude .DS_Store --exclude node_modules"
mkdir -p "$N/crawl" "$N/symposium" "$N/ember" "$N/sig" "$N/campaign" "$N/ember-spirit"
$R --exclude run/ "$HOME/ember/expansive-crawl-2026-11-27/" "$N/crawl/"
mkdir -p "$N/crawl/briefs"; cp "$HOME"/ember/expansive-crawl-2026-11-27/run/*.md "$N/crawl/briefs/" 2>/dev/null || true
$R --exclude run/ "$HOME/ember/what-to-build-symposium-2026-11-27/" "$N/symposium/"
for d in literature-2026-11 multimodel-dialogues obend-and-dregg play-mechanics-symposium-2026-11-26 spelunk-and-archaeology sig-v2-carbon-deep-review-2026-11-26; do $R "$HOME/ember/$d/" "$N/ember/$d/"; done
cp "$HOME"/ember/INDEX.md "$HOME"/ember/sig-v2-protocol-up-architecture-bible-2026-11-27.md "$HOME"/ember/sig-v2-thick-context-handoff-2026-11-27.md "$N/ember/"
$R --exclude 2026-11-22-sig-v1-critical-audit.md --exclude 2026-11-22-scp-containment-catalog.md --exclude LINK-VENTURES-DEMO-AND-BUILD-HOT-AUDIT.md --exclude audits/ "$HOME/sig/sig-v2-docs/" "$N/sig/sig-v2-docs/"
$R "$HOME/sig/ember-steers-packet/" "$N/sig/ember-steers-packet/"
cp "$HOME/dev/whatember/PROGRAM-2026-11-27-end-of-month-campaign.md" "$N/campaign/00-first-draft-rejected.md"
mkdir -p "$N/promising"; $R --exclude run/ "$HOME/ember/promising-2026-11-27/" "$N/promising/"
mkdir -p "$N/substrate"; $R --exclude run/ "$HOME/ember/shared-substrate-2026-11-27/" "$N/substrate/"
S="$HOME/ember/ember-spirit"
cp "$S/EMBER-SPIRIT.md" "$S/SKILL.md" "$S/spirit.mjs" "$S/spirit.py" "$S/EXTRACTOR-AUDIT.md" "$S/VERIFY-REPORT.json" "$N/ember-spirit/"
$R --exclude cofounder-and-peer-collision.md "$S/slices/" "$N/ember-spirit/slices/"
# Scrub, in the copies only: a local admin password and a home network's addresses.
grep -rIlE 'Magnolia123|192\.168\.50\.' "$N" --exclude-dir=.git --exclude=sync.sh | while IFS= read -r f; do
  sed -i '' -E 's/Magnolia123!?/[redacted]/g; s/192\.168\.50\.[0-9]+/192.168.x.x/g' "$f"
done
# The cofounder slice is not published: drop its section from the master reference copy as well.
awk '/^## cofounder-and-peer-collision/{skip=1; next} /^## /{skip=0} !skip' "$N/ember-spirit/EMBER-SPIRIT.md" > "$N/ember-spirit/.tmp" && mv "$N/ember-spirit/.tmp" "$N/ember-spirit/EMBER-SPIRIT.md"
# Remaining references to the unpublished slice, and one quote naming a third party.
python3 - "$N/ember-spirit" <<'PY'
import sys,os,re,json,glob
d=sys.argv[1]
for f in glob.glob(d+"/**/*.md",recursive=True):
    t=open(f,encoding="utf-8").read()
    ls=[l for l in t.split("\n") if "cofounder-and-peer-collision" not in l and "DRAFT MESSAGE TO ALIF" not in l and "Silent on cofounder overrides" not in l]
    t="\n".join(ls)
    t=re.sub(r",? and silent on cofounder overrides","",t)
    t=t.replace("working near a cofounder's area, ","").replace("a cofounder's area, ","")
    open(f,"w",encoding="utf-8").write(t)
p=d+"/VERIFY-REPORT.json"
def strip(o):
    if isinstance(o,dict): return {k:strip(v) for k,v in o.items() if "cofounder-and-peer-collision" not in k}
    if isinstance(o,list): return [strip(v) for v in o if not (isinstance(v,str) and "cofounder-and-peer-collision" in v)]
    return o
json.dump(strip(json.load(open(p))),open(p,"w"),indent=2)
PY
# wave1/ is a frozen snapshot of each terminal's own account after the first evening (2026-11-27); not re-collected.
# Second wave: each repository's current README, HORSESHIT.md and EXCITEMENTS.md.
for r in ochevidnost alchemy orthogonal gorodok casaudit strongfield saltwater launchloop nexus magmatter dislocation toposophy femtosecond noreaction starkeeper sentient-rights turchin feasnum; do
  mkdir -p "$N/wave2/$r"
  for f in HORSESHIT.md README.md EXCITEMENTS.md; do [ -f "$HOME/dev/$r/$f" ] && cp "$HOME/dev/$r/$f" "$N/wave2/$r/$f"; done
done
