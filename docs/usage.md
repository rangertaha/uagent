# Usage

## Random user agent

`UserAgent()` with no arguments picks from every category:

```python
from uagent import UserAgent

uas = UserAgent()
uas.random()
# 'Mozilla/5.0 (X11; U; Linux i686; zh-TW; rv:1.9.0.3) Gecko/2008092510 Ubuntu/8.04 (hardy) Firefox/3.0.3'
```

Pass a category name to pick from that category only:

```python
uas = UserAgent("browsers")
uas.random()
uas.count()  # 9371
```

An unknown category raises `ValueError` with the list of valid names.

## Categories

| Category        | Strings |
|-----------------|---------|
| `browsers`      | 9371    |
| `mobile`        | 508     |
| `crawlers`      | 438     |
| `email_clients` | 217     |
| `libraries`     | 140     |
| `others`        | 60      |
| `link_checkers` | 34      |
| `offline`       | 33      |
| `validators`    | 17      |
| `consoles`      | 13      |
| `feed_readers`  | 13      |

Each category is also an attribute holding a list of its strings, whatever
category the instance was created with:

```python
UserAgent().crawlers[:2]
```

The lists are copies, so changing them doesn't change the bundled data.

## Search

`search()` returns a random user agent containing the given substring, or all
of them with `rand=False`:

```python
crawlers = UserAgent("crawlers")
crawlers.search("Googlebot")
# 'Googlebot/2.1 (+http://www.google.com/bot.html)'
crawlers.search("Googlebot", rand=False)  # list of 4 strings
```

With `rand=True` (the default) `search()` raises `IndexError` when nothing
matches. With `rand=False` it returns an empty list.

## With requests

```python
import requests
from uagent import UserAgent

uas = UserAgent("browsers")
requests.get("https://example.com", headers={"User-Agent": uas.random()})
```
