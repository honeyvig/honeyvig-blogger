# Pinterest Ads cost data comes to Google Analytics

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2025-12-31T01:55:00.000-08:00
- **Last updated:** 2025-12-31T01:55:48.774-08:00
- **Labels:** Business SEO
- **Original article:** [https://honeyvig.blogspot.com/2025/12/pinterest-ads-cost-data-comes-to-google.html](https://honeyvig.blogspot.com/2025/12/pinterest-ads-cost-data-comes-to-google.html)
- **Blogger post ID:** `6409915506368307495`

---

## As you import
Pinterest Ads cost data into Google Analytics, beware of setup mistakes
that can cause duplicate spend or flawed reports.

You can now pull [Pinterest cost](https://www.google.com/search?ved=1t:260882&q=Pinterest+cost&bbid=9165069509664255576&bpid=6409915506368307495), [click](https://www.google.com/search?ved=1t:260882&q=click+advertising+metric&bbid=9165069509664255576&bpid=6409915506368307495), and [impression data](https://www.google.com/search?ved=1t:260882&q=impression+data+advertising+metric&bbid=9165069509664255576&bpid=6409915506368307495) directly into [Google Analytics](https://www.google.com/search?ved=1t:260882&q=Google+Analytics&bbid=9165069509664255576&bpid=6409915506368307495) via [Pinterest Ads Data Import](https://www.google.com/search?ved=1t:260882&q=Pinterest+Ads+Data+Import&bbid=9165069509664255576&bpid=6409915506368307495).

**Why we care.** Bringing [Pinterest Ads data](https://www.google.com/search?ved=1t:260882&q=Pinterest+Ads&bbid=9165069509664255576&bpid=6409915506368307495) into
Analytics gives advertisers a unified view of performance across
channels. But mismanaging imports can lead to duplicate or inaccurate
reporting.

**How it works**. When you set up a Pinterest Ads Data
Import, Google Analytics attempts to pull up to 24 months of historical
campaign data. If the [Pinterest API](https://www.google.com/search?ved=1t:260882&q=Pinterest+API&bbid=9165069509664255576&bpid=6409915506368307495) doesn’t support that full range,
Analytics will extract as much as possible.

- If you have previously uploaded [Pinterest cost data](https://www.google.com/search?ved=1t:260882&q=Pinterest+cost+data&bbid=9165069509664255576&bpid=6409915506368307495) manually, you’ll
 need to delete those datasets first — otherwise, you risk
[double-counting](https://www.google.com/search?ved=1t:260882&q=double+counting+statistics&bbid=9165069509664255576&bpid=6409915506368307495) spend because Analytics won’t deduplicate the two
sources.

**Setup checklist:**

- Create both a [Pinterest business and ad account](https://www.google.com/search?ved=1t:260882&q=Pinterest+business+account+vs+ad+account&bbid=9165069509664255576&bpid=6409915506368307495).

- Have at least [Editor-level access](https://www.google.com/search?ved=1t:260882&q=Google+Analytics+Editor-level+access&bbid=9165069509664255576&bpid=6409915506368307495) in your [Google Analytics property](https://www.google.com/search?ved=1t:260882&q=Google+Analytics+property&bbid=9165069509664255576&bpid=6409915506368307495).

- Ensure your [Pinterest ad URLs](https://www.google.com/search?ved=1t:260882&q=Pinterest+ad+URLs&bbid=9165069509664255576&bpid=6409915506368307495) include:

- `[utm_source](https://www.google.com/search?ved=1t:260882&q=utm_source+definition&bbid=9165069509664255576&bpid=6409915506368307495)` (required)

- `[utm_medium](https://www.google.com/search?ved=1t:260882&q=utm_medium+definition&bbid=9165069509664255576&bpid=6409915506368307495)` (required)

- `[utm_campaign](https://www.google.com/search?ved=1t:260882&q=utm_campaign+definition&bbid=9165069509664255576&bpid=6409915506368307495)` (optional, recommended)

- `[utm_id](https://www.google.com/search?ved=1t:260882&q=utm_id+definition&bbid=9165069509664255576&bpid=6409915506368307495)` (optional, recommended)

- Make sure all [paid Pinterest traffic](https://www.google.com/search?ved=1t:260882&q=paid+Pinterest+traffic&bbid=9165069509664255576&bpid=6409915506368307495) uses consistent utm_source and utm_medium values (e.g., `utm_source=Pinterest`, `utm_medium=paid`).

**Import process:**

- **Create a new data source** → *Admin > Data import > Cost data > Pinterest*.

- **Connect Pinterest** → Sign in with Pinterest Ads credentials.

- **Configure data** → Select the ad account and align source/medium values with your [UTMs](https://www.google.com/search?ved=1t:260882&q=UTM+parameters&bbid=9165069509664255576&bpid=6409915506368307495).

- **Review & import** → Confirm fields, filters, and schedule. Imports complete in ~30 minutes, with data available in up to 24 hours.

**Important caveats**. Once created, connectors can’t be
 edited. To change ad account, source, or medium, you’ll need to delete
and recreate the connector.

- Imported data will automatically map fields, but review carefully before finalizing.

**The help doc**. [Import cost data from Pinterest Ads](https://support.google.com/analytics/answer/16537263?sjid=2265030570079977874-EU)

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
