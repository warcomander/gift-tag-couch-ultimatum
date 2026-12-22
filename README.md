# gift-tag-couch-ultimatum

![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-couch-ultimatum/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/warcomander/gift-tag-couch-ultimatum/reward.svg)

This entry was built for [the strangest gift tag bounty on make.fun](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103), where one couch finally negotiates.

A one-line gift tag written by the couch, which has been keeping
Uncle Rob's lost property — and one secret from 2016 — and is now
offering him a choice of exactly one item back.

`main.py` is a dependency-free, offline Python program. It assembles
the tag from named fragments (addressee, sender, inventory,
ultimatum), validates that the result is a single line of 1–120
characters, and writes it with a trailing newline.

## Run

```sh
python3 main.py
```

By default the tag is written to `/output/entry.txt`. Set
`ENTRY_OUTPUT` to write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```
