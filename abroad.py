from docxtpl import DocxTemplate
import os.path as op
from pprint import pprint
import filters
import jinja2

env = filters.install()

DIR = "./abroad/"
TARGET = "./target"

TEMPLATES = ["perm-customs-template.docx"]

country = {"abbrev": "КНР",
           "org": {"name": "Яньтайский университет"}
           }

matter = {
    "type": "презентация",
    "title": "Заголовок презентации",
    "country": country,
    "vizit_aim": "с целью определения дальнейшего сотрудничества"
}

# %%%%%%%%%%%%%%%%%%%

cherkashin = {
    "name": "Черкашину Евгений Александрович",
    "degree": "канд. техн. наук",
    "position": "с.н.с."
}

bychkov = {
    "name": "Бычков Игорь Вячеславович",
    "nameiof": "Игорь Вячеславович Бычков",
    "abbrev": "Бычков И.В.",
    "abbreviof": "И.В. Бычков",
    "degree": "академик",
    "position": "директор"
}

feoktistov = {
    "name": "Феоктистов Александр Геннадьевич",
    "nameiof": "Александр Геннадьевич Феоктистов",
    "abbrev": "Феоктистов А.Г.",
    "abbriof": "А.Г. Феоктистов",
    "degree": "доктор техн. наук",
    "position": "г.н.с."
}

zelenova = {"abbriof": "З.Ф. Зеленова"}

org = {
    "name":
    "Институт динамики ситем и теории управления им. В.М. Матросова Сибирского отделения Российской Академии наук",
    "abbrev": "ИДСТУ СО РАН",
    "director": bychkov,
}

commission = {"head": feoktistov, "inspector": zelenova}

data = {
    "whom": cherkashin,
    "org": org,
    "com": commission,
    "matter": matter,
    "author": bychkov,
    "country": country,
    "prefix": "cherk-"
}


def render(template, context=data, base=None):
    if base is None:
        base = template
    doc = DocxTemplate(template)
    # context = {'company_name': "World company"}
    pprint(context)
    doc.render(context, env)
    n = base.replace(".docx", "").replace("-template",
                                              "").replace("template", "")
    n = "{}{}.docx".format(data.get("prefix", ""), n)
    target = op.join(TARGET, n)
    doc.save(target)

if __name__=="__main__":
    for template in TEMPLATES:
        t = op.join(DIR, template)
        render(t, data, base=template)
