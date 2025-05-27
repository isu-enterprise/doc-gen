from docxtpl import DocxTemplate
import os.path as op
from pprint import pprint
import filters

env = filters.install()

DIR = "./abroad/"
TARGET = "./target"

TEMPLATES = ["perm-customs-template.docx"]

china = {"abbrev": "КНР",
         "org": {
             "name": "Яньтайский университет",
             "city": "Яньтай",
         }
}

country = china

base_4dep = {
    "name": "Базовый проект отделения 4"
}

matter = {
    "type": "презентация",
    "title": "Заголовок презентации",
    "country": country,
    "vizit_aim": "с целью определения плана дальнейшего сотрудничества",
    "project": base_4dep,
    "pages": "     ",
    "figures": "     "
}

bychkov_present = {
    "type": "презентация",
    "title": "Technologies for digital monitoring and forecasting of the ecological situation of the Baikal natural territory",
    "country": country,
    "vizit_aim": "с целью определения плана дальнейшего сотрудничества",
    "project": base_4dep,
    "pages": "23",
    "figures": "23"
}

cherkashin_present = {
    "type": "презентация",
    "title": "Warehousing and processing analytical, geological, geochemical and biological data",
    "country": country,
    "vizit_aim": "с целью определения плана дальнейшего сотрудничества",
    "project": base_4dep,
    "pages": "25",
    "figures": "25"
}

fedorov_present = {
    "type": "презентация",
    "title": "Сlassification of SENTINEL-2 image series based on neural networks",
    "country": country,
    "vizit_aim": "с целью определения плана дальнейшего сотрудничества",
    "project": base_4dep,
    "pages": "27",
    "figures": "27"
}

cherkashina_present = {
    "type": "презентация",
    "title": "Application of environment data for mathematical modeling of natural processes: staged report",
    "country": country,
    "vizit_aim": "с целью определения плана дальнейшего сотрудничества",
    "project": base_4dep,
    "pages": "15",
    "figures": "15"
}

bychkov = {
    "name": "Бычков Игорь Вячеславович",
    "nameiof": "Игорь Вячеславович Бычков",
    "abbrev": "Бычков И.В.",
    "abbreviof": "И.В. Бычков",
    "degree": "академик",
    "position": "директор"
}

org = {
    "name":
    "Институт динамики ситем и теории управления им. В.М. Матросова Сибирского отделения Российской Академии наук",
    "abbrev": "ИДСТУ СО РАН",
    "director": bychkov,
}

hmelnov = {
    "name": "Хмельнов Алексей Евгеньевич",
    "nameiof": "Алексей Евгеньевич Хмельнов",
    "abbrev": "Хмельнов А.Е.",
    "abbriof": "А.Е. Хмельнов",
    "degree": "канд. техн. наук",
    "position": "зав. отделением",
    # "lab": lab41
}

fereferov = {
    "name": "Фереферов Евгений Сергеевич",
    "nameiof": "Евгений Сергеевич Фереферов",
    "abbrev": "Фереферов Е.С.",
    "abbriof": "Е.С. Фереферов",
    "degree": "канд. техн. наук",
    "position": "уч. секретарь",
    # "lab": lab41
}

dep4 = {
    "head": hmelnov
}

lab41 = {
    "name": "комплексных информационных систем",
    "number": "4.1",
    "abbrev": "Лаб 4.1",
    "org": org,
    "dep": dep4
}

lab42 = {
    "name": "******",
    "number": "4.2",
    "abbrev": "Лаб 4.2",
    "org": org,
    "dep": dep4
}


# %%%%%%%%%%%%%%%%%%%

cherkashin = {
    "name": "Черкашин Евгений Александрович",
    "abbrev": "Черкашин Е.А.",
    "abbriof": "Е.А. Черкашин",
    "degree": "канд. техн. наук",
    "position": "с.н.с.",
    "lab": lab41
}

feoktistov = {
    "name": "Феоктистов Александр Геннадьевич",
    "nameiof": "Александр Геннадьевич Феоктистов",
    "abbrev": "Феоктистов А.Г.",
    "abbriof": "А.Г. Феоктистов",
    "degree": "доктор техн. наук",
    "position": "г.н.с.",
    "lab": lab41
}

yurin = {
    "name": "Юрин Александр Юрьевич",
    "nameiof": "Александр Юрьевич Юрин",
    "abbrev": "Юрин А.Ю.",
    "abbriof": "А.Ю. Юрин",
    "degree": "доктор техн. наук",
    "position": "зав. лаб.",
    "lab": lab42
}

fedorov = {
    "name": "Федоров Роман Константинович",
    "nameiof": "Роман Константинович Федоров",
    "abbrev": "Федоров Р.К.",
    "abbriof": "Р.К. Федоров",
    "degree": "доктор техн. наук",
    "position": "зав. лаб.",
    "lab": lab41
}

zelenova = {"abbriof": "З.Ф. Зеленова"}

pat = {"head": fereferov}

commission = {"head": feoktistov, "inspector": zelenova, "pat": pat}


data_example = {
    "whom": cherkashin,
    "org": org,
    "com": commission,
    "expert": yurin,
    "matter": matter,
    "author": bychkov,
    "country": country,
    "lab": lab41,
    "prefix": "cherk-",
}

matters = [
    # {
    #     "whom": cherkashin,
    #     "org": org,
    #     "com": commission,
    #     "expert": yurin,
    #     "matter": bychkov_present,
    #     "author": bychkov,
    #     "country": country,
    #     "lab": lab41,
    #     "prefix": "iv-",
    # },
    # {
    #     "whom": cherkashin,
    #     "org": org,
    #     "com": commission,
    #     "expert": yurin,
    #     "matter": cherkashin_present,
    #     "author": cherkashin,
    #     "country": country,
    #     "lab": lab41,
    #     "prefix": "ea-",
    # },
    # {
    #     "whom": cherkashin,
    #     "org": org,
    #     "com": commission,
    #     "expert": yurin,
    #     "matter": cherkashina_present,
    #     "author": cherkashin,
    #     "country": country,
    #     "lab": lab41,
    #     "prefix": "tyu-",
    # },
    {
        "whom": fedorov,
        "org": org,
        "com": commission,
        "expert": yurin,
        "matter": fedorov_present,
        "author": fedorov,
        "country": china,
        "lab": lab41,
        "prefix": "frk-",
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
