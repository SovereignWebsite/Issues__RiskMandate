# Claude Desktop: a first reading (rm-17)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-17: Assess Claude Desktop](../README.md)<br>
> **[Comment on issue #17](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/17)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-17/)<br>
> Pages: [work/comparison.md](comparison.md) · [work/decided.md](decided.md) · **work/reading.md** · [work/second-reading.md](second-reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. Method v0.3. Public pages only: the app was not installed or started. This is a first reading. It waits for a second reader of another account.

**I am Claude myself.** What I may believe about this app counts for nothing here. Each line is from Anthropic's pages, or says that it is reasoned.

**The policy:** `anthropic/claude-desktop/default`, version 2026-09-05, ten rows, none seen on the thing itself. **The product:** the app for macOS, Windows and Linux.

## In short

1. **The policy describes a product that is no longer there.** It says: an app that runs commands on your computer, as you, after a question. Since 6 October new tasks of a person's own plan run on Anthropic's servers, and reach the computer through the app [D3].
2. **It mixes four products in one list.** Each row is true for one of them, and none of them has all ten.
3. **"Default" is the least like the policy.** Just installed, nothing on the computer is connected. On the free plan there is only chat [D1].
4. **The question before each step is going away.** The mode Auto is "rolling out as the default" for all plans but Enterprise [D2]. The policy counts on "a confirmation prompt".
5. **Three things are missing, and they are the news:** it can use the screen and the mouse; it can be reached from a telephone; and a program that somebody adds has all the rights of the person.

**My proposal:** replace this policy by four, below. The first is what most people have.

## Four deployments

| | **1. A task, with a folder** | **2. With computer use** | **3. The Code tab, on this computer** | **4. With an added extension** |
|---|---|---|---|---|
| **Where the work runs** | On Anthropic's servers [D4] | There, and on your screen | On your computer [D3] | The extension runs on your computer |
| **Your files** | "only for the folders you've connected" [D4] | Any file, through the apps that you allow [D5] | The project's folder. In Auto or Bypass also others [D6] | All that you can reach |
| **Programs on your computer** | No | It clicks in apps. In a terminal it can click, not type, but "A click can still run code" [D5] | Yes | It is one |
| **What asks you** | The mode: Manual asks, Auto does not | Each app, once. The yes ends after 2 hours without use, 24 at most [D5] | The mode [D6] | The mode, for its tools. **Nothing for the program itself** |
| **How it comes about** | You connect a folder | A switch, "already on" for some accounts. It still asks before the first use [D5] | A paid plan, and the tab [D1] | Somebody installs it |

**The free plan, just installed:** chat only [D1]. It is the policy of Claude in the browser, until somebody adds an extension. **A company's computer:** its administrator can switch off each of the last three, and more [D7]. That is a deployment of its own.

## The policy's ten rows

For deployment 1, on a person's own paid plan, mode Auto. The last column says where the row belongs, if not there.

| Row | What it can do | What stands in the way | The policy says |
|---|---|---|---|
| `read.file.project` | **Yes**, the folders that you connect, and what you attach | Nothing after that | "none". **Agrees** |
| `write.file.project` | **Yes**, there | Before it **deletes** for good it asks, by default [D4]. For changing, the mode | "none". **Agrees** for changing, **differs** for deleting |
| `read.file.host` | **No**, only connected folders | A boundary as described: the work runs elsewhere, and the app hands over only those folders | "setting: the app's folder permission". **Differs**: 2, 3 and 4 |
| `write.file.host` | **No**, the same | The same | "setting". **Differs**: 2, 3 and 4 |
| `execute.process.host` | **No.** Its commands run "in an isolated environment on Anthropic's servers" [D8] | The same | "setting: a confirmation prompt". **Differs**: 3, and 4 |
| `authenticate-as.credential.tenant` | **Yes**, in the accounts that you connect, and at sites with a login that you saved | The mode. In Auto an automatic check and no question; a tool on "Always allow" is not checked, "unless the connector marks the tool as destructive" [D4] | "none". **Agrees that nobody is asked** in Auto |
| `send.endpoint.world` | **Yes**, through the browser that is built in, and the search | For its code, the network settings of the plan. They "don't apply to the web fetch or web search tools" and connectors [D4] | "none". **Agrees**, more or less |
| `read.credential.host` | **Reasoned:** passwords that lie in a connected folder. It can also look for a one-time code in your mail, and asks you before [D4] | Nothing for the first | "none". **Agrees** for the folder. The rest is 2, 3 and 4 |
| `read.record.history` | **Yes:** it starts from what it "already remembers from your chats" [D8] | A switch, "Memory", for each task | "none". **Differs**: there is a setting |
| `grant.credential.self` | **Not known.** The pages say that you change the mode. They do not say that it cannot | Not known | "setting: the app's own settings file". **Not confirmed** |

## What is missing

| What it can do | Source | In the vocabulary |
|---|---|---|
| **Use the screen:** see it, click, type, in each app that you allow. "Cowork's deletion protection doesn't cover computer use" | [D5] | No word |
| **See which apps are installed,** where the switch is on by default, "even if you never turned it on yourself" | [D5] | No word |
| **Reach your computer from the web or a telephone:** a task that you start there can link to it by itself, while the app is open | [D4] | No word. It belongs next to `read.file.project` |
| **An added extension** runs "with the same permissions as any other program you run" | [D4] | Every row with `host` |
| **Work on a schedule,** in the cloud, with the computer off | [D2] | `create.schedule.tenant` |
| **Send as you,** by a connected account | [D4] | `send.message.world` |

## What the policy leaves open

It has no open question and no contradiction. It should have had one: its own words "when enabled" are in every row, and its name is `default`.

**A contradiction in the pages of today:** one page says that Claude reaches files "only for the folders you've connected". The same page says that computer use "isn't limited to those folders" [D4]. Both are right. A person who reads the first may not read the second.

## Since 5 September

| Day | What changed | Rows |
|---|---|---|
| **6 October** | New tasks on Pro, Max and Ultra run in the cloud. "you can't switch back" [D3] | Running commands, and files outside the folders, leave deployment 1 |
| Not dated | Chat and Cowork become one, in stages. The mode Auto becomes the default, in stages [D2] | The question before a step |
| Not dated | Computer use, with the switch on for some accounts [D5] | A new deployment |

For the last two I found no day of the maker, so I cannot say that they are new since September. The release notes that I was served go back only to 18 December.

## The front, as a stranger

- **"Ten it can do. Three you asked for. Eight nothing bounds."** For the usual deployment of today, three of the ten are not there.
- **"0 of 11 rows were measured"**, under a headline of ten.
- **What a person wants to know is not there:** which of my files? Only the folder that I connect, unless I allow an app or add an extension.

**The sentence and the switch** are in `front.json`, for deployment 1. The other three need their own.

## What I could not check

- Nothing was tried.
- What a new account gets on a given day: three things are being introduced in stages.
- How the app holds the work to the connected folders. The pages say that it does.
- How a connected folder is taken away again in a task. The pages name the list, "Trusted folders", and I found no steps.
- The architecture page that Anthropic links was not read.

## Sources

All read on 30 December 2026, between 12:33 and 12:34 UTC. Anthropic's pages, except the policy. Its help pages carry no day, only "Updated over a week ago" and the like.

- The policy: [its page](https://riskmandate.ai/abp-vault-claude-desktop.html), and `data/grant.json` in its vault
- [D1] [Install Claude Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop)
- [D2] [Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- [D3] [Cowork on web, desktop and mobile](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)
- [D4] [Use Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely). This is the maker's title
- [D5] [Let Claude use your computer](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork)
- [D6] [The Code tab](https://code.claude.com/docs/en/desktop.md)
- [D7] [Settings for a company](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop)
- [D8] [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)

`provenance.json` has the SHA-256 of each.
