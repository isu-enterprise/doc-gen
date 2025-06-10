from docxtpl import DocxTemplate
import os.path as op
from pprint import pprint
import filters

env = filters.install()

DIR = "./respond/template"
TARGET = "./respond/target"

TEMPLATES = ["Отзыв_Руководителя_templ.docx"]

# %%%%%%%%%%%%%%%%%%%

cherkashin = {
    "title": "Черкашин Евгений Александрович",
    "iof": "Е. А. Черкашин",
    "degree": "канд. техн. наук",
    "pos": "доцент"
}

bacheloirECM = {
    "type": {
        "name": "выпускная квалификационная работа",
        "type": "",
    },
    "prog": {
        "title": "программа бакалавриата",
    },
    "title": "Вычислительные машины, комплексы, системы и сети"
}


def spec_09_03_01(prog):
    return {
        "title": "Информатика и вычислительная техника",
        "code": "09-03-01",
        "prog": prog,
    }


ecmb_21_1 = {"title": "ЭВМб-21-1"}

matters = [
    {
        "speciality": spec_09_03_01(bacheloirECM),
        "vkr": {
            "title":
            "Разработка автоматизированной информационной системы для спортивного центра",
            "percent": "95",
        },
        "stud": {
            "fiofull": "Ирдынеева Саяна Александровна",
            "group": ecmb_21_1,
        },
        "sup": cherkashin,
        "resp": {
            "points":
            "отлично",
            "for":
            "На работу ...",
            "result":
            "Основным результатом работы является... Актуальность задачи...",
            "outstanding":
            "Необзодимо подчеркнуть....",
            "char":
            "лаконичностью изложения, логически выверенной системой разделов",
        },
        "date":"«08» июня 2025"
    },
]


def render(template, context=None, base=None):
    if context is None:
        raise ValueError("please, support a context")
    if base is None:
        base = template
    doc = DocxTemplate(template)
    # context = {'company_name': "World company"}
    pprint(context)
    doc.render(context, env)
    n = base.replace(".docx", "").replace("-template",
                                          "").replace("template", "")
    n = "{}{}.docx".format(context.get("prefix", ""), n)
    target = op.join(TARGET, n)
    doc.save(target)


if __name__ == "__main__":
    for template in TEMPLATES:
        t = op.join(DIR, template)
        for d in matters:
            render(t, context=d, base=template)
