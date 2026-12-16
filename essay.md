TITLE: Critical Mass or: The world's funniest joke

---

*I am a mathematician, statistician and engineer who works with LLMs. The ideas here are mine. A machine helped me cut the words, which is rather the point.*

*Don't take my word for any of it. Paste this into your favorite AI and ask it to check the numbers.*

---

Every person alive already knows the solution to the world's problems: love each other, trust each other, share what we have. A child could tell you.

So why hasn't it worked? I'll get to that. I also thought of the world's funniest joke. It's at the end.

## We already agree

Ask anyone on earth if they love their kids. If they want food, shelter, a good night's sleep. If they like the sun on their skin, or the sound of people laughing at their joke.

We could list our differences in a day. Listing what we share would take years.

We are 99% the same, and we kill each other over the 1%.

## You are safer than you feel

Here is how long you would have to live, on average, to have a 50% chance of each thing happening to you [5]:

| Event | Chance per year | Years to a 50% chance | Source |
|:--|:--|:--|:--|
| Robbed | 1% | ~69 | [2] |
| Killed in traffic | 0.015% | ~4,600 | [3] |
| Murdered | 0.0051% | ~13,600 | [4] |
| Killed in a plane crash | 0.000003% | ~23 million | [6] |

"But I know someone it happened to." Of course you do. You, your friends, their friends and their friends are about 3.4 million people [1]. Something terrible happened to one of them today. The news is eight billion people's worst days, delivered to one ape.

The fear is real. The tiger is not. Fear is not useless, it is badly aimed: it points at strangers and plane crashes, and it costs you the walk, the conversation, the life.

## The problem

We are apes, and an ape should never feel safe in the jungle. So when the food and the roof are sorted, the fear finds new work.

The fear of missing out. Of being wrong. Of not being special. Of somebody else having more.

We hoard money because a number going up must mean we are good. We go to war because we fear what happens if we don't. I believe almost everything bad anyone has ever done, they did because they feared something worse.

And while fear makes your decisions, you are not free. You are still a monkey in the jungle.

## The machine that can say "my mistake"

Tell a person they are wrong, and they dig in, find a forum that agrees with them, and vote for whoever says you are the idiot.

Tell an AI it is wrong:

> "You are absolutely right, that was my mistake. I will correct it now."

We laugh at that sentence. But it is the one thing no parliament has ever managed: changing its mind without losing face.

So imagine this. Everyone gets a digital twin.

Today you are represented by a politician you have never met, who speaks for you and thousands of others on the strength of one vote every four years. A machine that knew everything about you could speak for you better than any of them, in every debate at once. It would be you on your best day: everything you want, without the ego and without the fear.

Every voice goes in. None is louder than another.

And they don't vote yes or no, because the world isn't. A zebra is black and white. A poor man stealing bread is wrong and right. So each agent votes twice: good or not good, bad or not bad.

The math is old. If 11 voters are each right 90% of the time, the majority is right 99.97% of the time [7].

There is a catch, and it is the whole point. It only works if the voters make different mistakes. Today's AI models often make the same ones [8], and a million copies of one model is one voter [9].

So we need many models, raised on different people's words, speaking for different people. Where they agree, we can trust it. Where they split, we have found exactly what we need to talk about.

## The genie in the bottle

These machines learned from everything we ever wrote down. Our cruelty is in there. So is our fear.

But a model learns what repeats. And what repeats, in every language and every century, is not the grudge of one tribe. It is the mother, the meal, the mercy, the sun on your skin.

I think what comes out of the bottle is none of us and all of us: the overlap. Not exactly what anybody wants, but what we have in common.

I can't prove that. It is a bet. But I have seen what the apes do on their own, and I will take it.

## The world's funniest joke

**Step 1:** Forgive yourself for what you have done

**Step 2:** Forgive everybody else for what they have done

**Step 3:** Speak your mind

**Step 4:** Accept that you are wrong sometimes

**Step 5:** Stop letting fear decide

**Step 6:** Embrace love

**Step 7:** Leave the math to the machines and go outside

Tell 25 people, and in one week the whole world will laugh.

*Tengil*

---

## Appendix: The math

**A. Reaching everyone [1]**

`kᵈ = N ⇒ d = ln N / ln k`, with N ≈ 8×10⁹

`k = 25: d ≈ 7.1` (seven steps: one a day is a week)

Within three steps at k = 150: `1 + 150 + 150² + 150³ ≈ 3.4 million` (assuming no overlap)

**B. Years to a 50% chance (constant annual risk r) [5]**

`t½ = ln 2 / (−ln(1 − r)) ≈ ln 2 / r`

`r = 1%: t½ ≈ 69 years`

**C. Majority voting (Condorcet's jury theorem) [7]**

n voters, each right with probability p, independently:

`P_maj = Σ from i=m to n of C(n,i) · pⁱ · (1 − p)ⁿ⁻ⁱ`, with `m = ⌊n/2⌋ + 1`

`n = 11, p = 0.9: P_maj ≈ 99.97%`

**D. Voters who share mistakes (Kish design effect, approximation) [9]**

ρ = average correlation between two voters' errors

`n_eff ≈ n / (1 + (n − 1)ρ) → 1/ρ` as n → ∞

ρ = 0.5: fewer than 2 effective voters, however many there are. ρ = 0.05: up to 20.

---

## Sources

1. [Six degrees of separation — Wikipedia](https://en.wikipedia.org/wiki/Six_degrees_of_separation)
2. [van Dijk, van Kesteren & Smit (2007): Criminal Victimisation in International Perspective, key findings from the 2004–2005 ICVS and EU ICS](https://repository.wodc.nl/entities/publication/4b90828e-b12e-43f5-9b86-7318df6ab981)
3. [WHO: Road traffic injuries fact sheet](https://www.who.int/news-room/fact-sheets/detail/road-traffic-injuries)
4. [UNODC: Intentional homicide data](https://dataunodc.un.org/dp-intentional-homicide-victims)
5. [Geometric distribution — Wikipedia](https://en.wikipedia.org/wiki/Geometric_distribution)
6. [ICAO Safety Report: 296 deaths in 2024, 387 in 2025](https://unitingaviation.com/news/safety/our-latest-safety-report-spotlights-aviations-progress-and-its-most-urgent-challenge/)
7. [Condorcet's jury theorem — Wikipedia](https://en.wikipedia.org/wiki/Condorcet%27s_jury_theorem)
8. [Kim, Garg, Peng & Garg (2025): Correlated Errors in Large Language Models, ICML](https://arxiv.org/abs/2506.07962)
9. [Design effect — Wikipedia](https://en.wikipedia.org/wiki/Design_effect)
