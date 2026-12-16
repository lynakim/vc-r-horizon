# The Task Horizon for Robotic Manipulation: What the Literature Can and Can't Tell Us

*How long a task can a robot do, and how fast is that changing?*

Physical Intelligence's December 2026 paper on its new model, π1, contains two numbers that look like they should agree. Fine-tuned to put away laundry, π1 gets 61% of the way, on average, through a job that takes the robot about 26 minutes. On a broad set of tasks it was not tuned for, the same model's 50% mark is 6 minutes and 53 seconds.

Both numbers are correct, because they answer different questions. The first says how far the model gets on a long task it has been prepared for. The second says how long a task you can hand it and expect it to get halfway. Most published robot results are the first kind. If you want to know whether robots are becoming more capable in general, you need the second.

We spent this year collecting the first kind: 49 results from 39 sources, 2016 to 2026. This post explains the second kind, shows what it says so far, and then says what our collection can and can't add.

**The short version**

- On the one suite that measures it across several models, the robot task horizon went from **8 seconds to 6m53s in 20 months**. That is a doubling every 3.6 months, from three models, tested by the company that built them.
- The longest single task any paper in our data reports at 50% or better has grown much more slowly. It doubled about **every two years** (17 to 26 months, depending on the checks) and reached 130 seconds in 2025.
- Those two rates measure different things. Neither one corrects the other.
- Every passing result in our data longer than 130 seconds is a time limit, a robot run time, or a duration the paper doesn't define. None is stated in human time.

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

**Which clock you use.** These times come from a person operating the robot, which is generally slower than a person using their hands.

**Which tasks you include.** This robot was trained on roughly 100 to 140 demonstrations of each of these five jobs. Its horizon is a specialist's. It says nothing about a sixth job.

## What the first shared suite shows

[π1](https://www.pi.website/blog/pi1) is the first work we know of to run this measurement across several generations of robot model. Physical Intelligence generated more than 300 task prompts, set them in eight cluttered environments the models had not seen, bought new objects, and ran every model on the same tasks, with more than 300 trials each. Tasks run from 8 seconds to 32 minutes. Duration is the time an expert operator needs to do the task with the same robot. The score is the share of steps completed.

| Model | Date | 50% horizon | Successes per hour |
|---|---|---|---|
| π0.5 | Apr 2025 | 8 s | 3.3 |
| π0.7 | Apr 2026 | 39 s | 9.9 |
| π1 | Dec 2026 | 6m53s | 30.6 |
| *Fable 5.2 (general-purpose model driving the robot)* | | 20 s | 2.3 |
| *GPT-6.2 Astra (general-purpose model driving the robot)* | | 32 s | 4.6 |

![Reported frontier and measured horizon over time](../figures/main_horizon_plot.png)
*Figure 2: Blue is the horizon of each Physical Intelligence model on one shared suite, scored by steps completed. Orange is the longest single task at 50% or better in our literature data, all of it whole-task success or a rate per attempt, with most durations estimated by us. They share an axis but not a definition, so compare their shapes and not their heights. Our literature search ends in November 2025.*

The fit through the three robot models doubles every 3.6 months. We'd hold that loosely:

- **It rests on three points.** The standard 95% interval on the growth rate is wide enough to include zero. The order of the models is clear, but the speed isn't.
- **The pace isn't steady.** The first gap implies doubling every 5.2 months, the second every 2.4.
- **The starting point sits on the floor.** π0.5's 8 seconds is also the length of the shortest task in the suite, so its true horizon is poorly pinned down.
- **One company built the models, wrote the suite, and ran the tests.** We know of no outside repeat. The paper doesn't give intervals or say what kind of curve it fitted.
- **Its long tasks are also its least familiar ones.** About half of the shortest quarter of tasks resemble something in the training data. Almost none of the longest half do. So the curve mixes the effect of length with the effect of novelty.

It is tempting to set 3.6 months beside METR's figures for language-model agents (about 6.2 months over all models, 4.2 since 2023) and say robots are catching up. The numbers don't support that. METR times people doing the work directly and counts only finished tasks. Physical Intelligence times people operating a robot and gives credit for partial progress. As the BEHAVIOR example showed, that second choice alone can move a horizon past the end of the chart.

## What ten years of papers can tell us

We know of no suite like this for earlier robot models, so for the years before 2025 the literature is what there is. We looked for papers that would let us draw the curve ourselves. Of the six multi-task papers whose results we transcribed task by task, two work. BEHAVIOR is the better one. The other, [Implicit Behavioral Cloning](https://arxiv.org/abs/2109.00137) (2021), gives a 50% horizon of about 44 seconds. But three of its four tasks take around 20 seconds, so that answer rests almost entirely on the fourth. The remaining four papers give time limits instead of human times, or human times for two tasks at most.

It would be a mistake to join those two horizons into a trend. The robots, the tasks and the scoring are all different, which is the problem a shared suite solves.

What the literature does support is a simpler record: **the longest single task any paper reports at 50% or better.** We call it the *reported frontier*. It describes what has been published. It is not the horizon of any robot, because each point is a different machine on a task its authors picked.

To qualify, a result needs a real robot running on its own, at least 10 trials, a documented test, and a duration in human time. Ten results set or tied the record:

| Date | System | Task | Human time | Success |
|---|---|---|---|---|
| Mar 2016 | Levine et al. | Grasp an unseen object | 4 s (est.) | 80% |
| Mar 2017 | Dex-Net 2.0 | Grasp awkward known objects | 4 s (est.) | 93% |
| Jun 2018 | QT-Opt | Grasp unseen objects | 4 s (est.) | 96% |
| Jul 2018 | Dactyl | Rotate a block in hand | 10 s (est.) | 100% |
| Oct 2019 | Form2Fit | Assemble a four-part kit | 30 s (est.) | 76% ᵃ |
| Dec 2022 | RT-1 with SayCan | Multi-step kitchen requests | 30 s (est.) ᵇ | 67% |
| May 2023 | FurnitureBench | Attach one leg to a table top | 37 s ᶜ | at least 60% ᵃ |
| Jan 2024 | Mobile ALOHA | Call and enter an elevator | 45 s (est.) | 95% |
| Feb 2024 | UMI | Wash a dish, seven steps | 60 s (est.) | 70% |
| Mar 2025 | BEHAVIOR Robot Suite | Take the trash outside | 130 s | 53% |

*(est.) = our estimate; the paper gives no human time. ᵃ Our calculation from numbers in the paper, which doesn't print this rate. For Form2Fit we multiplied the success rates of the four parts. For FurnitureBench we worked back from the average number of steps completed. ᵇ See below. ᶜ From the length of the human demonstrations at the stated 10 steps per second. Another column in the same table implies about 75 s.*

The record doubles every **23 months** (R² 0.89, ten points). These are the checks we ran on it:

| If we… | Doubling time |
|---|---|
| Drop any one point | 22 to 25 months |
| Count only results that beat the record, not ties | 26 |
| Double all our time estimates | 25 |
| Halve all our time estimates | 17 |
| Raise the bar to 70% or 80% success | 25 to 26 |
| Leave out the two rates we calculated | 22 |
| Use FurnitureBench's other implied time, 75 s | 21 |

"About every two years" is a fair summary, as long as you remember that eight of the ten durations are our own estimates.

**One estimate matters more than the others.** RT-1's kitchen requests, such as "bring me two sodas," come with no duration. The paper does say that people did its single-step instructions in 2 to 4 seconds, that each step of a kitchen request is about the same size, and that a request averages 9.6 steps. That works out to 19 to 38 seconds, so we use 30. Our own earlier guess for these tasks was 90. Put 90 back and the doubling time drops to 18.5 months. A stopwatch and a kitchen would settle it.

The record isn't a smooth climb. In our data it goes from single grasps to short tabletop assembly by 2019, then sits at about half a minute for more than three years. It starts moving again in 2023, and every record since then comes from a policy trained on human demonstrations.

### Where the five-minute results went

You may have expected longer tasks in that table. Laundry alone offers 5 minutes for π0 in 2024, more than 8 for π\*0.6 in 2025, and 26 for π1 this month. Those are real results, but none of the durations is human time.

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
*Figure 3: The reported frontier in human time only (orange), and the same rule with time limits, robot run times and undefined durations let in (green).*

Mixing the clocks makes the record look 12 times longer: 26 minutes instead of 130 seconds. It also makes growth look faster, doubling every 17 months instead of 23. Anyone charting robot progress from headline durations will run into this. We did, in an earlier version of this analysis.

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

1. **We ran no robots.** Every result here is someone else's, re-read and re-sorted by us.
2. **Papers report what worked.** Failed attempts at long tasks rarely get published, so the reported frontier is flattered.
3. **Our human times are mostly estimates.** Of the 49 rows, 23 use our own estimate and 12 use a time the authors measured on people. The other 14 have no confirmed human time and stay off the frontier. On a kitchen task, two careful people could easily differ by a factor of two.
4. **An AI model did the checking.** This month Claude re-read every source against our records. No person has repeated that work. It was needed: of the 47 rows in our June version, it changed a success rate, trial count or duration in 24 and removed 2. Five rates still can't be confirmed from the text, mostly because they appear only in a chart. The dataset marks them, and none is in the record table above.
5. **We have probably missed papers.** Our search was targeted, not exhaustive. We started from well-known systems, then looked for specific gaps, and we didn't record our search terms or how many papers we screened. A longer result in human time may exist in any year, and finding one could move the 23-month figure. 2026 is especially thin: the search stops in November 2025, and the only later entries are π1 and a 2026 update to an older paper.
6. **A horizon isn't usefulness.** Getting halfway on a seven-minute task is not seven minutes of dependable work. Duration also says nothing about speed, safety, or how a robot recovers from its own mistakes.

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

## What to watch

We aren't going to extrapolate either line. Three points can't carry a forecast, and the other ten aren't measuring a robot. Three things would change our minds about how fast this is moving:

- **An outside group reproduces π1's horizon**, or fails to.
- **A second lab's robot models are run on the same suite.** That would begin to turn one company's trend into a field's.
- **The horizon for finished tasks is published next to the one for partial progress.** It is the fairer comparison with METR's number, and the one a customer would ask for.

## Data and code

Everything is in this repository:

- `data/manipulation_horizons.csv`: 49 results, each with its source, what its duration measures, and whether the paper's text confirms its rate
- `data/physical_task_horizons.csv`: the horizons published with π1
- `data/per_task_evaluations.csv`: task-by-task results for six multi-task papers
- `data/analysis_results.json`: the calculated numbers in this post
- `scripts/`: `rebuild_dataset.py`, `analyze.py`, `plot_horizons.py`, and the shared definitions in `horizon_core.py`
- `inclusion_criteria.md` and `research_log.md`: the rules, and the record of changes to them

An earlier version of this analysis reported a 15.2-month doubling time and a 12-minute frontier. Six of its eleven frontier points either broke our own rules or were not in human time. The research log lists each one.

If you know of a result we missed, or have measured human times for a task we estimated, please open an issue or a pull request.

---

*The horizon method comes from [METR](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), and its physical version from [Physical Intelligence](https://www.pi.website/download/pi1.pdf). METR's [cross-domain comparison](https://metr.org/blog/2025-07-14-how-does-time-horizon-vary-across-domains/) and Epoch AI's [survey of robot capabilities](https://epoch.ai/blog/where-autonomy-works-evaluating-robot-capabilities-in-2026) also shaped this work. We thank the researchers whose published evaluations made it possible.*
