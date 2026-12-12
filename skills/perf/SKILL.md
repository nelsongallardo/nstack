---
name: perf
description: "The user's own rules for performance work: baseline, the mantras, one change per measurement, and the seven questions before reporting any number. Load for 'slow', 'optimize', 'latency', 'N+1', benchmarks, or any before/after number."
---

# Perf

Never claim a win from reading code. Every change is tied to a measurement.

1. **Reproduce the complaint.** Name what moves the metric: data size, concurrency, cold or warm cache. Pick a workload that shows the slowness. If no workload shows it, fix the repro before optimizing anything. Write down the target and the noise floor before you run.
2. **Take a baseline before changing anything.** Capture a profile, a trace, or the query plan. Two workloads that should differ must measure differently. If they don't, change the workload or the metric. Then freeze the harness. Use the median of N runs, alternating old and new.
3. **Try the mantras in order, cheapest first.** Stop at the first one that meets the target.
   1. Don't do it. Stop work whose result nothing uses.
   2. Do it, but don't do it again (cache, memoize, dedupe the N+1).
   3. Do it less (batch, paginate, narrow the query).
   4. Do it later (defer off the critical path).
   5. Do it when they're not looking (prefetch, background).
   6. Do it concurrently.
   7. Do it cheaper (algorithm, index, micro-optimization).
4. **Make one change per measurement.** Name a mechanism in each hypothesis: "defer X off the boot path because it blocks first paint", not "try memoizing something". Keep a change only when the metric moves past the noise floor and the behavior stays the same (`verify`). Otherwise revert all of it. Never stack unmeasured changes. Make one commit per kept change.
5. **Stop when the target holds across repeated runs on the frozen harness.** Don't relax the target to meet it. At a plateau, switch to a different mantra. Revert a win that breaks behavior. Keep a simplification that holds the number.
6. **Before reporting a number, answer seven questions with evidence from a run:**
   1. What limits the number, and why isn't it double? A guess from reading the code is not a limiter.
   2. Did every side run the way production runs (same build mode, same cache state)?
   3. Does the result break a physical limit, such as disk bandwidth or core count?
   4. Did anything error, or return wrong output?
   5. Does it reproduce over alternating runs?
   6. Does it matter end to end, on the path a user waits on?
   7. Did the work happen inside the timed region?

The verdict is **faster**, **slower**, **no measurable difference**, or **inconclusive**. It is inconclusive when you can't name the limiter, or when one side ran untuned. Don't claim a ratio between unlike scenarios.

In the reply, give the baseline and the result with median, range, and run count, then the limiter, what changed and why it worked, and the best idea you'd try next.
