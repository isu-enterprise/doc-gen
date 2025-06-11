import jinja2
import pymorphy3 as pm
from pprint import pprint

morph = pm.MorphAnalyzer()


def addA(value):
    return "A-" + value


def split(value):
    return value.split()


def join(words, sep=" "):
    return sep.join(words)


def p(word):
    cases = morph.parse(word)
    print(cases[0].word)
    pprint(cases[0].tag)
    return cases[0]

def infl(word, inflect, name=False):
    g = p(word)
    t = g.tag
    inf = g.inflect({inflect}).word
    if name:
        if 'Surn' in t or 'Name' in t or 'Patr' in t:
            w = inf
            w = word[0] + inf[1:]
            return w
        else:
            return word
    else:
        w = word[0] + inf[1:]
        # return g.inflect({inflect}).word
        return w

def declination(value, gender, name=False, first=False, all=True, until=None):
    words = split(value)
    print(value, gender, name, first, all, until)
    if first:
        f = infl(words[0], gender, name=name)
        rest = words[1:]
        result = [f] + rest
    elif until:
        rc = []
        for i, w in enumerate(words):
            ep = p(w)
            if until in ep.tag:
                rc += words[i:]
                break
            rc.append(infl(w, gender, name=name))
            result = rc
    elif all:
        result = [infl(w, gender, name=name) for w in words]

    return join(result)


def firstup(value):
    if len(value)==0:
        return value
    first = value[0]
    return first.upper()+value[1:]

def norm_form(value):
    words = split(value)
    return join([morph.parse(w)[0].normal_form for w in words])


def install():
    env = jinja2.Environment()
    env.filters['norm_form'] = norm_form
    env.filters['decl'] = declination
    env.filters['fup'] = firstup
    return env
