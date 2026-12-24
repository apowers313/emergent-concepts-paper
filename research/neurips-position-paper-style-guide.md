# How to Write a Successful NeurIPS Position Paper

Analysis of 3 oral-accepted papers from the inaugural NeurIPS 2025 Position Paper Track.

## Papers Analyzed

1. **"Machine Unlearning Doesn't Do What You Think"** (Cooper et al., 35+ authors) -- 30 pages, 160 references. Conceptual analysis bridging ML and law.
2. **"Position: ML Conferences Should Establish a 'Refutations and Critiques' Track"** (Schaeffer, Donoho et al., 14 authors) -- 37 pages, ~85 references. Meta-science institutional proposal.
3. **"Stop DDoS Attacking the Research Community with AI-Generated Survey Papers"** (Lin et al., 6 authors) -- 12 pages, 30 references. Empirical diagnosis + policy proposal.

---

## Mandatory NeurIPS Formatting Requirements

All three papers follow these required conventions:

| Requirement | How it appears in practice |
|---|---|
| **Title states the position** | Provocative, clear, and actionable. Two use imperative voice ("Stop DDoS...", "Should Establish..."), one uses contrarian framing ("Doesn't Do What You Think"). |
| **Abstract states the position** | First 2-3 sentences establish the problem; the position is stated explicitly ("we argue that..."). |
| **Bold position in introduction** | 2-4 bold sentences in the introduction capture the core claims. This is a NeurIPS requirement. |
| **Alternative Views section** | Two of three have a dedicated section (titled "Alternative Views" or "Alternative Viewpoints"). The third (Machine Unlearning) handles counterarguments implicitly throughout. The dedicated section approach is safer for compliance. |
| **NeurIPS preprint format** | Standard single-column review format, same as main conference. |

---

## Common Structure (Problem -> Evidence -> Impact -> Solution -> Defense)

All three papers follow the same logical arc despite different topics:

### 1. Introduction (~1-2 pages)
- Hook with a provocative claim or vivid metaphor
- State the core position in **bold text**
- Preview the argument with a section-by-section roadmap paragraph

### 2. Establish the Problem (~2-3 pages)
- Define terms precisely; expose conceptual confusions
- Use named, specific examples (not vague references)
- Close off alternative explanations systematically

### 3. Present Evidence (~2-3 pages)
- Quantitative data (DDoS paper: 10,063 arXiv papers analyzed)
- Concrete case studies (Unlearning: Spiderman, Mickey Mouse, CommonCanvas)
- Named examples of flawed papers (Refutations: 5 detailed cases across subfields)

### 4. Show Real-World Impact (~1-2 pages)
- Escalate stakes from technical to societal
- Walk through affected stakeholders
- Connect to policy, regulation, or community harm

### 5. Propose Solutions (~2-3 pages)
- Concrete, actionable recommendations (not vague calls for "more research")
- Design principles for proposed mechanisms
- Forward-looking vision beyond immediate fixes

### 6. Alternative Views (~0.5-1.5 pages)
- State each counterargument fairly
- Acknowledge its legitimacy ("These are serious considerations")
- Explain why the proposed solution addresses or outweighs the concern

### 7. Conclusion (~0.5 page)
- Restate the position concisely
- Reframe constructively ("pro-integrity, not anti-AI")

---

## Page Budget and Scale

| Paper | Main body | References | Appendices | Total |
|---|---|---|---|---|
| Machine Unlearning | 10 pp | 10 pp (160 refs) | 9 pp | 30 pp |
| Refutations Track | 10 pp | 10 pp (~85 refs) | 16 pp | 37 pp |
| DDoS Survey Papers | 9 pp | 1 pp (30 refs) | 2 pp | 12 pp |

**Key insight**: Main body is always ~10 pages. Appendices vary wildly (2-16 pages). Use appendices generously for supporting detail, worked examples, and additional case studies. Keep the main argument tight.

---

## Writing Style Patterns

### Tone
All three papers are **assertive but measured** -- they take clear positions without being combative or dismissive. Key phrases include:
- "We don't advocate formal bans" (DDoS)
- "These are serious considerations" before responding to counterarguments (Refutations)
- Acknowledging unlearning "may offer limited benefits" before critiquing it (Unlearning)

### Titles
Effective position paper titles share these traits:
- State the position directly (not a question)
- Use provocative or memorable framing
- Mix imperative voice with technical specificity
- Examples: "Stop DDoS Attacking...", "...Doesn't Do What You Think", "...Should Establish a 'Refutations and Critiques' Track"

### Metaphors and Framing Devices
Each paper uses a central metaphor that structures the entire argument:
- **DDoS attack** -- reframes diffuse concern as systemic infrastructure attack
- **Five mismatches** -- numbered framework that readers can cite individually
- **Structural analogy** to NeurIPS D&B Track -- gives institutional precedent

### Accessibility
All three papers are explicitly written for diverse audiences. The Unlearning paper even notes in a footnote that it is intended as a "standalone document" with "necessary (and sometimes elementary) background information." Footnotes and appendices handle depth without sacrificing readability.

---

## What Distinguishes Oral from Poster Acceptance

Based on the 9 orals vs 31 posters, oral papers tend to have:

1. **Broad community resonance** -- problems every NeurIPS attendee has personally experienced
2. **Original evidence** -- not just opinions but data, case studies, or worked examples
3. **Constructive proposals** -- specific mechanisms, not just diagnoses
4. **Cross-disciplinary credibility** -- large, diverse author teams spanning ML + law/policy/social science
5. **Memorable framing** -- a title and metaphor that travel beyond the paper
6. **Intellectual honesty** -- fair treatment of counterarguments, self-aware about limitations

---

## Actionable Checklist for Writing Your Position Paper

### Before Writing
- [ ] Identify a widespread misconception, overlooked problem, or needed institutional change
- [ ] Develop a central metaphor or framework (numbered mismatches, structural analogy, etc.)
- [ ] Gather original evidence: data analysis, named case studies, or a worked example
- [ ] Recruit co-authors who bring credibility in the domains your position spans

### Structure
- [ ] Title states the position directly (provocative but precise)
- [ ] Abstract states the position in the first 2-3 sentences
- [ ] Introduction uses **bold text** for 2-4 sentences capturing the core claims
- [ ] Introduction ends with a section-by-section roadmap paragraph
- [ ] Main body follows: Problem -> Evidence -> Impact -> Solutions
- [ ] Include an "Alternative Views" section addressing 2-3 counterarguments
- [ ] Conclusion restates position and reframes constructively
- [ ] Keep main body to ~10 pages; use appendices for supporting material

### Style
- [ ] Assertive but measured tone -- take a clear stand without being dismissive
- [ ] Use named, specific examples rather than abstract claims
- [ ] Ground abstract arguments in at least one detailed case study
- [ ] Write for your broadest audience; use footnotes for nuance
- [ ] Include a visual diagram of the argument structure (DDoS paper's Figure 2 approach)
- [ ] End with concrete, actionable recommendations, not just criticism

### References
- [ ] 30-160 references depending on scope (30 is fine; 160 for cross-disciplinary work)
- [ ] Weave related work into the argument rather than isolating it
- [ ] Use citations to: establish the problem, provide precedent, and ground specific claims

---

## Notable Differences Between the Three Papers

| Dimension | Machine Unlearning | Refutations Track | DDoS Survey Papers |
|---|---|---|---|
| Primary evidence type | Conceptual analysis + legal reasoning | Named case studies + structural analogy | Quantitative empirical data |
| Author count | 35+ | 14 | 6 |
| Reference count | 160 | ~85 | 30 |
| Core rhetorical move | Expose conceptual confusion | Propose institutional mechanism | Diagnose empirical trend |
| Alternative Views section | No (handled implicitly) | Yes (3 counterarguments) | Yes (2 counterarguments) |
| Appendix role | Additional domains (privacy, safety) | Full worked example submission | Additional evidence + analogy defense |

All three succeed despite very different approaches -- what unites them is clear position, original evidence, constructive solutions, and intellectual honesty.

---
*Analysis conducted June 2026 from PDFs downloaded from OpenReview.*
