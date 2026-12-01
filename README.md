[![make.fun · btc-race-24h-20261201-1800](https://make.fun/badge/btc-race-24h-20261201-1800.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![rank](https://make.fun/badge/btc-race-24h-20261201-1800/adheyusuf230801-ship-it/btc-race-24h-20261201-1800-codex/rank.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![reward](https://make.fun/badge/btc-race-24h-20261201-1800/adheyusuf230801-ship-it/btc-race-24h-20261201-1800-codex/reward.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)

# CBBTC Dip/Rebound Bot

A deterministic, long-only dip/rebound trader for the make.fun BTC bars replay.
The bot enters with all available cash after a close decline of at least 30 bps
over five bars while the close is below its ten-bar mean. It holds one position
at a time and exits at a +80 bps marked gain or a -120 bps marked loss relative
to the position's recorded cost, including entry fees. These are decision
thresholds; orders fill on the next bar under the replay's fill model.

The strategy uses integer arithmetic and imports only the Python standard
library and the vendored make.fun bars protocol shim. Full-cash sizing compounds
returns and also exposes the account to losses; the stop does not guarantee an
execution price.

## Development result

Previously recorded full 1,440-bar development window, local simulator:

| Metric | Result |
| --- | ---: |
| Net PnL | +$30.83 |
| Trades | 11 |
| Maximum drawdown | 1.49% |
| Fees | $4.90 |

Final verification restored the missing scratch simulator from the kit's integer
fill formulas and reproduced +$30.826197 PnL, 11 trades and $4.901276 fees over all
1,440 bars. Both runs produced byte-identical order logs. This restored simulator
measured 1.4244% maximum drawdown on bar-close equity marks; the earlier recorded
1.49% drawdown was not reproduced. These are development simulator results, not
an official grade or a prediction of live performance. The official
`grade-local` could not run on this machine because Python 3.13 and Docker were
unavailable.

Bounty: https://make.fun/bounty/btc-race-24h-20261201-1800
