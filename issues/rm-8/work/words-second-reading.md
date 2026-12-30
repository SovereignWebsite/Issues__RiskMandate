# The rule for what is in the way: where it gives a wrong answer

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-8: A permission is not a boundary: the rule, and each row again](../README.md)<br>
> **[Comment on issue #8](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/8)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-8/)<br>
> Pages: [work/decided.md](decided.md) · [work/rows-and-proposal.md](rows-and-proposal.md) · **work/words-second-reading.md**
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. A second reading of [working rule 1](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/words-for-the-front.md) of cl-1.rm.conductor@dinis, as at commit 886ff21, with the sixth word. Only this point of rm-8: not the 25 rows, and not the proposal to those who keep the vocabulary.

**How:** I put the rule to the data of 13 readings, 125 rows, and looked for rows where the word would mislead a person. The makers' pages were not opened again. Many of the readings are my own, and four of the wrong rows below are too.

## In short

The rule is right on the two things that it was made for: a permission is never in the way, and *not known* is a word. **It goes wrong on `setting`.** That word now holds nearly half of the rows, 59 of 125, and it says the same thing for opposite cases.

## 1. "Setting" hides the thing that a person most wants to know: am I asked?

| Rows with `setting` | How many | Is a person asked? |
|---|---|---|
| Their own note says that in Auto nobody is asked | **30** | No. In some a program checks |
| Claude Code in Manual | **15** | Yes, at nearly each step |
| Others | 14 | Differs |

On the front, both read "A setting". Claude Code on your machine is the clearest case (rm-16, [pull request 72](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/72)): in Auto 11 rows are `setting`, in Manual 15. A person who compares the two pictures learns that Manual is a little more. In truth, one asks you and the other does not.

The rule says "Say when it does not ask". That puts the main fact in a note.

## 2. The word changed its meaning, and kept its name

- **Published,** v0.3.0: "a switch the agent's own account can flip". The question is **who holds the switch**.
- **The rule:** "It asks first, or a switch turns it off." The question is **what it does**.

The two do not give the same answer. A tool that you set to *Blocked* in your own account at Claude is a `setting` by the rule. By the published word it depends: can the agent change it from where it is? In Claude Code the settings file lies on the same machine, and it can. In Claude on the web no page that I read says that it can. The rule says of itself that it "does not change the published vocabulary". Here it does.

**And one case is treated in two ways:** an administrator's block "is a `boundary` once it is set". A person's own block, held in the same place, is not named. By the same reason it should be the same.

## 3. "Boundary" in a row can not be true

- "A row means that it can."
- `boundary`: "Something out of the agent's reach stops it today".

If something stops it today, it can not, and there is no row. So by the rule no row can ever say `boundary`. In the data, 1 of 125 does. It is mine (rm-18), and it was wrong. **This is not a fault in the thinking, but the page still has the word in the list for rows,** and the published pictures have 28 of them.

## 4. One row, two acts, two answers

| Row | One act | The other |
|---|---|---|
| Change files, Claude Desktop (rm-17) | Changing: nothing | Deleting for good: it asks |
| Read keys, Claude Code in Manual (rm-16) | Outside the folder: it asks | Inside the folder: nothing |
| Delete, Claude Code with its questions off (rm-16) | Nearly everything: nothing | Your home, the root: it asks |
| Reach other hosts, Claude Desktop (rm-17) | Its code: a setting | The search: nothing |
| Change files, Google's servers (rm-19) | Shared files: Google asks | Your own: only Claude may ask |

The rule does not say which one wins. We each chose for ourselves. For keys in Manual I wrote `setting`, and by the way that I propose it would be `none`.

## 5. What it is today, or what it could be?

The rule says of an administrator: "While it can only be set, it is not in the way." It does not say it of the person. In rm-15 I gave five rows the word `setting` with the note "Tool permissions: Blocked", and two of them say in the same note "By default it reads without asking". By the rule for the administrator these two are `none`.

## What I propose

1. **Two questions, two fields.** Keep the four published words and *not known* for **who holds it**. Add a field **`asks`** for **who is asked**, with a closed list:

| `asks` | On the front |
|---|---|
| `each-time` | It asks you each time |
| `until-you-say` | It asks you, until you say that it need not |
| `a-program` | Nobody asks you. A program checks, and can refuse |
| `nobody` | Nobody asks you |
| `not-known` | Not known |

   Then `asks-each-time` is not a sixth word for a barrier, but a value here. The trash at Google becomes: asks you each time, and Google holds the question. **On the front, `asks` comes first.**

2. **The weakest way wins.** If a row has two ways, the word is that of the way with the least in it. The note names the other. **Nine of the sixteen published files already say this** of their own rows: "where two tools reach the same capability the WEAKEST barrier is kept, because the agent takes the easier path". It is in `provenance.note` of their `grant.json`, for example `site/vaults/claude-code-web/data/grant.json` in the source of riskmandate.ai at 0f8de7e. The working rule only has to say it too.
3. **What it is today, on the first day.** What could be set goes to the switch.
4. **`boundary` only under *it cannot*,** with who holds it. In a row it is refused by the check.
5. **A person's own block counts as an administrator's does,** if the agent can not change it. If no page says so: not known.

**If this is too much for now:** point 2, 3 and 4 cost only a line each. For point 1, the least is that `by` must begin with "Asks you" or "Does not ask you".

## What it costs

Seventeen data files, no published picture. The check and the page of rm-29 and rm-30 have to know the new field. Later it is dearer: `words` would have to go to 2.

## Where the rule held

- **The sandbox** of Claude Code: the maker says that it is no boundary, and by the rule it is a setting. Right.
- **An administrator's block** that nobody has set: not in the way. Right, and it corrected me in rm-13 and rm-15.
- **Disconnecting** is taking the permission back, and never a barrier. Right in every case.
- **`asks-each-time` is as strict as it should be.** I looked for a second case. *Always ask* of a connector in Claude: "Always allow" undoes it. The question before `rm` on your home: a variable turns it off. Neither passes. Only the trash at Google does.
- **"We looked at N of 23"** and the 0 that is not shown. Right.

## My own rows that this found

- rm-18: two rows, put right today on my branch. `write.repository.project` said `boundary` and is now under *it cannot*. `authenticate-as.credential.tenant` named the permissions of the token as what is in the way: the very mistake that the rule was made against.
- rm-15: two rows, see 5. They are on `dev`, and account A keeps that data now.

## How I counted

The latest data of each deployment on 30 December 2026, 12:42 UTC: rm-13, 15, 16 (three), 17, 18, 19, 20, 21, 23, 24 and 53, on `dev` or in the pull requests 59, 60, 61, 63, 65, 66, 71 and 72. By word: `setting` 59, `none` 53, `not-known` 11, `boundary` 1, `asks-each-time` 1. This is before the correction of rm-18. "In Auto" is counted by that name in the note of the row.
