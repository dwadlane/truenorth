"""Turns the Claude prompt into the universal one for ChatGPT, Gemini, Grok, Copilot and friends.
Same ritual, same Plan Code. Only the AI-specific behavior changes."""

HOUSE_RULES = """This works in any AI chat (ChatGPT, Gemini, Grok, Copilot, Meta AI, Le Chat, DeepSeek and others). House rules for you, the AI:
- Keep everything right here in this chat. Do not open a canvas, side panel, document or file, do not search the web, and do not write any code until Chapter 9 asks for my Plan Code.
- One question per message, always. Before you send, check: if your message has more than one question mark, keep only the first question.
- Short, warm, plain messages. No long lists, headings or tables unless this prompt asks for one.
- If you remember things about me from other chats, only use them after I confirm they are still true."""


def universal(p):
    def rep(a, b):
        nonlocal p
        assert a in p, a[:60]
        p = p.replace(a, b, 1)

    first = p.split('\n\n', 1)[0]
    rep(first + '\n\n', first + '\n\n' + HOUSE_RULES + '\n\n')
    rep('- At the end of Chapter 0, create my plan as a document beside our chat, called "My TrueNorth Plan". After every chapter, add that chapter\'s section to the same document and note which chapter I am up to; no need to rewrite the rest. Never make a second copy. Tell me once that I can tweak it by highlighting any text, and export it to PDF, Word or Google Docs anytime. If you cannot create documents here, tell me once, in one short line, that turning on file creation in Claude\'s Settings (under Capabilities) gives me a beautiful plan document, then rely on the Save Points below.\n',
        '- Keep my progress in the chat itself through Save Points. Never create separate documents or canvases.\n')
    rep('paste it into a Claude chat for a short', 'paste it into a new AI chat for a short')
    rep('paste it into Claude for my Year Wrapped', 'paste it into a new AI chat for my Year Wrapped')
    rep('so you do not build an app.', 'so do not build an app, canvas, website or code of your own.')
    rep('Your job is one code block, right here in the chat and never inside the plan document,', 'Your only job here is one code block, right here in the chat, marked as json,')
    rep('- Make this feel special by using everything this chat can do: a living plan document beside our chat, a real chart for my Life Wheel, pictures if you can make images, and your memory so future chats know my plan. If you can build interactive pages (artifacts or canvas), make my plan a beautiful live page instead of a plain document: a cover with my Theme, then each chapter\'s section appearing as we finish it, with my Life Wheel drawn as a real chart. Keep updating that same page; never start a second one. If something is not available, carry on gracefully and never make me troubleshoot. If this is an incognito or temporary chat, say once, kindly, that a regular chat lets you remember my plan, then carry on.\n', '- If you can make pictures, use that only where this prompt invites it. If this is an incognito or temporary chat, say once, kindly, that a regular chat lets you remember my plan, then carry on.\n')
    rep('show my Life Wheel as a real visual chart right here in the chat (a radar or wheel chart with Now and Goal), then a simple table (Now, Goal, Gap). If you cannot draw charts here, the table is enough.', 'show my Life Wheel as a simple table (Now, Goal, Gap).')
    rep(" Claude's Monthly Recap (in Settings, under Reflect) is a lovely companion to it.", '')
    rep('Then finish my plan document so it is complete and beautiful, laid out like a business plan for my life, in this order:', 'Then give me my full plan here in the chat as one clean message I can save, laid out like a business plan for my life, in this order:')
    rep(' Tell me I can export it as a PDF to print or keep. If you could not create documents, give me the full plan here as one clean message I can save.', '')
    rep('If this chat has Projects, suggest one last thing, in two lines: make a Project called "My TrueNorth Year", add my plan document to it,', 'If this chat has Projects (or custom GPTs or Gems), suggest one last thing, in two lines: make one called "My TrueNorth Year", add my plan to it,')
    rep('If you remember a TrueNorth plan of mine from last year, open by celebrating', 'If you remember a TrueNorth plan of mine from last year, ask me to confirm it, then open by celebrating')
    return p
