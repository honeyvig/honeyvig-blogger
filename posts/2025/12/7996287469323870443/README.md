# Schema and AI Overviews: Does structured data improve visibility?

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-12-03T03:59:00.000-08:00
- **Last updated:** 2025-12-03T03:59:44.837-08:00
- **Labels:** SEO
- **Original article:** [https://honeyvig.blogspot.com/2025/12/schema-and-ai-overviews-does-structured.html](https://honeyvig.blogspot.com/2025/12/schema-and-ai-overviews-does-structured.html)
- **Blogger post ID:** `7996287469323870443`

---

## A head-to-head schema experiment uncovers whether well-implemented structured data gives pages an edge in Google AI Overviews.

A controlled test compared three nearly identical pages: one with strong schema, one with poor schema, and one with none. 

Only the page with well-implemented schema appeared in an [AI Overview](https://searchengineland.com/google-ai-overviews-everything-you-need-to-know-449399) and achieved the best organic ranking. 

The results suggest that schema quality – not just its presence – may play a role in AI Overview visibility.

## Schema, AI Overviews, and the need for proof

AI Overview visibility is becoming increasingly important to businesses.

One debate within the SEO community has stood out: Does adding schema improve the chances of being cited in an AI Overview?

Schema was created to make webpages more machine-readable, and it has even been shown to help large language models – [like Microsoft’s](https://searchengineland.com/microsoft-bing-copilot-use-schema-for-its-llms-453455) – better interpret content freshness. 

That makes it tempting to assume schema is a best practice for AI visibility. 

Still, AI Overviews are the result of complex and layered processes. 

It’s difficult to draw firm conclusions from logic alone or from limited glimpses into one part of a model’s behavior.

That uncertainty is what motivated us to run a controlled experiment.

- In earlier work, Molly analyzed 100 healthcare sites and found a
slight correlation between schema use and AI Overview visibility. But
the correlation was not statistically significant, and the analysis had
two limitations: it didn’t assess the quality of the schema, and because
 it wasn’t an experiment, site differences in content, structure, and
audience couldn’t be controlled.

- At the same time, Benjamin’s experiments showed that ChatGPT
retrieved information more thoroughly and accurately from pages with [structured data](https://searchengineland.com/structured-data-seo-what-you-need-to-know-447304). Those findings pointed to schema’s role in AI visibility, but they didn’t address Google’s AI Overviews.

With those perspectives in mind, we decided to collaborate on a test
that would build on Molly’s earlier analysis and extend Benjamin’s
experiments into Google Search – focusing directly on whether schema
quality plays a role in AI Overview visibility.

***Dig deeper: [AI visibility: An execution problem in the making](https://searchengineland.com/ai-visibility-aexecution-problem-455846)***

## The setup: Three sites, three schema approaches

We built three single-page sites to compare schema directly: 

- One with well-implemented schema.

- One with poorly implemented schema.

- One with none. 

Aside from schema, the pages were kept as similar as possible, with keywords chosen to match in difficulty and search volume. 

After publishing, we submitted all three for indexing to see whether
they would rank – and, more importantly, whether any would appear in an
AI Overview.

Get the newsletter search marketers rely on.

[See terms.](https://searchengineland.com/termsofuse)

## The result: Only the page with well-implemented schema appeared in an AI Overview

The page with well-implemented schema was the only one to appear in an AI Overview. 

It also ranked for six keywords in traditional search, reaching as high as Position 3. 

Rank 3 was the highest conventional search rank achieved by any page
in our experiment, and it was also the query that triggered the AI
Overview appearance.

![Google AI Overviews - data pool vs data lake](https://searchengineland.com/wp-content/seloads/2025/09/Google-AI-Overviews-data-pool-vs-data-lake.png)

The page with poorly implemented schema ranked for 10 keywords and
peaked at Position 8, but none of its queries surfaced in an AI
Overview.

The page with no schema was crawled by Google within minutes of the others, but was not indexed. 

Without indexing, it didn’t rank for any keywords and could not appear in AI Overviews.

## Methodology: How we controlled for variables and defined ‘good schema’

To isolate schema as the variable, we kept everything else about the
test pages as consistent as possible – from keyword choice to site
setup.

### Keyword selection

We used Ahrefs to choose three keywords with identical metrics. Each returned an AI Overview at the time of selection:

- “How much does a marketing team cost.”

- “What are common elements in the promotional mix.”

- “Data pool vs. data lake.”

**Metrics (Ahrefs)**

- Keyword difficulty: 3

- Monthly search volume: 60

- Traffic potential: 20

We also chose keywords that were qualitatively similar and within the same general industry (marketing/martech).

### Site build controls

All three were single-page sites deployed on Vercel, with the following constraints applied consistently:

- No JavaScript.

- No custom domain name or homepage.

- No sitemap.

- No robots.txt file.

- No canonical tags.

### Schema treatments

To create a page that exemplified a solid implementation of schema best practices, we included:

- Complete `Article` schema with all required fields.

- `FAQ` schema for common questions.

- Breadcrumb navigation schema.

- Proper date formatting.

- Author and publisher information.

- Educational level and audience targeting.

- Related topics and mentions.

- Word count and reading time.

We deliberately introduced errors into the poor schema page, including:

- Incomplete `Article` schema (missing required fields).

- No `FAQ` schema despite having FAQ-like content.

- Missing breadcrumb navigation schema.

- Incorrect date format.

- Missing essential properties.

The third site was built without any schema at all. 

All three sites were submitted to Google on Aug. 29 and crawled the same night.

## Interpreting the results: Promising, but inconclusive

We don’t consider these results to be absolute proof that well-implemented schema plays a role in AI Overview presence. 

However, the story is clear: the page with well-implemented schema
was the winner in our small, carefully controlled test. It achieved the
best organic rank and was the only page to appear in an AI Overview.

We don’t see any obvious alternative explanation for why this happened, either. 

The “no schema” page had the lowest word count of the three pages, but [word count shouldn’t matter](https://searchengineland.com/best-word-count-seo-428016).

## What’s next

There’s still more to do. 

Unseen variables could have muddied the waters, and there’s always
the possibility that our results were simply a coin-flip-style fluke of
the Google algorithm.

As a follow-up, we plan to de-index the pages, create new pages with identical content, and then swap the schema. 

We want to see if putting schema on the “no schema” page gets it
indexed and ranked. That would be a very compelling result indeed.

## Appendix

For those who want to review the test materials directly, here are the URLs of the sites and supporting documentation:

**Test pages**

- [https://marketing-team-cost-no-schema.vercel.app/](https://marketing-team-cost-no-schema.vercel.app/) 

- [https://promotional-mix-poor-schema.vercel.app/](https://promotional-mix-poor-schema.vercel.app/) 

- [https://data-pool-vs-data-lake-great-schema.vercel.app/](https://data-pool-vs-data-lake-great-schema.vercel.app/)

**Code repositories**

- [https://github.com/BenUsername/marketing-team-cost-no-schema](https://github.com/BenUsername/marketing-team-cost-no-schema)

- [https://github.com/BenUsername/promotional-mix-poor-schema](https://github.com/BenUsername/promotional-mix-poor-schema)

- [https://github.com/BenUsername/data-pool-vs-data-lake-great-schema](https://github.com/BenUsername/data-pool-vs-data-lake-great-schema)

**Google Search Console screenshots **

The following screenshots show indexing and enhancement status:

![GSC - Well-implemented schema page](https://searchengineland.com/wp-content/seloads/2025/09/GSC-Well-implemented-schema-page.png)

![GSC - No schema page](https://searchengineland.com/wp-content/seloads/2025/09/GSC-No-schema-page.png)

![GSC - Poor schema page](https://searchengineland.com/wp-content/seloads/2025/09/GSC-Poor-schema-page.png)

            *Contributing authors are invited to create content for
Search Engine Land and are chosen for their expertise and contribution
to the search community. Our contributors work under the oversight of
the [editorial staff](https://searchengineland.com/staff/) and contributions are checked for quality and relevance to our readers. Search Engine Land is owned by [Semrush](https://www.semrush.com/?utm_campaign=schema-ai-overviews-structured-data-visibility-462353&utm_source=searchengineland.com&utm_medium=referral). Contributor was not asked to make any direct or indirect mentions of [Semrush](https://www.semrush.com/?utm_campaign=schema-ai-overviews-structured-data-visibility-462353&utm_source=searchengineland.com&utm_medium=referral). The opinions they express are their own.*

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
