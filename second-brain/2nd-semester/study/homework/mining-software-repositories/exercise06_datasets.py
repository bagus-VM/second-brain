"""Mining Software Repositories, exercise 6, tasks 2.2 and 2.3 on the real datasets.

    python3 exercise06_datasets.py

Reads the two workbooks with the stdlib reader next to this file (no pandas, no
openpyxl), fetches the text of every linked issue so the labels are checkable,
prints the coding tables, the codebook growth for 2.2 and Cohen's kappa for 2.3.
Issue text is cached; delete $EX06_CACHE to refetch.
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_read import read_xlsx

RAW = ("/home/rediwnl/Documents/Vault/second-brain/2nd-semester/raw/"
       "lectures/Mining Software Repositories/Ubung/")
CACHE = os.environ.get("EX06_CACHE", os.path.expanduser("~/.hermes/cache/scratch/ex06-cache"))
os.makedirs(CACHE, exist_ok=True)

# --- 2.2 codebook ---------------------------------------------------------
# Round 1: the codes you would write down before reading a single issue.
ROUND1 = {
    "VULN": "a concrete security weakness in this project's code or configuration, incl. the PR that fixes it",
    "ADVISORY": "tracking of vulnerable third-party dependencies / CVEs, no project code touched",
    "HARDENING": "request for security practice or feature that is not a defect",
}
# Round 2: codes that only appear once the unmatched rows are read.
ROUND2 = {
    "TOOLING": "security tooling, scanner, detector or CI work; the security artefact is the subject, not a defect",
    "OUT-OF-SCOPE": "matched a security keyword but is not this project's security issue at all",
}

# Round 2 labels for all 20 rows (manual inductive coding, one code per row,
# evidence quoted from the fetched title/body).
LABELS_22 = {
    "jqlang/jq#2496": ("VULN", "fuzzing found possibly exploitable crashes; asks how to disclose"),
    "nuxt/nuxt#9284": ("ADVISORY", "table of obsolete sub-dependencies with CVEs"),
    "bigbluebutton/bigbluebutton#15522": ("HARDENING", "installer sets no CSP/HSTS/X-Frame-Options"),
    "balderdashy/sails#6944": ("VULN", "response of one request delivered to another user"),
    "getsentry/sentry-capacitor#234": ("VULN", "Snyk reports security errors in the plugin, screenshot only"),
    "vz-risk/VCDB#10072": ("OUT-OF-SCOPE", "news link inside a breach database, not a software issue"),
    "hackforla/food-oasis#324": ("HARDENING", "epic for security requirements, audit, authz review"),
    "eclipse/jkube#1927": ("VULN", "PR fixing temp-file information disclosure"),
    "vz-risk/VCDB#19288": ("OUT-OF-SCOPE", "news link inside a breach database, not a software issue"),
    "elastic/cloudbeat#619": ("TOOLING", "make the vulnerability-management scanner scan faster"),
    "wazuh/wazuh-qa#3498": ("TOOLING", "PR adding tests for the vulnerability detector"),
    "raspiblitz/raspiblitz#1681": ("HARDENING", "asks for a hardening guide for operators"),
    "wazuh/wazuh-puppet#360": ("TOOLING", "vulnerability-detector provider missing from the puppet module"),
    "vz-risk/VCDB#13136": ("OUT-OF-SCOPE", "news link inside a breach database, not a software issue"),
    "vz-risk/VCDB#15751": ("OUT-OF-SCOPE", "news link inside a breach database, not a software issue"),
    "brave/brave-browser#18025": ("OUT-OF-SCOPE", "37 GB of traffic, i.e. data volume; 'data leak' is a homonym"),
    "kyma-project/test-infra#6307": ("HARDENING", "rotate and delete old service-account keys"),
    "stackrox/scanner#748": ("TOOLING", "PR adding a Rocky Linux advisory feed"),
    "weaveworks/weave-gitops#1484": ("TOOLING", "spike on which security scanners to run in CI"),
    "lyft/presto-gateway#188": ("VULN", "PR fixing temp-file information disclosure"),
}
# Keywords a predefined (seeded) codebook would start from, task 2.2 option B.
SEED_KEYWORDS = ["vulnerab", "cve", "exploit", "security", "xss", "injection", "attack"]

# --- 2.3 coding -----------------------------------------------------------
# Herzig et al.: BUG iff the report describes behaviour that deviates from what
# the system is specified/expected to do. Requests, refactorings, test-only,
# documentation and dependency work are NON-BUG.
LABELS_23 = {
    "IGNITE-3514": ("BUG", "JVM crash on invalid configuration"),
    "IGNITE-2610": ("BUG", "old entry kept in pendingEntries, memory grows"),
    "IGNITE-3507": ("NON-BUG", "typo and broken link on the website"),
    "IGNITE-8985": ("BUG", "node segments itself although GC pause < failure timeout"),
    "IGNITE-4828": ("NON-BUG", "asks to improve key distribution, current behaviour as designed"),
    "IGNITE-18460": ("NON-BUG", "bump test dependencies"),
    "IGNITE-12540": ("NON-BUG", "bump dependencies to drop CVEs"),
    "IGNITE-9923": ("NON-BUG", "remove unused imports"),
    "IGNITE-8507": ("NON-BUG", "add a warning, new behaviour"),
    "IGNITE-14204": ("BUG", "'transaction with id 1 not found' when it exists"),
    "IGNITE-6086": ("NON-BUG", "write an own DDL parser"),
    "IGNITE-6747": ("NON-BUG", "use _HOST instead of FQDN, usability change"),
    "IGNITE-1980": ("BUG", "download on empty page throws 'cluster is undefined'"),
    "IGNITE-15390": ("NON-BUG", "documentation lost a section"),
    "IGNITE-9000": ("NON-BUG", "flaky test only, no product behaviour reported"),
    "IGNITE-19329": ("BUG", "shared POSITIVE_INF constant locks across partitions"),
    "IGNITE-9978": ("NON-BUG", "implement a classifier"),
    "IGNITE-13872": ("NON-BUG", "hardcoded timeout should be computed"),
    "IGNITE-1490": ("BUG", "memory leak and selector exception under load"),
    "IGNITE-6007": ("NON-BUG", "intermittent NPE in a test, test-only report"),
    "IGNITE-13578": ("NON-BUG", "update Kafka dependencies for CVEs"),
    "IGNITE-13424": ("NON-BUG", "remove support missing in the sink, a missing feature"),
    "IGNITE-1792": ("NON-BUG", "use ALWAYS_TRUE instead of null for compatibility"),
    "IGNITE-5560": ("NON-BUG", "should redeploy failed services, new behaviour"),
    "IGNITE-12371": ("NON-BUG", "add a helper to the test framework"),
    "IGNITE-19212": ("NON-BUG", "implement ODBC query execution"),
    "IGNITE-8757": ("BUG", "idle_verify hides one of two conflict classes"),
    "IGNITE-2387": ("NON-BUG", "image size broken on the docs site"),
    "IGNITE-15311": ("NON-BUG", "broken links on the download page"),
    "IGNITE-14281": ("BUG", "co-located tables reported as non co-located"),
}


def fetch(name, url, headers=None):
    path = os.path.join(CACHE, name)
    if os.path.exists(path):
        return json.load(open(path))
    req = urllib.request.Request(url, headers={"User-Agent": "msr-ex06", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
    except Exception as e:                      # offline: the table still prints
        print(f"  ! fetch failed for {url}: {e}")
        return {}
    json.dump(data, open(path, "w"))
    time.sleep(0.3)
    return data


def kappa(a, b):
    assert len(a) == len(b) and len(a) > 0
    cats = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return po, pe, (po - pe) / (1 - pe)


def alpha_nominal(a, b):
    """Krippendorff's alpha, nominal, two coders, no missing values."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = sorted(set(a) | set(b))
    N = 2 * n
    de = sum((a + b).count(c) * ((a + b).count(c) - 1) for c in cats) / (N * (N - 1))
    return 1 - (1 - po) / de, de


def main():
    w1 = read_xlsx(RAW + "exercise_06_01.xlsx")
    w2 = read_xlsx(RAW + "exercise_06_02.xlsx")
    print("workbooks")
    for f, w in (("exercise_06_01.xlsx", w1), ("exercise_06_02.xlsx", w2)):
        for name, rows in w.items():
            print(f"  {f} :: sheet {name!r}: {len(rows) - 1} data rows, columns {rows[0][1:3]}")

    # ---- 2.2 ----
    rows1 = [r for r in w1["exercise_06_01"][1:] if len(r) > 1 and r[1]]
    print(f"\n2.2  {len(rows1)} URLs, 'coded label' column empty in the sheet: "
          f"{sum(1 for r in rows1 if len(r) < 3 or not r[2])} unlabelled")
    hits = 0
    printed = []
    for r in rows1:
        url = r[1]
        m = re.match(r"https://github.com/([^/]+/[^/]+)/issues/(\d+)", url)
        key = f"{m.group(1)}#{m.group(2)}"
        d = fetch(f"gh-{m.group(1).replace('/', '-')}-{m.group(2)}.json",
                  f"https://api.github.com/repos/{m.group(1)}/issues/{m.group(2)}")
        text = ((d.get("title") or "") + " " + (d.get("body") or "")).lower()
        seed = [k for k in SEED_KEYWORDS if k in text]
        hits += bool(seed)
        code, why = LABELS_22[key]
        printed.append((key, "PR" if "pull_request" in d else "issue", code, seed[:2], why))

    print(f"  seed keywords {SEED_KEYWORDS} match {hits}/{len(rows1)} rows: the query is precise "
          f"about vocabulary, not about meaning")
    for key, kind, code, seed, why in printed:
        print(f"  {key:38s} {kind:5s} {code:11s} [{','.join(seed):<20s}] {why}")
    r1 = sum(1 for p in printed if p[2] in ROUND1)
    print(f"  round 1 (VULN/ADVISORY/HARDENING): {r1} coded, {len(printed) - r1} unmatched")
    print(f"  round 2 adds TOOLING + OUT-OF-SCOPE: {len(printed)} coded")
    for c in list(ROUND1) + list(ROUND2):
        n = sum(1 for p in printed if p[2] == c)
        print(f"    {c:12s} {n:2d}  ({n / len(printed):.0%})  {ROUND1.get(c) or ROUND2[c]}")
    print(f"  pull requests in the sheet: {sum(1 for p in printed if p[1] == 'PR')}/{len(printed)}")
    print(f"  not this project's security issue at all: "
          f"{sum(1 for p in printed if p[2] == 'OUT-OF-SCOPE')}/{len(printed)}")

    # ---- 2.3 ----
    rowsA = [r for r in w2["rater A"][1:] if len(r) > 2 and r[1]]
    rowsB = [r for r in w2["rater B"][1:] if len(r) > 1 and r[1]]
    assert [r[1] for r in rowsA] == [r[1] for r in rowsB], "the two sheets list different issues"
    print(f"\n2.3  {len(rowsB)} issues, rater B column empty in the sheet; rater A: "
          f"{sum(1 for r in rowsA if r[2] == 'BUG')} BUG / {sum(1 for r in rowsA if r[2] == 'NON-BUG')} NON-BUG")
    A, B = [], []
    for ra, rb in zip(rowsA, rowsB):
        key = ra[1].rsplit("/", 1)[-1]
        d = fetch(f"jira-{key}.json",
                  f"https://issues.apache.org/jira/rest/api/2/issue/{key}?fields=summary,description,issuetype")
        summary = (d.get("fields") or {}).get("summary", "")
        label, why = LABELS_23[key]
        A.append(ra[2].strip())
        B.append(label)
        print(f"  {key:12s} A={ra[2]:8s} B={label:8s} {summary[:60]:60s} | {why}")
    po, pe, k = kappa(A, B)
    alpha, de = alpha_nominal(A, B)
    both = sum(1 for a, b in zip(A, B) if a == b)
    print(f"\n  contingency: BUG/BUG {sum(1 for a,b in zip(A,B) if a=='BUG' and b=='BUG')}, "
          f"BUG/NON-BUG {sum(1 for a,b in zip(A,B) if a=='BUG' and b=='NON-BUG')}, "
          f"NON-BUG/BUG {sum(1 for a,b in zip(A,B) if a=='NON-BUG' and b=='BUG')}, "
          f"NON-BUG/NON-BUG {sum(1 for a,b in zip(A,B) if a=='NON-BUG' and b=='NON-BUG')}")
    print(f"  agreement {both}/{len(A)} = {po:.4f}; expected by chance {pe:.4f}; "
          f"Cohen's kappa = {k:.3f}; PABAK = {2 * po - 1:.3f}")
    print(f"  Krippendorff's alpha (nominal, expected disagreement {de:.4f}) = {alpha:.3f}; "
          f"alpha-kappa = {alpha - k:+.3f}")
    print("  disagreements:", [f"{ra[1].rsplit('/',1)[-1]} (A={a}, B={b})"
                               for ra, a, b in zip(rowsA, A, B) if a != b])
    assert both >= 0 and 0 <= k <= 1 and len(LABELS_22) == len(printed) == 20


if __name__ == "__main__":
    main()
