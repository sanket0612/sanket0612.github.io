---
title: Hello, blog
date: 2026-11-22
standfirst: A test post that exercises headings, tables, code and lists so the layout can be checked.
---
## Why write

This is placeholder content for checking the layout. Good posts start from a problem someone actually had, then explain what was tried and what worked.

Paragraphs should stay readable at about 70 characters per line, with enough space around headings to scan.

## What a post can contain

A list of things the layout needs to handle:

- Plain paragraphs with `inline code` and [links](https://sanket0612.github.io)
- Ordered and unordered lists
- Tables and code blocks
- Block quotes

### A table

| Approach | Setup | Consistency |
|---|---|---|
| Plain HTML | None | Drifts over time |
| Markdown + build | One script | Single template |
| Jekyll | Ruby toolchain | Single template |

### A code block

```python
def read_time(words: int, wpm: int = 230) -> int:
    return max(1, round(words / wpm))
```

> A quote, to check the block quote style.

## How the tracker behaves

Scroll down this page and watch the left rail. The current section is highlighted, the progress bar fills, and the post title appears once the heading scrolls out of view.

Filler paragraph so the page is long enough to scroll. Reliability work is mostly about making failure boring: clear signals, small blast radius, and boring recoveries. When a check fails, the owner should know within a minute and the fix should be obvious.

Another filler paragraph. Asynchronous workflows add a twist because context has to travel with each message. If a message loses the context that identifies which environment it belongs to, it ends up in the wrong place.

## Wrapping up

Short conclusion section. Replace this file with a real post when you are ready.

### Next steps

- Write a real post
- Run `uv run scripts/build.py`
- Check it locally
