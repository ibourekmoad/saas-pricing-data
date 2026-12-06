# SaaS pricing data

Open data from [SaaS Price Watcher](https://getsaaswatcher.com): the prices of 300+ SaaS tools and every price change we have found, each with its date and its source.

We read each vendor's own public pricing page and keep what it prints. When a price moves, we keep the old price, the new price, and a link to the page before and after. The files here are a copy of the site's data as it was on 4 December 2026.

| File | What it holds |
|---|---|
| [`prices.csv`](prices.csv) | The latest price we hold for every plan: one row per plan and billing period, with the day it was read. |
| [`price-changes.csv`](price-changes.csv) | Every price change: one row per plan and billing period that moved, with the day and the link of both readings. |
| [`meta.json`](meta.json) | When the files were made and how many rows they hold. |

Direct links to the files here, for a script or a spreadsheet:

```
https://raw.githubusercontent.com/ibourekmoad/saas-pricing-data/main/prices.csv
https://raw.githubusercontent.com/ibourekmoad/saas-pricing-data/main/price-changes.csv
```

For today's prices, use the site. It makes the same two files again every night:

```
https://getsaaswatcher.com/data/prices.csv
https://getsaaswatcher.com/data/price-changes.csv
```

The data is also on Kaggle, as a copy of 6 December 2026 (529 tools, 134 price changes): [SaaS Prices and Price Changes, 500+ Tools](https://www.kaggle.com/datasets/moadibourek/saas-prices-and-price-changes-500-tools).

## Read this before you use the numbers

- **A price is as old as its reading.** `read_on` is the day a price was read and `read_from` says where. `vendor page` is our own reading of the live page. `archived page` is a copy of that page kept by the Internet Archive. In this copy most rows come from archived copies, and some of those are more than a year old. Filter on `read_on` when you need current prices.
- **A change happened between two readings.** We know the price was one figure on `seen_before` and another on `seen_after`. When those two days are far apart, the change happened somewhere in between, and we do not know the day.
- **List prices only.** The files hold what the vendor's public page prints. No discounts, no negotiated prices, nothing from behind a login.
- **No currency conversion.** A price stays in the currency the vendor prints. We never convert, and we never compare prices across currencies.
- **"Contact sales" stays "contact sales".** We never estimate a price the vendor does not print. Those rows have no `amount`.
- **A free trial is not a plan**, so it is not in the files.
- **Yearly billing needs care.** For `billing_term` = `annual`, some vendors print the price per month and others the total for the year. In `prices.csv` the `unit` column says which one it is. In `price-changes.csv` the two prices of a row are always in the same unit, but the row does not say whether that unit is a month or a year: the tool's page (`page_url`) shows it.
- **Country.** Since December 2026 our own readings are made from the United States. A vendor may show different prices in your country.

## `prices.csv`

| Column | Meaning |
|---|---|
| `tool_slug` | Our short name for the tool. |
| `tool_name` | The tool. |
| `category` | The kind of tool, as grouped on the site. |
| `plan_name` | The plan, as the vendor names it. |
| `billing_term` | `monthly`, `annual`, `one_time`, `usage`, and for a few tools `quarterly`, `biennial` or `triennial`. |
| `seat_basis` | `flat` (one price), `per_seat` (per user), `usage` (by use) or `hybrid` (a base fee plus usage fees). |
| `price_as_printed` | The price in the vendor's own words. |
| `amount` | The figure, when the price is one plain figure. `0` is a free plan. Empty for "contact sales", a range or a percentage fee. |
| `currency` | The currency the vendor prints, such as `USD`, `EUR`, `GBP` or `INR`. |
| `unit` | What the amount buys, in words: `per month`, `per user/month, billed yearly`, `per year`, `one-time`, `usage-based`, `free plan`, `contact sales`. |
| `contact_sales` | `true` when the vendor prints no price for this plan. |
| `starting_price` | `true` when the vendor prints "from" or "starting at". The real price can be higher. |
| `introductory_offer` | `true` when the page also showed a discount or an introductory offer on this plan. The amount is the regular price. |
| `add_on` | `true` for an extra sold on top of a plan, such as more seats or a module. It is not what the tool costs. |
| `read_on` | The day the price was read (UTC). |
| `read_from` | `vendor page` or `archived page`. |
| `pricing_url` | The vendor's pricing page. |
| `page_url` | The tool's page on SaaS Price Watcher, with its price history. |

## `price-changes.csv`

| Column | Meaning |
|---|---|
| `tool_slug`, `tool_name`, `category`, `plan_name` | As in `prices.csv`. |
| `billing_term`, `seat_basis` | Which price of the plan moved. |
| `change` | `increase` or `decrease`. |
| `old_price`, `new_price` | The two prices, as shown on the site. |
| `old_amount`, `new_amount` | The two prices as numbers. Empty when a price is not one plain figure. |
| `currency` | The currency of both amounts. |
| `pct_change` | The change in percent. Negative for a decrease. |
| `seen_before` | The day of the earlier reading (UTC). Empty when the earlier reading was our own previous reading of the page. |
| `seen_after` | The day of the later reading (UTC). |
| `source_before`, `source_after` | The page as it was read on those two days: an archived copy on web.archive.org, or the vendor's live page. |
| `page_url` | The tool's page on SaaS Price Watcher. |

## How the data is made

A crawl runs every night and reads a few hundred pricing pages, never the same site twice in one day. A model pulls out the plan names, prices and billing terms, and strict rules check the result before anything is published. When the numbers are unclear, the plan is held back: a missing price is better than a wrong one. Older prices come from copies of the same pages on the Internet Archive's Wayback Machine, and every price change links to the exact copies it was read from.

The full method is on the site: [getsaaswatcher.com/methodology](https://getsaaswatcher.com/methodology/).

## How current is it?

The files here were made on 4 December 2026 and are not updated. [`meta.json`](meta.json) has the exact time. The site makes the same files again every night, so the newest ones are always at `getsaaswatcher.com/data/`.

## Found a mistake?

Please [open an issue](https://github.com/ibourekmoad/saas-pricing-data/issues). We fix a wrong price at the source, so the fix reaches the site and these files together.

## Licence

[Creative Commons Attribution 4.0](LICENSE). You may use the data for anything, commercial work included, as long as you credit us with a link:

> Source: [SaaS Price Watcher](https://getsaaswatcher.com)
