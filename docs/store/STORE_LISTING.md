# Prompt Memory: Chrome Web Store listing (Unlisted test release)

Everything to paste into the Chrome Web Store developer dashboard, in the
order the dashboard asks for it. Written for the **`store-listing` branch**:
`origin/main` at `6ff5595` (version 4.12.0) plus three release fixes on top
(the manifest summary below, the privacy policy brought up to date, and the
server no longer writing prompt text to its logs). The product itself: a consent screen and Google sign-in first (15 free
rewrites a day) or your own API key; the ⊕ in the page's corner; a card that
shows the rewrite with Replace draft, other styles, versions, save, rating,
and the saved prompts that shaped it. If you upload a different commit,
check the lines marked ✎.

Assets in this folder:

| File | What it is | Where it goes |
|---|---|---|
| `store-icon-128.png` | 128×128, artwork 96×96 centred with transparent padding, as Google asks | Store listing → Store icon |
| `logo-512.png` | 512×512 version of the mark | Your developer / Google profile picture |
| `promo-small-440x280.png` | Small promo tile | Store listing → Small promo tile (required) |
| `promo-marquee-1400x560.png` | Marquee tile | Store listing → Marquee promo tile (optional) |
| `screenshots/` | The five 1280×800 screenshots | Store listing → Screenshots |

The promo tiles come from `src/promo.html` (`python docs/store/src/render_promo.py`):
the brand gradient, "Prompts that remember", and saved details feeding a
rewrite. Google's rules for them: little text, works at half size, saturated
colour filling the tile, crisp edges.

The mark is the extension's own ⊕: the mint-to-violet tile with a white
ringed plus, the same as its toolbar icon, the popup header and the privacy
page. Source: `src/assets.html`; rerun `python docs/store/src/render_assets.py`
after a change.

`screenshot-1280x800.png`: the older single screenshot, a capture of the
real card on the repo's test chat page. The five in `screenshots/` replace it.

---

## 1. Package

- Build: `python scripts/package_extension.py` → `dist/prompt-memory-4.13.0.zip`.
  `scripts/check_release_zip.py` checks it. Never zip the `extension/` folder
  by hand: it would ship the test harnesses.
- The manifest's `description` is already the new summary on this branch.

## 2. Store listing tab

**Name:** `Prompt Memory: Context-Aware Prompt Enhancer for ChatGPT, Claude & Gemini`
(from the manifest's `name`, 73 of 75 characters; `short_name` stays `Prompt Memory`
for the toolbar. The store title comes from the uploaded ZIP, so a rename
needs a new version.)

**Summary** (= manifest `description`, max 132 characters; set in 4.13.0, so
it reaches the store with that upload) (128 characters):

> Stop repeating yourself to AI. Press ⊕ and your rough draft becomes a clear prompt, with the details you've saved already in it.

**Description** (plain text; the store does not render Markdown). Google's
advice: an overview paragraph, then a short list of main features; no
superlatives, no competitors named, no symbols that distract. The first
paragraph is what shows before "Read more". You can paste a new description
in the dashboard at any time, without uploading a new ZIP:

```
Stop repeating yourself to AI. Prompt Memory is a context-aware prompt enhancer for ChatGPT, Claude, Gemini, Perplexity and Grok. Write a rough draft, press the ⊕ button, and it becomes a clear prompt that already includes the details you've saved, like your diet, your budget, your writing style or the tools you use at work. You read it first, then use it or keep your own. Nothing is sent to the chat until you press send.

For example, "plan a goa trip 4 days" becomes a 4-day plan for a vegetarian traveller on your budget, and "why does my python thing keep saying keyerror" becomes a clear question asking for the simplest fix.

HOW IT WORKS
1. Type the way you normally would. A messy draft is fine.
2. Press ⊕ at the bottom corner of the chat, or Ctrl+Shift+E (Command+Shift+E on a Mac).
3. Read the rewrite on the card beside the chat box. Replace your draft with it, or keep your own.

MAIN FEATURES
• Remembers what matters to you: save details once and Prompt Memory adds the ones that fit to your next rewrite. The card shows which saved details it used, and you can leave any of them out and rewrite again.
• Try another version: Shorter, More detail or Open-ended, in one click. Every version stays on the card.
• Keeps your meaning: it rewrites your request rather than answering it, and keeps your names, numbers, code and language (Hinglish included) as you wrote them.
• Your favourite prompts, one // away: type // in any chat to drop in a saved prompt, or highlight text in a chat and choose Save as context.
• Also included: a History of your rewrites, voice input (Alt+Shift+V, or Control+Shift+V on a Mac), and a thumbs up or down on each rewrite so it learns what works for you.

FREE TO START
Sign in with Google for 15 free rewrites a day, with your saved prompts and History on every computer. No card needed. Already have a Groq, Gemini or OpenRouter API key? Use it instead, with or without an account.

YOUR DATA
Nothing is sent until you press ⊕, and the first time, you are told exactly what is sent. Signed in, your draft and a few recent messages from the chat go to our server and an AI provider, and your drafts and rewrites are kept in your History; you can turn chat context off. With your own key and no account, the draft goes straight from your browser to that provider. Prompt tracking is off unless you turn it on.
Privacy policy: https://prompt-engineering-skeleton-seven.vercel.app/privacy

Always read a rewrite before you send it. Prompt Memory is independent and is not affiliated with OpenAI, Anthropic, Google, Perplexity or xAI.
```

No user counts, testimonials or "10x better" claims: reviewers reject
unsupported claims.

**Category:** Productivity → Tools.

**Language:** English.

**Store icon:** `store-icon-128.png`

**Screenshots** (1280×800, 24-bit PNG, no alpha, up to 5): `screenshots/`, in
this order. Source: `src/screens.html`; rerun `python docs/store/src/render_screens.py`
(needs Chrome and Pillow) after a change. They redraw the real card at a size
that reads in the store's carousel, with the extension's own labels; three
labels are illustrations ("Your saved details" chips and "added to your
prompt" on 1, the "3 versions" callout on 2).

1. `01-context-1280x800.png`: "Stop repeating yourself to AI." A Goa-trip draft picks up two saved details.
2. `02-styles-1280x800.png`: "Not quite right? Try another version." A Python KeyError question, Shorter, 2 of 3.
3. `03-save-as-context-1280x800.png`: "Save it once. Never type it again." Saving a writing style as context.
4. `04-library-1280x800.png`: "Your favourite prompts, one // away." The // list.
5. `05-get-started-1280x800.png`: "Free to start. You decide what's sent." Sign-in and what is sent.

**Small promo tile:** `promo-small-440x280.png`
**Marquee promo tile:** `promo-marquee-1400x560.png` (optional)
**Homepage URL:** `https://prompt-engineering-skeleton-seven.vercel.app/`
**Support URL:** the homepage URL (the support email `hello.promptmemory@gmail.com` is in the site's footer).
**Mature content:** No.

## 3. Privacy practices tab

**Single purpose:**

> Prompt Memory rewrites the draft a user has typed into a supported AI chat's message box into a clearer prompt when they press its button, and lets them save and reuse their own prompts there.

**Permission justifications:**

- `storage`: Keeps the user's settings, their consent, their sign-in session and, if they add one, their own AI provider API key on this device.
- `scripting`: When the extension is installed or updated, adds its button to supported chat tabs that are already open, so the user does not have to reload them.
- Chat sites (`chatgpt.com`, `claude.ai`, `gemini.google.com`, `www.perplexity.ai`, `grok.com`, `x.com/i/grok*`): Places the button on the chat page, reads the text in the message box when the user presses it, writes the rewrite into the box when they choose Replace, and, when signed in, reads the last few messages of the open chat for context.
- `siddhm11-prompt-engine.hf.space`: Prompt Memory's own server: rewrites, Google sign-in, voice transcription, saved prompts and History.
- `api.groq.com`, `generativelanguage.googleapis.com`, `openrouter.ai`: Only when the user adds their own API key for that provider, to send the draft directly to it.

**Remote code:** No. (All JavaScript ships in the package.)

**Data collected** (tick these):

| Category | Tick | Why |
|---|---|---|
| Personally identifiable information | Yes | Email address, from Google sign-in |
| Health / Financial / Location / Web history | No | |
| Authentication information | Yes | Sign-in token; the user's own API key is forwarded with a request when they are also signed in |
| Personal communications | Yes | Recent chat messages sent as context when signed in |
| User activity | Yes | Ratings and feedback; prompts sent to the chat only if Prompt tracking is turned on |
| Website content | Yes | The draft in the message box when the user presses ⊕; voice recordings when they use voice |

**Certify all three:** not sold; not used for unrelated purposes; not used
for creditworthiness or lending.

**Privacy policy URL:** `https://prompt-engineering-skeleton-seven.vercel.app/privacy`

The live page is still the 14 September version. This branch's
`website/privacy.html` (15 October) is the one to publish before you submit:
it adds what the old one left out, which a reviewer could flag:

- usage records (time, style, site, model, latency, whether a rewrite was
  used) and failure records kept 90 days, with no prompt text;
- the automatic quality score (each signed-in rewrite is also sent to an AI
  model to be scored);
- Hugging Face as the host every signed-in prompt passes through;
- up to six recent messages as context, and where its switch is;
- a children's section, and the real names and places of the controls (the
  old page pointed at a "⚙ settings gear in the sidebar" and a "💬 tab").

Deploy the website, then open the URL logged out and check the date says
October 15, 2026.

## 4. Distribution tab

- **Visibility: Unlisted** (link-only; not in search). You can make it Public later.
- **Regions:** All regions. **Pricing:** Free.

## 5. Test instructions (for the reviewer)

Give them a spare Google account; the main path needs sign-in.

```
1. Install. A tab opens explaining what is sent. Choose Agree and continue, then Continue with Google (test account below). Alternatively choose "I have my own API key" and add a Groq key.
2. Open https://chatgpt.com (or claude.ai, gemini.google.com). Type a harmless draft in the message box, for example: explain caching to a beginner. Do not send it.
3. Press the ⊕ button at the bottom corner of the page, or Ctrl+Shift+E (Command+Shift+E on a Mac). A card shows the rewrite. Choose Replace draft to put it in the message box, or try Shorter / Open-ended. Nothing is sent to the chat site.
4. To delete the test account: toolbar icon → Delete account and data → type DELETE.
Test account: <email> / <password>
```

## 6. After approval

The listing URL is your share link for testers. Later uploads are reviewed
again (usually hours to a few days) and installed copies update themselves.

## Checklist before Submit

- [ ] `store-listing` merged into `main` (the summary, the policy and the logging fix ride with it); version is higher than anything uploaded before.
- [ ] ZIP built with `scripts/package_extension.py`, checked with `scripts/check_release_zip.py`, loaded unpacked from the extracted ZIP in a clean Chrome profile, and tried on ChatGPT, Claude and Gemini.
- [ ] Server deployed from the same `main` (its `/` currently reports 4.1; the logging fix in `backend/routers/prompts.py` only reaches it on deploy).
- [ ] Five real screenshots at 1280×800.
- [ ] Updated privacy policy published; opens logged out and says October 15, 2026.
- [ ] A test Google account for the reviewer.
