# Munsik Kang

**Python developer · AI systems · Software testing**<br>
South Korea · Open to remote work and freelance projects

I build Python tools that help people follow automated work and check its results. My current project, HAUNT, brings agent activity, usage data, and report review into one terminal interface.

[English portfolio](https://kang9863.github.io/engineering-portfolio/) · [Interactive project demo](https://kang9863.github.io/engineering-portfolio/#haunt-views) · [Python sample](usage.py) · [Test suite](tests/test_usage.py) · [GitHub profile](https://github.com/kang9863)

## Selected project — HAUNT

**Personal project · Python, Textual, pytest**<br>
[Explore the six views](https://kang9863.github.io/engineering-portfolio/#haunt-views) · [Design notes](https://kang9863.github.io/engineering-portfolio/#ai)

When several AI tasks run together, a finished task can still need human review. HAUNT separates execution progress from review status so a reviewer can see what ran, what needs attention, and what is ready for a report.

| Engineering question | Design decision |
| --- | --- |
| How can a reviewer follow work in progress? | The dashboard summarizes activity. A separate pipeline view shows individual stages and elapsed time. |
| How much usage was actually recorded? | The usage service keeps recorded totals separate from estimates and calculates cost only when a unit price is configured. |
| How can the document model change without breaking existing callers? | A Python dataclass supports existing dictionary-style access. Tests cover conversion, copying, and use alongside older dictionaries. |

## Code sample — One event, two reporting months

A request records 150 tokens at **15:30 UTC on December 31**. In Seoul, the same request arrives at **00:30 on January 1**. If storage groups records by UTC month and the dashboard labels them by local date, a January report can show December data and an empty daily total.

This standalone example converts the cutoff and each event to the same reporting calendar before grouping. It uses synthetic data and runs locally with Python 3.10+ and an installed IANA time zone database.

```sh
python3 usage.py
python3 -m unittest discover -s tests -v
```

| Reporting zone | Month | Today | Recorded total | Month-end estimate |
| --- | --- | ---: | ---: | ---: |
| UTC | December 2026 | 150 | 150 | 150 |
| Asia/Seoul | January 2027 | 150 | 150 | 4,650 |

The estimate scales the recorded total by calendar days elapsed, counting the current day. A single event on January 1 produces a large extrapolation, so the report labels it separately. The estimate can change substantially as more observations arrive.

### What the tests catch

A formula that assumes 28 days per month can pass a test written only for February 2026. The [calendar tests](tests/test_usage.py) cover all four month lengths, including leap February. Other checks distinguish missing observations from recorded zero usage, reject ambiguous dates, and exclude future events.

The sample is a separate, AI-assisted demonstration inspired by a HAUNT reporting issue. It includes no private project source, service credentials, or operational data.

## Training and technical writing

- **KISA Academy** — 252 hours across four cybersecurity courses, including a 200-hour web and mobile program. [Training record](https://kang9863.github.io/engineering-portfolio/#about)
- **Technical writing** — A collection of 42 Korean-language resources covering personal projects, design decisions, and lab notes. [Browse the collection](https://kang9863.github.io/security-portfolio/#reports)

## Contact

For project inquiries and remote opportunities, see the [contact section of my portfolio](https://kang9863.github.io/engineering-portfolio/#about).
