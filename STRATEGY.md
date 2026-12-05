# Strategy

The bot follows a fixed rotation timetable across ETH, SOL, and RAY instead
of reacting to candle values.

- Each asset has its own step counter, starting at 0 on its first candle, so
  interleaved streams for different assets never disturb one another.
- Scheduled steps open a position (usually 100%) and later scheduled steps
  close it (100%); every other step is a hold.
- One entry is staged as 80% followed by 20% on the next step.
- The last scheduled action closes the small residual position left near the
  end of the timetable, so nothing is left open.
- The schedule is constant and the bot uses no external data, randomness, or
  clock, so the same candle stream always produces the same actions.
