from pathlib import Path

PATCH = 'Reduced cicada emergence latency from 17 years to one; backlog playback starts at full volume.'


def main():
    if not 1 <= len(PATCH) <= 180 or PATCH != PATCH.strip() or len(PATCH.splitlines()) != 1:
        raise ValueError('Expected one nonblank line of at most 180 characters.')
    destination = Path('/output/entry.txt')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(PATCH.encode('utf-8'))


if __name__ == '__main__':
    main()
