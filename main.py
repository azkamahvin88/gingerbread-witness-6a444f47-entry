"""Deterministic one-line entry for make.fun competition u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.

The last cookie was a gingerbread man who needed witness protection,
so eating him was really destroying the evidence.  Running this
module validates that exact line, writes it to entry.txt (or
/output/entry.txt when that directory exists), and prints it.  No
input, no randomness, no dependencies: the output is byte-identical
on every run, which is what a judged one-liner needs.
"""

ENTRY = 'The gingerbread man needed witness protection, so I ate the evidence.'

LIMIT = 120


def validate(entry: str) -> None:
    """Check the last-cookie excuse against every rule of the brief.

    The competition asks for a one-line excuse for eating the last
    cookie, in at most 120 characters.  The joke reframes the cookie
    as a gingerbread man in witness protection and the eating as
    destroying the evidence.  These checks keep that courtroom
    framing in order — witness first, protection second, eaten
    evidence last — and guard the single-line format.
    """
    assert entry.strip() == entry and entry, 'entry must be non-empty, unpadded'
    assert '\n' not in entry, 'entry must be one line'
    assert '\r' not in entry and '\t' not in entry, 'no tabs or carriage returns'
    assert '  ' not in entry, 'entry must not contain double spaces'
    assert 1 <= len(entry) <= LIMIT, f'entry length {len(entry)} outside 1-{LIMIT}'
    assert entry.endswith('.'), 'entry must end with a full stop'
    assert entry.count(',') == 1, 'exactly one comma splits setup and payoff'
    words = entry.split()
    assert 8 <= len(words) <= 20, f'word count {len(words)} outside 8-20'
    lowered = entry.lower()
    for beat in ('gingerbread man', 'witness protection', 'ate the evidence'):
        assert beat in lowered, f'missing story beat: {beat}'
    assert lowered.index('gingerbread man') < lowered.index('witness protection')
    assert lowered.index('witness protection') < lowered.index('ate the evidence')
    assert entry.startswith('The gingerbread man'), 'must open on the witness'


def main() -> None:
    validate(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
