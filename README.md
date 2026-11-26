# THE WORLD IN ONE PAGE — 25 November 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![make.fun rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b138-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![make.fun reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b138-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A dense 1024x1024 front page summing up **Wednesday, 25 November 2026** in **50 stories** — 3 heroes, 12 cards, 35 ALSO items. Every story is an event of 25 November 2026, all text is in English, and every hero, card and ALSO item carries a certainty letter: **C** = confirmed by officials or primary sources, **R** = reported but not yet confirmed, **CL** = claim by one side only.

## Heroes

- **TRUMP SLAPS NEW TARIFFS ON 14 PARTNERS** — 20% on China (up to 40% if the truce lapses), EU capped at 15%, Vietnam 20%, India 17%, SE Asia 18%.
- **KOSPI CRASHES 6.16% IN AI-CHIP SELLOFF** — index ends 4,697.51, down 308.52; Samsung −9.9%, SK Hynix −11.1%; sidecar halts trading at 09:08.
- **FIRST FOREIGN ASTRONAUT ON TIANGONG** — Shenzhou-24 lifts off 08:18 Beijing; Pakistani pilot Muhammad Zeeshan Ali, 40, docks 3.5 hours later.

## Cards (12)

Gaza (Col. Mohammad Abuelouf, 47, killed with his wife and 2 daughters in Shati), Cairo fuel-tanker blast (31 dead), Cartagena supermarket siege (76 hostages freed), Bogor flooded gold mine (9 dead, 17 trapped), Australia–Solomon Islands security treaty ($740m), Iowa Army detonation of 9,500 lbs of lead azide, Abrego Garcia landing in Madrid, the Macy's Thanksgiving Day Parade postponed for the first time in 100 years, US Q3 GDP revised up to 4.3%, the Asia sell-off (Taiex −4.8%, Nikkei −2.8%), the 10% tariff on Brazilian Embraer jets, and the S&P 500 slipping 0.25%.

## Date check

The yellow DATE CHECK box at the top lists exactly what is **left out** because it is not a 25 November event: Huawei verdict 24 Nov, PIF Tower strike 24 Nov, Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov.

## How it is built

- `gen.py` renders `entry.png` (1024x1024, under 1 MiB) at build time: masthead, DATE CHECK, three hero panels with vector mini-scenes and large number badges, a 4x3 grid of cards with 45 px mini-scenes, a 5x7 ALSO strip, and a sources footer.
- `main.py` is standard-library only: it copies `entry.png` into `MAKEFUN_OUTPUT_DIR` (default `out`), verifies the copy by SHA-256, and checks the PNG magic bytes and dimensions. It needs no third-party package and no network access.

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au, DFAT, WSJ, Le Monde, Al Jazeera.
