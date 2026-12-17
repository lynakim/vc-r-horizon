# The Task Horizon for Robotic Manipulation: What the Literature Can and Can't Tell Us

*How long a task can a robot do, and how fast is that changing?*

Physical Intelligence's December 2026 paper on its new model, π1, contains two numbers that look like they should agree. Fine-tuned to put away laundry, π1 gets 61% of the way, on average, through a job that takes the robot about 26 minutes. On a broad set of tasks it was not tuned for, the same model's 50% mark is 6 minutes and 53 seconds.

Both numbers are correct, because they answer different questions. The first says how far the model gets on a long task it has been prepared for. The second says how long a task you can hand it and expect it to get halfway. Most published robot results are the first kind. If you want to know whether robots are becoming more capable in general, you need the second.

We spent this year collecting the first kind: 49 results from 39 sources, 2016 to 2026. This post explains the second kind, shows what it says so far, and then says what our collection can and can't add.

**The short version**

- On the one suite that measures it across several models, the robot task horizon went from **about 7 seconds to 6m53s in just over two years**. That is a doubling every 4.4 months, from five models, tested by the company that built them and scored on steps completed, not finished tasks.
- The longest single task any paper in our data reports at 50% or better has grown much more slowly. It reached 130 seconds in 2025, doubling about **every two years**. Treat that rate as rough: our checks run from 17 to 36 months, six of the seven task times behind it are our own estimates, and a record can only go up, so a rising line doesn't prove steady growth.
- Those two rates measure different things. Neither one corrects the other.
- Every passing result in our data longer than 130 seconds is a time limit, a robot run time, or a duration the paper doesn't define. None is the time a person needs to do the task by operating the robot, which is the clock we use throughout.
- If each mark kept its current pace on that suite, robots would get **halfway through half-hour tasks by late 2027**, but 80% of the way through them not until about 2030. That is a scenario, not a forecast.

## Why one impressive task isn't a measure of progress

Robots have been good at individual skills for years. In 2018, QT-Opt grasped objects it had never seen 96% of the time. Pick a task, collect enough demonstrations of it, and there is a good chance you can get a robot to do it well.

That makes a single task a poor ruler. A policy trained on a hundred demonstrations of one job may be useless at the job next to it, and the paper reporting it will be accurate and impressive all the same. Stack up the best result from each year and you get a history of what labs chose to train on.

A better ruler has to cover many tasks, include ones the robot wasn't prepared for, and put all of them on a common scale. METR found a good scale for language-model agents: [how long the task takes a person](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/). Duration isn't the same as difficulty. But small errors compound over a long task, and how long a robot can go before one sinks it decides how often someone has to step in.

## How to read a horizon

The method takes four steps:

1. Give one system many tasks, from seconds long to many minutes long.
2. Time a person on each task.
3. Plot how well the system does against how long the task takes the person.
4. Fit a curve and find where it crosses 50%. That duration is the **horizon**.

Here is a worked example from our own data. [BEHAVIOR Robot Suite](https://arxiv.org/abs/2503.05652) (2025) trained a two-armed mobile robot on five household jobs, ran each one 15 times, and reported how long human operators took to do the same jobs by driving the robot.

| Task | Human operator time | Robot finished the whole task | Human operators finished it |
|---|---|---|---|
| Put items onto shelves | 60 s | 14 of 15 | 89% |
| Clean the toilet | 120 s | 8 of 15 | 61% |
| Lay clothes out | 120 s | 8 of 15 | 50% |
| Take the trash outside | 130 s | 8 of 15 | 76% |
| Clean up after a party | 210 s | 6 of 15 | 68% |

![Success against task duration for BEHAVIOR Robot Suite](../figures/horizon_curve.png)
*Figure 1: Our logistic fit to the five tasks above. It crosses 50% at 2m25s. Allowing for luck in the 15 trials gives a range of 1m55s to 3m40s. A different choice of five tasks could move it further.*

The example also shows three choices that move the answer:

**What counts as success.** We counted only finished tasks. Count the share of steps completed instead, and the robot got through somewhere between 63% and 87% of even the longest job. (The researchers reset the robot after a failed step, so we can only bound it.) By that measure the curve never reaches 50% in the range tested. It's the same robot and the same trials, but the horizon goes from 2m25s to "somewhere past 3m30s."

**Which clock you use.** These times come from a person operating the robot, which is slower than using their hands. RT-1's authors timed people at 2 to 4 seconds on its short instructions. Operators driving the robot averaged 14.5 seconds in the demonstrations they released. Physical Intelligence uses operator time too, so we use it for every duration in our data, including the ones we had to estimate.

**Which tasks you include.** This robot was trained on roughly 100 to 140 demonstrations of each of these five jobs. Its horizon is a specialist's. It says nothing about a sixth job.

## What the first shared suite shows

[π1](https://www.pi.website/blog/pi1) is the first work we know of to run this measurement across several generations of robot model. Physical Intelligence generated more than 300 task prompts, set them in eight cluttered environments the models had not seen, bought new objects, and ran every model on the same tasks, with more than 300 trials each. Tasks run from 8 seconds to 32 minutes. Duration is the time an expert operator needs to do the task with the same robot. The score is the share of steps completed.

| Model | Date | 50% horizon | Successes per hour |
|---|---|---|---|
| π0 | Oct 2024 | about 7 s † | 2.1 † |
| π0.5 | Apr 2025 | 8 s | 3.3 |
| π0.6 | Nov 2025 | about 24 s † | 5.5 † |
| π0.7 | Apr 2026 | 39 s | 9.9 |
| π1 | Dec 2026 | 6m53s | 30.6 |
| *Fable 5.2 (general-purpose model driving the robot)* | | 20 s | 2.3 |
| *GPT-6.2 Astra (general-purpose model driving the robot)* | | 32 s | 4.6 |

*† The paper plots these models but doesn't print their numbers, so we measured them from its Figure 7. The same method returns all seven horizons the paper does print to within 2%.*

![Reported frontier and measured horizon over time](../figures/main_horizon_plot.png)
*Figure 2: Blue is the horizon of each Physical Intelligence model on one shared suite, scored by steps completed. Orange is the longest single task at 50% or better in our literature data, all of it whole-task success or a rate per attempt, with most durations estimated by us. Both use operator time, but they define success differently, so compare their shapes and not their heights. Our literature search ends in November 2025.*

A fit through the five released models doubles every **4.4 months**. It matches the dashed trend line in the paper's own chart, which the paper leaves unlabeled. We'd hold it loosely:

- **It leans on π1.** Leave π1 out and the doubling time is 6.6 months. With only five points, the standard 95% interval runs from about 3 to 11 months.
- **The pace isn't steady.** π0 to π0.5 barely moved. The three gaps since then imply doubling every 4.3, 7.3 and 2.4 months.
- **The first two points sit on the floor.** π0 and π0.5 come out at about 7 and 8 seconds, and the shortest task in the suite is 8 seconds. Neither horizon is well pinned down, and their error bars overlap.
- **One company built the models, wrote the suite, and ran the tests.** We know of no outside repeat. The chart has error bars (π1's runs from about 5 to 10 minutes), but the paper doesn't say what they represent.
- **Its long tasks are also its least familiar ones.** About half of the shortest quarter of tasks resemble something in the training data. Almost none of the longest half do. So the curve mixes the effect of length with the effect of novelty.

**The headline number also depends on the 50% bar.** Ask for 80% of the steps instead of half, and π1's horizon falls from 6m53s to about 24 seconds. Its lead over π0.7 shrinks from about 10 times to about 3. We read both 80% figures off the paper's fitted curves. π0.7's, at 7 seconds, is just below the shortest task tested, so treat the 3 as rough.

It is tempting to set 4.4 months beside METR's figures for language-model agents (about 6.2 months over all models, 4.2 since 2023) and say robots are keeping pace. The numbers don't support that. METR times people doing the work directly and counts only finished tasks. Physical Intelligence times people operating a robot and gives credit for partial progress. As the BEHAVIOR example showed, that second choice alone can move a horizon past the end of the chart.

## What ten years of papers can tell us

We know of no suite like this for earlier robot models, so for the years before π0 the literature is what there is. We looked for papers that would let us draw the curve ourselves. Of the six multi-task papers whose results we transcribed task by task, two work. BEHAVIOR is the better one. The other, [Implicit Behavioral Cloning](https://arxiv.org/abs/2109.00137) (2021), gives a 50% horizon of about 44 seconds. But three of its four tasks take around 20 seconds, so that answer rests almost entirely on the fourth. Of the other four, two give only time limits and one gives a duration for a single task. The last, Mobile ALOHA, has operator times for all seven of its tasks, but only one falls below 50%, and the robot tried that one five times.

It would be a mistake to join those two horizons into a trend. The robots, the tasks and the scoring are all different, which is the problem a shared suite solves.

What the literature does support is a simpler record: **the longest single task any paper reports at 50% or better.** We call it the *reported frontier*. It describes what has been published. It is not the horizon of any robot, because each point is a different machine on a task its authors picked.

To qualify, a result needs a real robot running on its own, at least 10 trials, a documented test, and a duration in operator time. Seven results set or tied the record:

| Date | System | Task | Operator time | Success |
|---|---|---|---|---|
| Mar 2016 | Levine et al. | Grasp an unseen object | 7 s (est.) | 80% |
| Mar 2017 | Dex-Net 2.0 | Grasp awkward known objects | 7 s (est.) | 93% |
| Jun 2018 | QT-Opt | Grasp unseen objects | 7 s (est.) | 96% |
| Jul 2018 | Dactyl | Rotate a block in hand | 45 s (est.) ᵃ | 100% |
| Oct 2019 | Form2Fit | Assemble a four-part kit | 60 s (est.) | 76% ᵇ |
| Dec 2022 | RT-1 with SayCan | Multi-step kitchen requests | 85 s (est.) ᶜ | 67% |
| Mar 2025 | BEHAVIOR Robot Suite | Take the trash outside | 130 s | 53% |

*(est.) = our estimate; the paper gives no operator time. ᵃ We found no operator data for this robot hand. On three later systems, expert operators took 30 to 60 seconds to turn an object in a robot's fingers. ᵇ Our calculation: we multiplied the success rates of the four parts, because the paper doesn't print a rate for the whole kit. ᶜ See below.*

**How we estimated.** We looked up how long operators take on similar tasks and built each estimate from those. Picking up one object takes about 7 seconds, the average of three public datasets. Picking one up and placing it takes about 15, the average of four. Every estimate has a low and a high end, taken from the spread between sources. The measurements are in `data/operator_times.csv`.

The record doubles every **24 months**, fitted through seven points. The fit looks respectable (R² 0.74), but that isn't evidence of steady growth. A record can only go up, so almost any list of results gives a rising line. We shuffled the dates at random 3,000 times, and of the orders that gave at least four record points, 70% fit as well as the real one or better.

These are the checks we ran on the 24 months:

| If we… | Doubling time |
|---|---|
| Drop any one point | 20 to 26 months |
| Count only results that beat the record, not ties | 29 |
| Put all our estimates at their low end | 24 |
| Put all our estimates at their high end | 28 |
| Pick each estimate at random within its range | 22 to 36 (95% of draws) |
| Use only measured operator times (four points) | 17 |
| Raise the bar to 70% or 80% success | 34 to 36 |
| Leave out the one rate we calculated | 24 |

"About every two years" is a fair summary of the central figure, but the checks run from 17 to 36 months, and six of the seven durations are our own estimates.

**One estimate matters more than the others.** RT-1's kitchen requests, such as "bring me two sodas," come with no duration. The paper says a request averages 9.6 steps, and its example repeats four of them for each object: find it, pick it up, bring it, put it down. That makes about 2.4 objects per request. Allow 15 seconds to pick and place each one, plus two drives of about 10 seconds (our guess), and a request takes 85 seconds. Anything from 40 to 120 is plausible, and across that range the doubling time only moves between 27 and 23 months.

It could also be longer. If every step took as long as RT-1's average demonstration, 14.5 seconds, a request would take 139. That would beat BEHAVIOR's 130, leave 2025 without a new record, and cut the doubling time to 17 months. Timing an operator on those 15 requests would settle it.

The record isn't a smooth climb. In our data it jumps from single grasps to turning a block in hand in 2018 and a four-part kit in 2019. It has moved only twice since, in late 2022 and in March 2025. Both of those robots learned from human demonstrations.

### Where the five-minute results went

You may have expected longer tasks in that table. Laundry alone offers 5 minutes for π0 in 2024, more than 8 for π\*0.6 in 2025, and 26 for π1 this month. Those are real results, but none of the durations is operator time.

| Result | Duration | What the duration is |
|---|---|---|
| ALOHA Unleashed, hanging a shirt | 120 s | Time limit |
| π\*0.6, one shirt; espresso | 200 s | Time limit |
| π0.5, household cleanup | 2 to 5 min | Not stated |
| π0, laundry | 5 min | Time limit |
| π\*0.6, mixed laundry | 8m20s | Time limit |
| π1, laundry | about 26 min | Robot run time |

A time limit tells you when the researchers would have stopped the robot. It can be far from how long the job takes. ALOHA Unleashed allowed 80 seconds for its easier shirt task, and a typical human operator did it in about 29.

![Reported frontier with and without non-human clocks](../figures/frontier_by_clock.png)
*Figure 3: The reported frontier in operator time only (orange), and the same rule with time limits, robot run times and undefined durations let in (green).*

Mixing the clocks makes the record look 12 times longer: 26 minutes instead of 130 seconds. It also makes growth look faster, doubling every 18 months instead of 24. Anyone charting robot progress from headline durations will run into this. We did, in an earlier version of this analysis.

## One model, two rulers

π0.5 and π1 have now been measured both ways:

| Model | Tasks its own paper featured | Shared suite of unfamiliar tasks |
|---|---|---|
| π0.5 | 2 to 5 minutes (clock not stated) | 8 seconds |
| π1 | about 26 minutes of robot time | 6m53s of human operator time |

The clocks differ, so these aren't exact ratios. For π0.5, though, the gap is at least 15-fold, which is too large for the clock alone to be a likely explanation. Anyone who read "household tasks of several minutes" in 2025 as a statement about typical unfamiliar chores would have been badly wrong.

Both rulers are useful. If you're buying a robot to fold towels all day, the first is the one you care about, along with speed and how often it fails. Progress there is large too:

| Fine-tuned task (median robot time) | π0.7 | π1 |
|---|---|---|
| Packing kits (6 min) | 55% | 92% |
| Putting away groceries (20 min) | 44% | 76% |
| Washing dishes (22 min) | 21% | 77% |
| Building a wire harness (23 min) | 22% | 52% |
| Putting away laundry (26 min) | 39% | 61% |

*Average share of the task completed, 9 to 21 trials per cell, from the π1 paper. Times are from π1's successful or nearly successful runs.*

The second ruler tells you whether the next job will need another round of data collection. Claims about general-purpose robots depend on it, and before this month we knew of no one who had published it.

## Limits of this analysis

The first two limit what this post can claim at all. The rest limit how precise it is.

1. **We don't have the number most people want.** That number is how long a task a robot can *finish*, reliably, measured on a human clock. π1's suite comes closest, but it scores the share of steps completed, and the company that built the models also wrote the tasks and ran the tests. Our literature record counts finished tasks, but only one hand-picked task per paper. We know of no finished-task horizon measured across several generations of robot model. Our [sweep of 305 benchmark families](../v2/landscape/landscape_synthesis.md), which closed in September, before π1, found none with the data to calculate one.
2. **The record's growth rate is weak evidence.** As shown above, most random date orders fit as well as the real one, and the rate runs from 17 to 36 months depending on the success bar and the task times. Later papers do tend to report longer tasks, so something is rising. We can't say how fast.
3. **Most of the record's times are our estimates.** Six of the seven are. We built them from measured operator times on similar tasks, but for the same kind of task those sources disagree by about a factor of three. Our range is 40 to 120 seconds for RT-1's kitchen requests and 26 to 83 for Form2Fit's kit. Across all 49 rows, 21 use our estimate, 13 use a measured operator time, and 15 have no operator time and stay off the record.
4. **Two of the passes are thin.** The current record, 130 seconds, rests on 8 successes in 15 tries. With so few tries, the robot's true success rate could be anywhere from 30% to 75%. RT-1's 10 in 15 could be 42% to 85%.
5. **We have probably missed papers, and failures rarely get published.** Our search was targeted, not exhaustive. We didn't record our search terms or how many papers we screened, and the search stops in November 2025. One missed paper can matter: a single 30-second result from 2016 would move the rate from 24 months to 34.
6. **No person has checked the data.** We ran no robots, so every result here is copied from someone else's paper, and Claude did the checking. Of the 47 rows in our June version, it changed a success rate, trial count or duration in 24 and removed 2. Five rates still can't be confirmed from the papers' text. The dataset marks them, and none is in the record table above.
7. **A horizon isn't difficulty or usefulness.** In π1's suite the long tasks are also the unfamiliar ones, so length and novelty can't be separated. Getting halfway through a seven-minute task is not seven minutes of dependable work. And duration says nothing about speed, safety, or how a robot recovers from its own mistakes.

## Next steps

Each of these answers a limit above. The first should happen before anyone cites our numbers. The second matters most.

1. **Have a person check the record.** Someone re-reads the sources for the seven record results and the five unconfirmed rates. *(Limit 6)*
2. **Get finished-task scores for the π1 trials.** Those trials were scored by the share of steps completed, so whether each one finished should already be known. We'd like Physical Intelligence to publish that for each task. It would give the first finished-task horizon we know of across several robot models, without running a robot again. *(Limit 1)*
3. **Replace our estimates with measured times.** Use the authors' own operator recordings where they exist, and time an operator on a similar robot where they don't. RT-1's kitchen requests come first, because that one estimate matters more than the others. *(Limit 3)*
4. **Redo the search with the rules written first.** Fix the search terms and inclusion rules in advance, count everything screened, record the failures we find, and run it through 2026. Carry the uncertainty from small trial counts into the result. *(Limits 4 and 5)*
5. **Then decide whether the growth rate survives.** If it still moves this much after steps 3 and 4, the record should be published as a list of results with no rate attached. *(Limit 2)*

None of this changes the fact that one company is grading its own models. That takes someone outside it, which is part of what the next section asks for.

## On the future of robot eval

There's a feedback loop between what a field benchmarks and what it builds. Coding and math became the first capabilities where language models reached frontier-human level in part because they were the capabilities with sharp benchmarks: HumanEval, SWE-bench, MATH, AIME. The benchmarks reflected real demand, but they also pulled the field toward those capabilities and away from ones that weren't measured as cleanly.

Robotics still has no benchmark that the leading labs race each other on. π1's suite is the closest thing yet to a template, and it shows the measurement can be done: more than 10,000 episodes and 600 hours in total. But it is one company's exam, graded at home. Four things would make it the field's.

**Report five things in every paper.** They cost little, and any lab could start with its next one:

1. How long each task takes a person, and whether that person used their hands or operated the robot.
2. Whole-task completion *and* the share of steps completed.
3. Which test tasks resemble the training data and which don't.
4. Results for every task, including the ones that failed, with trial counts.
5. Tasks chosen to span durations on purpose, from seconds to tens of minutes.

With those, anyone could draw Figure 1 for any robot.

**Test physical intuition.** We'd like the shared suite to be built from things any reasonably coordinated person can do without practice. Pour water into a cup. Stack mismatched objects without them tipping. Pick up something soft without crushing it. Hand a tool to a person and get one back. The closest analog for language models is ARC-AGI: easy for people, resistant to memorization, general enough that solving it means something. It would also make the gap legible to people outside robotics. "The best robot can't reliably pour water" lands in a way that a benchmark score doesn't.

**Keep generalists and specialists apart.** For a factory line, extreme reliability on a narrow task is the right goal, and a benchmark that only rewarded breadth would call that a failure. A serious evaluation reports both rulers and never averages them.

**Have someone else hold the ruler.** Real-world trials are slow, hardware differs between labs, and no lab is neutral about its own model. That points to an independent institution with a robot fleet, human baselines, and a standing invitation to submit policies. We'd guess it costs $5–20 million a year. METR exists because someone funded METR. Several groups have pieces of this: [ManipulationNet](https://manipulation-net.org/) is building standard hardware kits and tasks, [AutoEval](https://arxiv.org/abs/2503.24278) runs real-robot tests around the clock without an operator, and [RoboArena](https://arxiv.org/abs/2506.18123) ranks policies by blind comparison across labs. None that we know of measures a horizon.

Even a good horizon benchmark would miss much of what makes a robot useful in someone's home: asking the right question when the laundry includes something delicate, recovering without a human reset, working alongside a person. Those need their own tests.

If you're a researcher with a multi-lab proposal, a foundation or agency interested in tracking robot capability, or a lab willing to have its models tested by someone else, we'd like to hear from you. The first version doesn't have to be perfect. It has to exist.

## If the trend holds

Five models from one company can't carry a forecast. They can carry a conditional: if the pace holds, what would follow? We project two years ahead, because the record itself is only 25 months long. Where a date below falls later than that, read it as "not soon."

Each row starts from π1's 6m53s and changes only the doubling time.

| If the horizon doubles every… | Where that pace comes from | Dec 2027 | Dec 2028 | Passes 32 minutes |
|---|---|---|---|---|
| 4.4 months | All five models | 45 min | 5 hours | Oct 2027 |
| 6.6 months | The same models without π1 | 24 min | 1h26m | Mar 2028 |
| 10.7 months | Slow end of the 95% interval | 15 min | 33 min | Dec 2028 |
| About 2 years | The pace of the published record | 10 min | 14 min | 2031 |

![Two-year projection of the 50% and 80% marks](../figures/horizon_projection.png)
*Figure 4: The horizon at 50% of steps (blue) and at 80% (pink), with each projected two years. The 80% values are read off the π1 paper's fitted curves. Before π1 they all fall below the shortest task tested, so that line is the less certain of the two.*

The last row borrows the pace of the published record. That record measures something else, and we've said its growth rate is weak evidence, so read the row as a slow case and not as an estimate.

The rows are scenarios, and we can't attach odds to them. A standard 95% prediction interval for December 2027 runs from about 1 minute to 9 hours, which rules out almost nothing. The same fit made in April, before π1, would have predicted 87 seconds for today. The answer was 413. π1 also sits above its own trend line: start from the line instead, and the dates in the top row slip by about three and a half months.

With that said, five things follow if robots stay anywhere near the faster rows.

**Robots get halfway through long jobs years before they get most of the way.** At the five-model pace, the 50% mark passes half an hour in late 2027. That is the length of a real chore: the suite includes a 21-minute job of serving and clearing a dish for two. The 80% mark has been doubling more slowly, about every 6.7 months, and stands at 24 seconds. Two years out it reaches about 5 minutes. It wouldn't pass half an hour until 2030. In between is a robot that gets partway through many unfamiliar chores and still needs someone nearby to finish them.

**For most paid work, the slower line is the one that matters.** The suite doesn't count repetition: folding 100 shirts is scored as folding one. So an hour-long horizon means an hour of work that keeps changing, and much physical work isn't like that. It is a short task done hundreds of times, where what counts is how rarely the robot fails. There π1 still has a way to go. On its fitted curve, even 8-second tasks come out at 87% of steps.

**Fine-tuning stays the way to get dependable work.** Fine-tuned π1 averages 92% on a kitting job that takes the robot about 6 minutes. On unfamiliar tasks of 3 to 6 minutes, its curve gives 52 to 60%. The clocks differ, but the pattern suggests that the first useful robots will be sold one job at a time. What a rising horizon should change is the cost of adding the next job, because the model starts closer to done. We'd expect that to weaken the advantage of owning demonstrations for any single task. That is our inference, and we know of no published number that would test it: how many demonstrations each model generation needs to learn a new job.

**The suite runs out before the trend does.** Its longest task is 32 minutes. In three of our four rows the horizon passes that by the end of 2028, and in the fastest it happens in October 2027. After that the suite can't measure a horizon, only report that it is "more than 32 minutes." A replacement needs tasks that last hours, and those are expensive: at the same number of trials, tasks ten times longer take roughly ten times the robot hours, and this suite already took more than 600 across all its models.

**One more year will tell us a lot.** By December 2027 the rows are already far apart: 45 minutes, 24, 15 or 10. If the next models land near 10 to 15 minutes, π1 was a one-time jump. If they land near 45, the 4.4-month pace has held for another year and is no longer one model's doing.

Our own planning number for the end of 2027 is 25 to 45 minutes at the 50% mark, and only a minute or two at 80%. That is a judgment. It assumes the pace of the last two years survives, and three things could break it: robot data is slow to collect, the longest tasks are also the least familiar ones, and errors add up as tasks grow. π1's authors name three things that multi-hour work will depend on: learning from deployment, better long-term memory, and recovery from mistakes.

## What to watch

The projections above are conditional, and the next few results will show which row we're in. Three would change our minds about how fast this is moving:

- **An outside group reproduces π1's horizon**, or fails to.
- **A second lab's robot models are run on the same suite.** That would begin to turn one company's trend into a field's.
- **The horizon for finished tasks is published next to the one for partial progress.** It is the fairer comparison with METR's number, and the one a customer would ask for.

## Data and code

Everything is in this repository:

- `data/manipulation_horizons.csv`: 49 results, each with its source, what its duration measures, and whether the paper's text confirms its rate
- `data/physical_task_horizons.csv`: the horizons published with π1
- `data/operator_times.csv`: the measured operator times our estimates are built from
- `data/per_task_evaluations.csv`: task-by-task results for six multi-task papers
- `data/analysis_results.json`: the calculated numbers in this post, except the projections
- `data/projection_results.json`: the numbers in "If the trend holds"
- `scripts/`: `rebuild_dataset.py`, `analyze.py`, `plot_horizons.py`, `project_horizons.py`, and the shared definitions in `horizon_core.py`
- `inclusion_criteria.md` and `research_log.md`: the rules, and the record of changes to them

An earlier version of this analysis reported a 15.2-month doubling time and a 12-minute frontier. Six of its eleven frontier points either broke our own rules or used a time limit or undefined duration. The research log lists each one.

If you know of a result we missed, or have measured operator times for a task we estimated, please open an issue or a pull request.

---

*The horizon method comes from [METR](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), and its physical version from [Physical Intelligence](https://www.pi.website/download/pi1.pdf). METR's [cross-domain comparison](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) and Epoch AI's [survey of robot capabilities](https://epoch.ai/blog/where-autonomy-works-evaluating-robot-capabilities-in-2026) also shaped this work. We thank the researchers whose published evaluations made it possible.*
