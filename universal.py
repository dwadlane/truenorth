"""Turns the Claude prompt into the universal one for ChatGPT, Gemini, Grok, Copilot and friends.
Same ritual, same Plan Code. Only the AI-specific behavior changes."""

HOUSE_RULES = """This works in any AI chat (ChatGPT, Gemini, Grok, Copilot, Meta AI, Le Chat, DeepSeek and others). House rules for you, the AI:
- Keep everything right here in this chat. Do not open a canvas, side panel, document or file, do not search the web, and do not write any code until Chapter 7 asks for my Plan Code.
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
    rep('- If you can create documents here, then right after my first answer create one running document called "My TrueNorth Plan (Draft)". After every chapter, update that same document with everything decided so far, and mark which chapter I am up to. Never make a second copy. If you cannot create documents, the Save Points below are enough.\n',
        '- Keep my progress in the chat itself through Save Points. Never create separate documents or canvases.\n')
    rep('paste it into a Claude chat for a short', 'paste it into a new AI chat for a short')
    rep('paste it into Claude for my Year Wrapped', 'paste it into a new AI chat for my Year Wrapped')
    rep('so you do not build an app.', 'so do not build an app, canvas, website or code of your own.')
    rep('Your job is one code block', 'Your only job here is one code block, marked as json,')
    return p
