import re, sys, os

SKIP_ENVS = {'tikzpicture', 'equation', 'equation*', 'align', 'align*', 'tabular', 'tabularx',
             'algorithmic', 'gather', 'multline'}
BEGIN = re.compile(r'\\begin\{([^}]+)\}')
END = re.compile(r'\\end\{([^}]+)\}')


def prose_lines(path, min_words=12):
    out = []
    stack = []
    for i, l in enumerate(open(path, encoding='utf-8'), 1):
        s = l.rstrip('\n')
        was_skip = any(x in SKIP_ENVS for x in stack)
        for x in BEGIN.findall(s):
            stack.append(x)
        now_skip = was_skip or any(x in SKIP_ENVS for x in stack)
        for x in END.findall(s):
            if x in stack:
                idx = len(stack) - 1 - stack[::-1].index(x)
                stack.pop(idx)
        if s.strip().startswith('%'):
            continue
        if '\\caption' in s:
            out.append((i, s))
            continue
        if now_skip:
            continue
        if len(s.split()) >= min_words:
            out.append((i, s))
    return out


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('=====', os.path.basename(p))
        for i, s in prose_lines(p):
            print(f'{i}: {s}')
