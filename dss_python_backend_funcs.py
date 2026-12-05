"""مولّد تلقائياً — مكتبة dss_python_backend لـ APL.

مكتبة dss_python_backend للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dss_python_backend، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DSS_PYTHON_BACKEND_FUNCS = {
    "دس_بيثون_باكيند_يفينتس_التدس_بيثون_وتيل_رد_نداء": "dss_python_backend.events.altdss_python_util_callback",
    "دس_بيثون_باكيند_يفينتس_جلب_ماناجير_فور_كتكس": "dss_python_backend.events.get_manager_for_ctx",
    "دس_بيثون_باكيند_يفينتس_يفينت_رد_نداء_ماناجير": "dss_python_backend.events.EventCallbackManager",
    "دس_بيثون_باكيند_يفينتس_يفينت_رد_نداء_ماناجير_ريجيستير_فونك": "dss_python_backend.events.EventCallbackManager.register_func",
    "دس_بيثون_باكيند_يفينتس_يفينت_رد_نداء_ماناجير_هاندل_يفينت": "dss_python_backend.events.EventCallbackManager.handle_event",
    "دس_بيثون_باكيند_يفينتس_يفينت_رد_نداء_ماناجير_ونريجيستير_فونك": "dss_python_backend.events.EventCallbackManager.unregister_func",
    "دس_بيثون_باكيند_يفينتس_يفينت_رد_نداء_ماناجير_ونريجيستير_كل": "dss_python_backend.events.EventCallbackManager.unregister_all",
    "دس_بيثون_باكيند_ينومس_DSS_بروبيرتي_اسم_ستيل": "dss_python_backend.enums.DSSPropertyNameStyle",
    "دس_بيثون_باكيند_ينومس_DSS_ساف_أعلام": "dss_python_backend.enums.DSSSaveFlags",
    "دس_بيثون_باكيند_ينومس_DSS_كومبات_أعلام": "dss_python_backend.enums.DSSCompatFlags",
    "دس_بيثون_باكيند_ينومس_DSS_وبجيكت_أعلام": "dss_python_backend.enums.DSSObjectFlags",
    "دس_بيثون_باكيند_ينومس_OCP_ديف_نوع": "dss_python_backend.enums.OCPDevType",
    "دس_بيثون_باكيند_ينومس_PV_سيستيم_فاريابليس": "dss_python_backend.enums.PVSystemVariables",
    "دس_بيثون_باكيند_ينومس_UPFC_فاريابليس": "dss_python_backend.enums.UPFCVariables",
    "دس_بيثون_باكيند_ينومس_VCCS_نون_RMS_فاريابليس": "dss_python_backend.enums.VCCSNonRMSVariables",
    "دس_بيثون_باكيند_ينومس_Y_ماتريكس_موديس": "dss_python_backend.enums.YMatrixModes",
    "دس_بيثون_باكيند_ينومس_اكتيون_كوديس": "dss_python_backend.enums.ActionCodes",
    "دس_بيثون_باكيند_ينومس_الت_DSS_يفينت": "dss_python_backend.enums.AltDSSEvent",
    "دس_بيثون_باكيند_ينومس_اوتو_أضف_أنواع": "dss_python_backend.enums.AutoAddTypes",
    "دس_بيثون_باكيند_ينومس_جينيراتور_ريجيستيرس": "dss_python_backend.enums.GeneratorRegisters",
    "دس_بيثون_باكيند_ينومس_جينيراتور_ستاتوس": "dss_python_backend.enums.GeneratorStatus",
    "دس_بيثون_باكيند_ينومس_جينيراتور_فاريابليس": "dss_python_backend.enums.GeneratorVariables",
    "دس_بيثون_باكيند_ينومس_حمّل_ستاتوس": "dss_python_backend.enums.LoadStatus",
    "دس_بيثون_باكيند_ينومس_حمّل_موديلس": "dss_python_backend.enums.LoadModels",
    "دس_بيثون_باكيند_ينومس_خيارات": "dss_python_backend.enums.Options",
    "دس_بيثون_باكيند_ينومس_دسجسون_أعلام": "dss_python_backend.enums.DSSJSONFlags",
    "دس_بيثون_باكيند_ينومس_سبارس_سولفير_خيارات": "dss_python_backend.enums.SparseSolverOptions",
    "دس_بيثون_باكيند_ينومس_ستوراج_ستاتيس": "dss_python_backend.enums.StorageStates",
    "دس_بيثون_باكيند_ينومس_ستوراج_فاريابليس": "dss_python_backend.enums.StorageVariables",
    "دس_بيثون_باكيند_ينومس_سطر_ونيتس": "dss_python_backend.enums.LineUnits",
    "دس_بيثون_باكيند_ينومس_سولف_موديس": "dss_python_backend.enums.SolveModes",
    "دس_بيثون_باكيند_ينومس_سولوتيون_الجوريثمس": "dss_python_backend.enums.SolutionAlgorithms",
    "دس_بيثون_باكيند_ينومس_سولوتيون_حمّل_موديلس": "dss_python_backend.enums.SolutionLoadModels",
    "دس_بيثون_باكيند_ينومس_سيتير_أعلام": "dss_python_backend.enums.SetterFlags",
    "دس_بيثون_باكيند_ينومس_عشوائي_موديس": "dss_python_backend.enums.RandomModes",
    "دس_بيثون_باكيند_ينومس_فكسرمس_فاريابليس": "dss_python_backend.enums.VCCSRMSVariables",
    "دس_بيثون_باكيند_ينومس_كاب_كونترول_موديس": "dss_python_backend.enums.CapControlModes",
    "دس_بيثون_باكيند_ينومس_كت_موديلس": "dss_python_backend.enums.CktModels",
    "دس_بيثون_باكيند_ينومس_كور_نوع": "dss_python_backend.enums.CoreType",
    "دس_بيثون_باكيند_ينومس_كونترول_موديس": "dss_python_backend.enums.ControlModes",
    "دس_بيثون_باكيند_ينومس_مونيتور_موديس": "dss_python_backend.enums.MonitorModes",
    "دس_بيثون_باكيند_ينومس_يند_ماتش_012_فاريابليس": "dss_python_backend.enums.IndMach012Variables",
    "دس_بيثون_باكيند_ينومس_ينيرجي_ميتير_ريجيستيرس": "dss_python_backend.enums.EnergyMeterRegisters",
}

DSS_PYTHON_BACKEND_CONSTS = {
    "دس_بيثون_باكيند_ينومس_PV_سيستيم_فاريابليس_DRC": "dss_python_backend.enums.PVSystemVariables.DRC",
    "دس_بيثون_باكيند_ينومس_PV_سيستيم_فاريابليس_VV_DRC": "dss_python_backend.enums.PVSystemVariables.VV_DRC",
    "دس_بيثون_باكيند_ينومس_UPFC_فاريابليس_IUPFC": "dss_python_backend.enums.UPFCVariables.IUPFC",
    "دس_بيثون_باكيند_ينومس_UPFC_فاريابليس_P_UPFC": "dss_python_backend.enums.UPFCVariables.P_UPFC",
    "دس_بيثون_باكيند_ينومس_UPFC_فاريابليس_Q_UPFC": "dss_python_backend.enums.UPFCVariables.Q_UPFC",
    "دس_بيثون_باكيند_ينومس_حمّل_موديلس_CVR": "dss_python_backend.enums.LoadModels.CVR",
    "دس_بيثون_باكيند_ينومس_حمّل_موديلس_ZIPV": "dss_python_backend.enums.LoadModels.ZIPV",
    "دس_بيثون_باكيند_ينومس_سولف_موديس_LD1": "dss_python_backend.enums.SolveModes.LD1",
    "دس_بيثون_باكيند_ينومس_سولف_موديس_LD2": "dss_python_backend.enums.SolveModes.LD2",
    "دس_بيثون_باكيند_ينومس_كاب_كونترول_موديس_KVAR": "dss_python_backend.enums.CapControlModes.KVAR",
    "دس_بيثون_باكيند_ينومس_كاب_كونترول_موديس_PF": "dss_python_backend.enums.CapControlModes.PF",
    "دس_بيثون_باكيند_ينومس_مونيتور_موديس_VI": "dss_python_backend.enums.MonitorModes.VI",
    "دس_بيثون_باكيند_ينومس_يند_ماتش_012_فاريابليس_E1": "dss_python_backend.enums.IndMach012Variables.E1",
}

IMPORT_MODULES = ['dss_python_backend', 'dss_python_backend.enums', 'dss_python_backend.events']
IMPORT_CHECK = r"(?<![\w.])(?:dss_python_backend)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DSS_PYTHON_BACKEND_HELP = [
    "# dss_python_backend - مكتبة dss_python_backend للغة APL",
]

_DSS_PYTHON_BACKEND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dss_python_backend_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DSS_PYTHON_BACKEND_CONSTS:
        return DSS_PYTHON_BACKEND_CONSTS[word]
    if word in DSS_PYTHON_BACKEND_FUNCS:
        return DSS_PYTHON_BACKEND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DSS_PYTHON_BACKEND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DSS_PYTHON_BACKEND_TOKEN.sub(_dss_python_backend_replace, text)
