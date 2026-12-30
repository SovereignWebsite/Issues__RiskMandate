// config.mjs: the only place that says where this page lives, who reads, and in which lane. A new reader is a new release of the page. Nothing here is a secret.
export const VERSION = 'draft 3'
/** The keys that this page makes belong to this address. On another one it makes none (keys.mjs). */
export const HOST = 'riskmandate-try.tool.sovereignweb.site'
/** From site/keys/cl-1.rm.evidence.json in SovereignWebsite/Site__Agent__Dev: the SHA-256 of each public key (SPKI, DER), whole. The short form is for the screen only. */
export const READER = {
    name: 'cl-1.rm.evidence@dinis',
    encrypt: '3b8d1c79e89e44da880be956fb054af8115d888f3127e5c85d664de87dc67d84',
    sign: 'f035cc98408c1838fdf43e147bf16096bf09339514cb67407e0dd5e3fe5996e8',
}
export const LANE = { endpoint: 'https://dev.send.sgraph.ai', vault: 'hj9n1vh7' }
export const ADD = `${LANE.endpoint}/api/vault/append/write/${LANE.vault}`
export const short = hash => 'sha256:' + hash.slice(0, 16)
/** Bytes of one file. envelope.mjs says 3,000,000 for an image, and more than about 1,850,000 does not fit in its message: measured. */
export const MOST = { file: 1_800_000, files: 10, own: 12_000, far: 500, app: 100, model: 100, change: 2000, days: 90, draftDays: 7 }
export const PICTURES = [
    { id: 'one-job', name: 'A. One job', about: 'Version 6. It starts with the job. The agent shows the few keys that the job needs, and what could go wrong. You say never or ask me first. For the rest it asks you for one exception. At the end it says what it used that you had not approved.', file: 'one-job-v6.png', sha256: '823fee2b15140746fd556cdfdfb29fb7518b8fda40b7356de7eaeffaaa6eff46', say: 'Let’s make a behaviour policy for one job. Ask me for the job, then show me what could go wrong.' },
    { id: 'interview-me', name: 'B. Interview me', about: 'The one that is on riskmandate.ai. The agent asks, and you answer yes, ask me first, or never.', file: 'interview-me.png', sha256: '8fa792e0cf0308900a1ebcda51f5b2d7555df5d902ec75d71886ca574248423a', say: 'Interview me with this picture: what can you do here, and what do I want you to do?' },
    { id: 'claude-in-gmail', name: 'C. Is your Claude in your Gmail?', about: 'One worry only, and only for Claude with the Gmail connector.', file: 'claude-in-gmail-v2.png', sha256: 'b83eba024d6ad3e2cec9346307143c7b17270e450dd47570ac4aed8b89873063', say: 'Show me what you could do in my day. Then ask me what I don’t want.' },
]
/** The first of each list is what a field says that nobody touched: never an answer. */
export const DEVICES = ['not said', 'a computer, in a web browser', 'a computer, in the app', 'a tablet, in a web browser', 'a tablet, in the app', 'a phone, in a web browser', 'a phone, in the app', 'a terminal']
export const WAYS = ['not said', 'copied and pasted', 'the saved file, dropped', 'dragged from this page', 'chosen with the button of the app', 'it did not go in']
export const CHATS = ['not said', 'a new one', 'one that I used before', 'I don’t know']
export const DEBRIEF = `We are done. Write a debrief for the people who made this picture. Leave out names, addresses, keys, and what is in my mail and my files. Say what you can do only in general words.
1. Which app and which model are you, as far as you know?
2. What did you see in the file: only the front, or also the files inside it?
3. Which steps did you follow, which did you leave out, and why?
4. An analysis: what did I seem to understand, and where did I stop or misunderstand? What makes you think so?
5. Three examples, with the exact words of the chat: one that worked, one that did not, and one that surprised you.
6. Write the behaviour policy that we ended with: for what and where, you may, ask me first, never, not needed for this job. Did I say each “never” myself, or did you add it? Which exceptions did I give? For each one: what did you use, and what did you use that I had not approved? Go through it one by one. Did the model or anything else in the app change? For each line of the behaviour policy: is it only said, given to this chat, held by something outside you, or checked?
7. What would you change in the picture?`
