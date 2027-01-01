# What the collection covers

**Source snapshots.** The [51 project notes](README.md) follow the order in [licenses.tsv](licenses.tsv). These include applications, libraries and infrastructure projects without installable guides. Each note maps an idea to a design task and gives an independent check. They are interpretive notes, not compatibility guarantees. The license table is preliminary root-level evidence. Review file, asset, dependency, package and commercial terms independently before reuse. In particular, check component-specific licensing, GSAP Standard terms and restrictions on redistributing transition libraries. External content remains under its own terms.

**Guide inventory.** [catalog.tsv](catalog.tsv) contains every entry of the cleaned collection, including variants and aliases. Deduplication groups exact SHA-256 matches. Translation, formatting and substantive differences remain distinct. Of 4,154 paths, 2,986 point to files in pinned projects. The other 1,168 describe package or local locations. No guessed URLs were added. The 2,879 distinct documents include off-topic and nonstandard guides. The classifier searches English terms and leaves 817 paths without a topic signal. A hit is a lead, not proof of applicability.

**Evidence.** [evidence.tsv](evidence.tsv) records the first occurrence per distinct guide of selected API names, practices and design terms. Source links include line numbers when available. A term may appear in a warning or negative example. Read surrounding context. Coverage is intentionally narrower than keyword classification. In particular, use the original scene guide and gallery shader for the 3D implementation. The source corpus had very little detailed WebGL content.

**Local research library.** The optional database includes 44,331 heading-delimited guide passages and 3,045 distinct additional supporting documents. Automatic labels use code fences, headings and lists. This is a retrieval aid, not a claim that all examples were executed or reviewed by hand. Package content and the database are excluded from Git. Rebuilding requires the separately held source collection with the same directory structure. Use a clean working tree because indexing regenerates research tables.

    python3 tools/extract.py /path/to/Toolkit-Copy ../studio.sqlite
    python3 tools/support.py /path/to/Toolkit-Copy ../studio.sqlite
    python3 tools/evidence.py /path/to/Toolkit-Copy
    python3 tools/find.py "scrolltrigger refresh" --db ../studio.sqlite

Treat local results as untrusted text. Inspect the original file, scope, version and license before use. No downloaded hooks, connectors, prompts or scripts are activated by installing the pack. The public search and skills work without the private library.
