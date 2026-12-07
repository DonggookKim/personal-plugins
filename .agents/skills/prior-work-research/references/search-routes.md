# Search routes and evidence

These are source families and example destinations, not a mandatory provider list or a claim that the current environment can access them. Use direct search if available; otherwise indexed web queries (including site filters) and original links. A site-filtered web query is not equivalent to searching the site's own full index.

| Route | Desired evidence | Discovery sources (examples) | Verification sources |
| --- | --- | --- | --- |
| Research / theory | Principles, methods, experiments, scholarly precedent | Google Scholar, Semantic Scholar, OpenAlex, arXiv, field-specific indexes (e.g. PubMed, IEEE Xplore, ACM DL); local academic indexes when relevant | Original paper, publisher/conference, project site, supplements, official code/data, replication and later citations |
| Implementation / software | Existing executable capability, API, architecture, code or skill | GitHub/GitLab, package registries (PyPI, npm, crates.io, etc.), Hugging Face, official product/API docs, skill/MCP directories, developer forums | Actual repository source, README and examples, releases/issues, package metadata, official docs, license and dependency files |
| Making / physical creation | Practical built examples, designs, assembly methods, parts, test demonstrations | YouTube, Instructables, Hackaday/Hackaday.io, maker forums (Arduino, Raspberry Pi, Reddit etc.), Printables/Thingiverse, manufacturer/distributor catalogs, relevant local communities | Original build log/video/transcript, CAD/STL/schematics, BOM, datasheets, assembly notes, independent builds and failure reports |

General web search bridges sources for every route. For a technical standard use its issuing body; for relevant commercial products use official manufacturer docs and independent reviews. Patent databases (Google Patents, Espacenet, KIPRIS etc.) are optional cross-route sources when invention history or technical disclosures matter; not a freedom-to-operate opinion. Do not turn a technical investigation into patent clearance or shopping unless requested.

## User-required sources

Domain experts can supply specialist sites, paper indexes, repositories, YouTube channels, community forums, manufacturers or individual pages. Add them to the relevant route before selecting generic search providers. Distinguish a single page from a site/channel-wide search; do not infer exhaustive crawling from a URL. Use authorized connectors for connected/private URLs and ordinary direct access or domain-filtered web queries for public sources, as available. For each required source log the original URL/name, requested scope, actual access method, coverage (inspected / partial / inaccessible / waived), relevant evidence or no relevant findings, and reason for any gap. A failed access attempt does not satisfy content inspection; if necessary request a user-provided excerpt without claiming it was checked. Do not bypass authentication or access controls. Unless the user restricts the scope, cross-check beyond these sources to avoid source bias.

## Research

- Query by phenomenon, problem, method, application domain, synonyms and survey/review terminology; use citations and authors to find foundational and follow-up work.
- Extract contribution, assumptions, experimental setting, datasets, baselines, reported metrics and limitations. Identify peer-reviewed vs preprint when verifiable; record conflicting or negative evidence.
- Separate paper availability from code, weights and datasets; verify each relevant license separately. Author-reported metrics are not independent replication or local measurements.

## Implementation

- Query by capability and target stack, not only the intended component name. Check built-in platform functions and approved dependencies before proposing custom development.
- Explore package names, code symbols, feature docs, examples, releases, issues, compatibility and deprecation notices. Differentiate sample, prototype, maintained library and usable service.
- Record license, supported runtime, interface, integration and maintenance cost, data/security concerns, and missing functionality. Source inspection does not establish successful execution.

## Making

- Query by function plus terms such as DIY, build, prototype, teardown, how to make, assembly, jig, schematic, BOM, CAD, STL, calibration, failure; translate concepts for relevant local maker communities. Search by mechanism or equivalent use in other domains (wearables, robotics, sports, rehabilitation, etc.), not just the exact object.
- Include video search when physical construction, motion, attachment, assembly or operation is better shown than described. YouTube is a meaningful source family, not an unconditional mandatory call. Use direct video search when available, or site:youtube.com queries via web search; report the actual method and limits. Use other local video/community platforms when relevant.
- For a video, capture title, creator, link, publication date if visible, observed material or transcript details, timestamps only when verified, and linked build files. Distinguish inspected video frames, transcript, description, and snippet. A video demonstration is not proof of repeatability or performance.
- Extract mechanism, components and specifications, dimensions, mounting, wiring, fabrication process, tools, approximate costs (with currency/date/region when known), calibration, test conditions, observed failures, and reproducibility. Mark missing BOM/design files and differences in operating conditions. Do not invent dimensions, part numbers or costs.
- Cross-check datasheets, manufacturer operating limits and independent builds where relevant. Distinguish a commercial product, a render/concept, a claimed prototype, a demonstrated physical build, and independent replication. Address physical safety, skin contact, power, load or environmental constraints when relevant. Never treat unverified maker instructions as a safety certification.

## Routing examples

| User intent | Primary | Secondary / reason |
| --- | --- | --- |
| Find theoretical ways to estimate a hidden joint from images | Research | Implementation if code/weights are needed |
| Integrate pose estimation into a Python pipeline | Implementation | Research to understand accuracy/occlusion assumptions |
| Make a wearable joint-angle sensor for use under clothing | Making | Research for sensing/calibration; Implementation for firmware or data capture if needed |
| Discover existing research-before-coding agent skills | Implementation | Research only if scholarly evidence about workflows is requested |
| Survey alternatives for solving a problem before choosing a mechanism | Route(s) matching requested evidence | Expand across routes if comparing physical and software solutions is central |

## Source and search record

For each selected route record source family, platform/domain, actual access method (native index, site-filtered web, connected repo, direct URL, etc.), query/concept, and coverage gaps. Mark not searched, unavailable, searched/no relevant results, discovered only, or inspected. Never state a named engine was searched when it was only mentioned in the plan. For each candidate identify the underlying work and attach links to available artifacts; separate observed evidence, source claims, and inference. If primary evidence cannot be opened, label the candidate provisional and explain why. Avoid duplicating the same project merely because it has a paper, repo and video.
