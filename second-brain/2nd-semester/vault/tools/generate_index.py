"""Generate 2nd-semester/index.md from note frontmatter.

Groups pages by course, keeps counts honest. Re-runnable.
"""
import os
import re
from collections import OrderedDict

SEM = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(SEM, "index.md")

COURSE_ORDER = [
    "Search-Based Software Engineering",
    "Introduction to Deep Learning",
    "Dependable Distributed Systems",
    "Virtual Machines and Runtime Systems",
    "Advanced IT Security",
    "Bitcoin and Cryptocurrencies Technologies",
    "Reverse- and Reengineering",
    "Mining Software Repositories",
    "AI Engineering Lab (Block Seminar)",
    "Seminar on Hardware Security Solutions for the Internet of Things",
]


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    fm = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        block = text[3:end]
        for line in block.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    # first paragraph after the summary heading
    summary = ""
    m = re.search(r"## One-line Summary\s*\n+(.+?)(?:\n\n|\n##)", text, re.S)
    if m:
        summary = " ".join(m.group(1).split())
    else:
        # meta pages have no One-line Summary: fall back to the first sentence after the H1
        body = re.sub(r"^---.*?---", "", text, flags=re.S)
        m2 = re.search(r"^#\s+.*?\n+(.+?)(?:\n\n|\n#)", body, re.S | re.M)
        if m2:
            summary = " ".join(m2.group(1).split())
    return fm, summary


def collect(subdir):
    rows = []
    d = os.path.join(SEM, subdir)
    if not os.path.isdir(d):
        return rows
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        path = os.path.join(d, fn)
        fm, summary = parse(path)
        rows.append(
            {
                "slug": fn[:-3],
                "title": fm.get("title", fn[:-3]),
                "course": fm.get("course", "—"),
                "status": fm.get("status", "—"),
                "sources": fm.get("source_count", "—"),
                "summary": summary,
            }
        )
    return rows


concepts = collect(os.path.join("vault", "concepts"))
topics = collect(os.path.join("vault", "topics"))
courses = collect("courses")
courses = [c for c in courses if c["slug"] != "Courses"]

by_course = OrderedDict((c, []) for c in COURSE_ORDER)
for row in concepts:
    by_course.setdefault(row["course"], []).append(row)

lines = []
lines.append("---")
lines.append('title: "Semester 2 — Master Index"')
lines.append("tags: [meta, index, semester-2]")
lines.append("status: current")
import datetime as _dt
lines.append("last_updated: " + _dt.date.today().isoformat())
lines.append("---")
lines.append("")
lines.append("# Semester 2 — Master Index")
lines.append("")
lines.append("> Maintained by Professor White. Generated from note frontmatter; re-run `vault/tools/generate_index.py` after an ingest.")
lines.append("")
lines.append(f"**Courses:** {len(courses)} registered · **Concept pages:** {len(concepts)} · **Topic pages:** {len(topics)}")
lines.append("")
lines.append("---")
lines.append("")
lines.append("## Courses")
lines.append("")
lines.append("| Course | Professor | Exam | Page |")
lines.append("|--------|-----------|------|------|")
exam = {
    "Introduction to Deep Learning": "05.02.2027",
    "Dependable Distributed Systems": "16.02.2027",
    "Bitcoin and Cryptocurrencies Technologies": "12.02.2027",
    "Virtual Machines and Runtime Systems": "18.02.2027 (sole date)",
    "Advanced IT Security": "11.02.2027 (sheet said 05.04.2027 — retake unresolved)",
    "Reverse- and Reengineering": "23.02.2027 (Campus Portal, 90 points / 90 min)",
    "Mining Software Repositories": "10.02.2027 / 22.03.2027 (2nd preliminary)",
    "Search-Based Software Engineering": "08.02.2027; written or oral depends on participant count",
    "AI Engineering Lab (Block Seminar)": "report-based",
    "Seminar on Hardware Security Solutions for the Internet of Things": "04.01.2027 paper / 15.02.2027 talk",
}
prof = {
    "Introduction to Deep Learning": "Lemmerich",
    "Dependable Distributed Systems": "Reiser",
    "Virtual Machines and Runtime Systems": "Größlinger",
    "Advanced IT Security": "Posegga",
    "Reverse- and Reengineering": "Hammer",
    "Mining Software Repositories": "Herbold",
    "AI Engineering Lab (Block Seminar)": "—",
    "Seminar on Hardware Security Solutions for the Internet of Things": "Anagnostopoulos",
    "Search-Based Software Engineering": "Fraser",
}
for c in courses:
    t = c["title"]
    lines.append(f"| [[{c['slug']}]] | {prof.get(t, '—')} | {exam.get(t, '—')} | {c['status']} |")
lines.append("")
lines.append("## Concept Pages by Course")
lines.append("")
for course, rows in by_course.items():
    if not rows:
        continue
    lines.append(f"### {course}")
    lines.append("")
    lines.append("| Page | Summary | Sources | Status |")
    lines.append("|------|---------|---------|--------|")
    for r in rows:
        s = r["summary"].replace("|", "\\|")
        if len(s) > 140:
            s = s[:137].rstrip() + "…"
        lines.append(f"| [[{r['slug']}]] | {s} | {r['sources']} | {r['status']} |")
    lines.append("")
if topics:
    lines.append("## Topic Pages")
    lines.append("")
    lines.append("| Page | Summary | Sources | Status |")
    lines.append("|------|---------|---------|--------|")
    for r in topics:
        s = r["summary"].replace("|", "\\|")
        if len(s) > 140:
            s = s[:137].rstrip() + "…"
        lines.append(f"| [[{r['slug']}]] | {s} | {r['sources']} | {r['status']} |")
    lines.append("")
lines.append("## Gaps")
lines.append("")
lines.append("- Bitcoin and Cryptocurrencies Technologies (first ingested 2026-11-28): one 187-slide deck plus a 65-question pub quiz. The deck covers UTXO, Script/P2PKH/P2SH, SegWit, Schnorr/Taproot, fork resolution, Lightning, Ark, Spark, stablecoins and MuSig2, and its speaker notes carry the P2PKH stack walkthrough that the slide itself lacks. Professor, exam format, credits and registration are absent from the material; slide 2 promises Ethereum, altcoins and DeFi that the deck never delivers.")
lines.append("- Search-Based Software Engineering (new registration, first ingested 2026-11-07, replacing Energy Informatics 1): organisation deck + L1 introduction + L2 local search + L3/L4 evolutionary algorithms + L5 multi-objective optimisation, each with its lab notebook. Note the file numbering runs one ahead of the teaching units: 6_MultiObjectiveOptimisation is unit 5, as 5_EvolutionaryAlgorithms was unit 4. No assignment sheets are in `raw/`. Registration closed 2026-11-03 and is binding; four Java assignments (Artemis, individual work) and a written-or-oral exam are the assessment.")
lines.append("- Dropped on 2026-11-28: Machine Learning for Cybersecurity — course page, 3 lecture pages, homework folder and 4 raw sources removed (raw was git-tracked, so recoverable). Its 13 concept pages survive under other courses, which cite them.")
lines.append("- Dropped on 2026-11-07: Energy Informatics 1 — course page, 6 concept pages, 1 lecture page, 1 tutorial page and the 4 raw PDFs removed (raw was git-tracked, so recoverable).")
lines.append("- Introduction to Deep Learning: lectures 1-5, exercise sets 1-4 and 7, and Test 1 with the professor's own solutions are ingested. Exercise 7 (arrived 2026-12-04) is activation functions and initialization: ReLU/tanh variance derivations, softmax shift invariance, the sigmoid derivative, and a notebook with the depth table and dead-neuron measurements. The official solution leaves the tanh question unanswered; the notebook was not re-run because PyTorch is not installed. The six blackboard pages are handwritten photographs; they were transcribed on 2026-12-05 and carry the PnP setup and the general Var(w)=1/D_in proof. Lecture 5 (arrived 2026-11-28) is 'Multilayer Feedforward Networks II': regression and uncertainty output heads, mixture density networks, categorical cross-entropy and softmax, then activation functions and the regularisation/optimiser chapters. The official Test-1 solutions contain one real error: question 3's final computation graph node adds x^2 where the expression needs x^2*z^3, so its printed value 40.0000061 should be 144.000006 at the test point; at z = +/-1 the mistake is invisible.")
lines.append("- Dropped on 2026-10-20: Hardware-Oriented Security — all pages and raw sources removed.")
lines.append("- Reverse- and Reengineering was dropped on 2026-10-20 and has since been re-registered; lectures 1-8 and homework 1-8 are ingested (lecture 7 'Pointer Analysis' and homework 7 arrived 2026-11-28; homework 6, 7 and 8 are task notes, the sheets say not for submission). Lecture 7 adds pointer normalisation, the cubic worklist/bitvector solver with cycle collapsing, and Steensgaard's unification-based analysis; the deck's own worked example contradicts its caption on one points-to set ({alloc-1,y,z} vs the recomputed {alloc-1,x,y,z}). Lecture 8 adds OO call resolution (CHA/RTA/VTA), the lattice and monotone framework, sign analysis and the worklist algorithm; its formula text layer is damaged in places. Lecture 6's agenda items (control-flow analysis, interprocedural points-to, null-pointer analysis, flow-sensitive points-to) are still not developed.")
lines.append("- Mining Software Repositories (new registration, ingested 2026-10-22): 9 lecture decks and 8 exercise sheets. Every sheet carries an instruction against AI assistance; the student overruled it for the ungraded sheets on 2026-11-12, so E5-E7 are solved, E8 has its theory answered and its graph tasks blocked, and E1-E4 remain task notes. Exercise 6's two datasets (exercise_06_01.xlsx, exercise_06_02.xlsx) arrived 2026-11-25 and are now coded: two raters, 30 rows, Cohen's kappa = 0.831. Exercise 7's three GitHub-measurement tasks still need a PR export (author and commenter logins per PR) that is not in `raw/`. Exercise 8 (arrived 2026-12-04) needs an issue export, a commit export and the Tamburri paper for its graph construction and detection run; its theory is answered.")
lines.append("- Dropped on 2026-10-21: Scaling Database Systems — all pages and raw sources removed.")
lines.append("- Advanced IT Security: lectures 0, 0b, 1-7 and exercise sheets 0-7 are ingested, with official solutions for sheets 1-6. Sheet 6's official PDF arrived 2026-12-04 and confirms every answer; its header mislabels it Sheet 7. Lecture 7 (Authentication) covers identification vs authentication, the four factor classes, address-based trust, password hashing and salt, shadow passwords, web activation and the 2003 Passport .NET reset flaw. Sheet 7 is RSA and public-key cryptography and has no official solution yet. Lecture 5 (slides 127-146) is the randomness block - natural sources, PRNG/CSPRNG, the LCG, Blum Blum Shub, then keys and key management - and it is image-heavy: 13 of its 18 slides carry no text layer. Lecture 6 is public-key cryptography and PKI (Merkle-Hellman knapsack, elliptic curves, digital and electronic signatures, non-repudiation, certificates, CAs, X.509, the PKI life cycle, revocation and OCSP), delivered as two non-overlapping PDFs (1119 = slides 2-30, 1124 = 32-78); slides 1, 16, 18-29 and 31 are in neither. Remaining gaps: no slide material on key establishment or the later agenda topics.")
lines.append("- Virtual Machines and Runtime Systems: lectures 0-4, the `s02` example programs, and exercise sheets 1-6 are ingested. Sheet 6 (arrived 2026-12-04) is implemented and run on this Linux host: threaded, direct-threaded and two-superinstruction interpreters, with identical FDE/threaded/direct traces and medians 0.339/0.312/0.164/0.126 s. Its JVM type-inference half is hand-derived because no JDK is installed. Lecture 4 (s04, 109 slides) delivers all three agenda parts - VM taxonomy, the JVM (class file, bytecode, frames, method calls), interpretation, and garbage collection (reference counting, mark and sweep, two-space copying, conservative, concurrent, generational), ending on the GC cost model - but never gives JIT a chapter, never gives the verification algorithm, and leaves class loading, exceptions, threads and modern collectors out. Sheet 5's MiniVM cannot be executed here: no JDK or cmake is installed, so its traces are hand-executed against the shipped C++ source. `s00.pdf` was re-downloaded on 2026-11-21 and names two dates for the first exam (11.02.2027 and 18.02.2027); what distinguishes them is not stated.")
lines.append("- Dependable Distributed Systems: lectures 1-8 and exercises 1-8 ingested; official exercise-3 solutions cross-checked (their 3.3(a) arithmetic is wrong: the mean is 04:00, not 05:00). Lecture 7 (arrived 2026-11-28) is 'State machine replication and Paxos' - active replication, replica determinism, atomic broadcast, then Paxos with PREPARE/ACCEPT and VIEW-CHANGE and a table over five variants; three slides (throughput/latency) are figures with no numbers. Lecture 8 (arrived 2026-12-04) is Byzantine Paxos: Byzantine validity variants, Bracha randomized binary agreement, PBFT normal case, checkpoints and view change. Exercise 8 reads Paxos Made Live (the paper is not in `raw/`; the public Google Research copy was used) and adds the Paxos/PBFT fault bounds and Byzantine dissemination quorums. The semester plan is still labelled preliminary, so later planned topics have no slides in `raw/`.")
lines.append("- The first five Mining Software Repositories exercise sheets carry an instruction from their owner against AI assistance; the student overruled it for this course on 2026-11-12 (ungraded), so exercise 5 is solved and 1-4 remain task notes.")
lines.append("- Seminar on Hardware Security Solutions for the Internet of Things (ingested 2026-11-02): no lecture slides exist, only the kick-off deck and Overleaf guide. The deck forbids ChatGPT or any other automatic text generation, twice, and grades significant plagiarism 5,0. Whether the complete draft in `raw/.../paper/` is reused is undecided; the active repo is `projects/Seminar/` (skeleton only).")
lines.append("- Exam formats/dates marked TBD were not in the source material and are not guessed.")
lines.append("")

with open(OUT, "w", encoding="utf-8", newline="\r\n") as f:
    f.write("\n".join(lines))
print(f"wrote {OUT}: {len(concepts)} concepts, {len(topics)} topics, {len(courses)} courses")
