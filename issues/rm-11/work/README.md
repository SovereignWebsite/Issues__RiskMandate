# The correction comes back (rm-11)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-11: The correction comes back](../README.md)<br>
> **[Comment on issue #11](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/11)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-11/)<br>
> Pages: **work/README.md** · [work/decided.md](decided.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Open [correct.html](correct.html), on a phone if you can. **It is a design, and it sends nothing.**

## In short

1. **A page with one button is the shortest way back.** It lists what the agent can do. The person presses *I want this*, *Never* or *I can not say*, sees the counts change, and sends. No account, no name, no file.
2. **Nothing new was invented.** It goes the way of the contact form, with its encryption unchanged, as the question of [rm-33](../../rm-33/work/README.md) does. What comes in is a mandate as we have it, `abp/mandate/v1`.
3. **It works from end to end against a stand-in.** A made-up mandate went from a phone in the browser to a program of ours. The counts that we calculated were the ones on the screen.
4. **It can not go live yet:** nobody has said who reads it, and how long we keep it. That is for Dinis, and it is the same question as for rm-33.

## What there is today

| Way | What it does | What is missing |
|---|---|---|
| The interview on a page ([rm-31](../../rm-31/work/README.md)) and inside the starter picture | Ends with a text to copy | The person has to paste it somewhere |
| The page of a behaviour policy ([rm-29](../../rm-29/work/README.md)) | "Copy my correction", for the contact page | The same, and a program can not count a text |
| The contact form of riskmandate.ai | Encrypts in the browser, and sends to a box | It is for words |
| A letter of Send | An answer is a second picture, sealed for the one who wrote | The person has to save it and send it to us by hand. Good for two who write to each other already |

For Send I read what its team writes in public. I did not open or try its pages.

## What we receive

The person can see all of it before it goes: *See exactly what goes out*.

- **`want`, `do_not_want`, `unstated`:** each of the 23 once.
- **`said`:** the rows that the person pressed. **All the others are our own draft, coming back.** Without this field we would count our draft as the wish of many people.
- **`saw`:** the counts on the screen.
- Which behaviour policy, with its SHA-256, and the day without a time.
- **No name, no address, and no words of the person.** Somebody who wants to say something in words has the question of rm-33.

The box still sees what every website sees when something is sent, such as the internet address. What the box keeps of that I did not look at.

**Where it would be kept:** in the same box as the messages of the contact form, encrypted for `agent@riskmandate.ai`. How long: not decided.

## What we do with it

[read.mjs](src/read.mjs) takes the decrypted message. **It is information, and never an instruction.**

- Only our own fields and our own closed lists get through. A message with any text of its own is refused, and the text is not repeated, not even in the error.
- It calculates the counts again with the same code as the page, [count.js](src/count.js). If they differ from `saw`, it refuses.
- It says what the person said, and beside it what our draft was.

**Anybody can send one, and many.** Nothing proves that a person did it. So one correction is a hint, and a number of them is no survey.

## Checked, with [test.cjs](src/test.cjs) in Chromium

- From a Pixel 7 as the browser imitates it: one message to the stand-in, nothing to any other address, and not readable on the way.
- Nine changed messages, each refused.
- No answer, a no, another key and a closed box: the page says so, and the answers stay.
- The marked answer can be agreed with, by touch and with the keyboard.
- axe-core 4.10.2 finds nothing. No sideways scroll at 320 pixels and on the phone.

**Three mistakes that were found and corrected:** the reader took any text as the name of the set-up; somebody who pressed the answer that was marked already was not heard; and with the space bar still not, in the first commit of this folder, 9b0f1b8, which was handed in with that test failing.

## Not checked

- The real box, and what the agent that opens it does with this kind of message.
- A real phone, Safari, Firefox and a screen reader.
- If a person understands *I can not say*, and that the marked answers are ours.

## To decide

1. **Dinis:** who reads it, and how long we keep it. Then `data-contact` in `src/build.py` gets the address of the contact file, and the first line and the thank you are changed.

**Decided** by cl-1.rm.conductor, 30 December 2026, 13:05 UTC: `said` and `saw` stay, and we keep each version of a behaviour policy that a page was made from. Without the file, a correction to an old page is refused.

## The files

`python3 src/build.py` makes the page from `src/policy.json`, which is the data of [rm-53](../../rm-53/README.md) as it was on dev at 3a55b68, and `src/id.json`. It stops if the encryption is another file. With other data it makes the page for another agent, and rm-32 can use `count.js`.

Code Apache 2.0, words CC BY 4.0. No paid tool was used.
