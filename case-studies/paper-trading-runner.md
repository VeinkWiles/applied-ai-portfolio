# paper-trading-runner

A small project with one rule I cared about: it should refuse to run if a live brokerage key ever showed up. paper-trading-runner is a standalone [Node.js](https://nodejs.org/) 24 runner for [Alpaca](https://alpaca.markets/) paper trading, which is a simulated account and not real money. It has a phone-first dashboard and optional push alerts, and I built it with agents in a short burst in mid-November 2026.

*Private prototype. Paper only; real-money trading is not built. Nothing from the repo, the paper ledger, or any host configuration is published here, and I haven't run its tests for this portfolio, so I don't quote a passing count.*

- Secrets load from an uncommitted `state/.env`, not from the repo.
- The config loader refuses live Alpaca keys, which start with `AK`. Paper keys are the only ones it will use. See the [safety note](../examples/paper-trading-key-refusal.md).
- A "going live" plan exists as a document and says plainly that real-money trading is not built.
- Behind those rails sits a paper engine, market hours, crypto plus stocks and ETFs, and a research tab that can pull news and watch public U.S. House filings and IPO filings.
- A drafted instruction file for a local-model research agent exists, but it's docs only and isn't wired in.

The process was looser than Nextimus: about 26 commits to `main` and no pull requests, so the commit messages serve as the review trail. They read like debugging notes: API 403 windows, PDF cross-reference streams, an OCR fallback for scanned filings, Telegram payload fixes. It has zero npm dependencies, and tests are plain Node `assert` files.
