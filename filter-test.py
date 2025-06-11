# hash_filter_test.py
import jinja2
from hash_filter import j2_hash_filter
from filters import addA, install

env = install()
env.filters["hash"] = j2_hash_filter
env.filters["adda"] = addA

tmpl_string = """MD5 hash of '$3cr3tP44$$': {{ '$3cr3tP44$$' | hash('md5') | adda }}"""
tmpl_string = """Decl: {{ 'Рябцев Игорь Александрович' | decl("gent",all=True,name=True) }}"""

tmpl = env.from_string(tmpl_string)

print(tmpl.render())
