# Federal Reserve H.15: release schedule does not qualify every Treasury yield row

2026-12-18, TRAME source audit. No BTC labels, forecasts, or holdout access.

- The Federal Reserve's [H.15 announcements](https://www.federalreserve.gov/feeds/H15.html) document the 16:15 business-day release schedule effective October 11, 2016, in Eastern time context. A [pre-change weekly bulletin](https://www.federalreserve.gov/Releases/H15/20160926/h15.pdf) was scheduled for 14:30 Eastern. Do not extend the post-change clock to earlier archives, treat a weekly bulletin as an intraday feed, or confuse the yield observation with the publication event.
- The same announcements say that September 17, 2018 Treasury rows were absent from the **September 18** H.15 issue and restored by the September 19 notice. This disqualifies joins that assign those rows to the missing issue. It does not show whether another channel published them sooner, their first precise release time, or exactly which maturity cells can be recovered from any particular feed.
- The January 14, 2019 closure delayed H.15 until the next business day the Board reopened. Conversely, H.15 was explicitly kept on schedule during the March 21, 2018 government-office closure. Thus blindly dropping or carrying forward every closure is not correct either.
- The Fed's [November 13, 2017 correction](https://www.federalreserve.gov/releases/h15/historical-data-correction.htm) names a dated 7-year TIPS row, January 22, 2013, originally −1.03%, corrected to −1.04% (−1 bp). That patch can affect 7y/10y slope near zero, but **does not name the real 10-year series**. Other corrected long-term real average rows are a separate series.

## Timestamp fixture and rules

With observations at exact UTC hours, on normal 16:15 Eastern days the nominal earliest grid point is 21:00 UTC in daylight time and 22:00 UTC in standard time. A hypothetical 15:30 Eastern valuation-time join would let the same row enter one origin earlier in either season. For UTC daily origins, the next midnight is after the scheduled release but does not cure dropped rows, closure delays or revisions.

Fixture: September 18, 2018 (EDT), 16:15 Eastern → 20:15 UTC → first hourly origin 21:00, structurally ineligible for the omitted prior-date Treasury rows. January 14, 2019 (EST), 16:15 Eastern → 21:15 UTC → 22:00 would be the nominal origin, **ineligible** on the announcement. March 21, 2018 (EDT) is an exception to automatic government-closure exclusion, not proof of receipt at 20:15 UTC. Reproduce timezone arithmetic using Python 3.9+ `zoneinfo.ZoneInfo("America/New_York")` on these dates. Only permit a historical observation in a channel-specific join once its issue or trusted first receipt and vintage are identified; if not, retain the previous known value, with its age, and mark availability unknown. A correction enters from its release, not its historical observation date. No observation is admitted or score computed here.

Related: [separate Treasury curve-method comparison](20261218_treasury_real_curve_construction.md). A Treasury valuation time, a scheduled Board release, and actual public receipt are three distinct clocks.
