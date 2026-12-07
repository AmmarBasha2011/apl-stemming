"""مولّد تلقائياً — مكتبة stemming لـ APL.

مكتبة stemming للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stemming، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STEMMING_FUNCS = {
    "ستيمينج_بورتير_2_احذف_ينيتيال_ابوستروف": "stemming.porter2.remove_initial_apostrophe",
    "ستيمينج_بورتير_2_جلب_ر_1": "stemming.porter2.get_r1",
    "ستيمينج_بورتير_2_جلب_ر_2": "stemming.porter2.get_r2",
    "ستيمينج_بورتير_2_ستيب_0": "stemming.porter2.step_0",
    "ستيمينج_بورتير_2_ستيب_1_ا": "stemming.porter2.step_1a",
    "ستيمينج_بورتير_2_ستيب_1_ب": "stemming.porter2.step_1b",
    "ستيمينج_بورتير_2_ستيب_1_ب_هيلبير": "stemming.porter2.step_1b_helper",
    "ستيمينج_بورتير_2_ستيب_1_ك": "stemming.porter2.step_1c",
    "ستيمينج_بورتير_2_ستيب_2": "stemming.porter2.step_2",
    "ستيمينج_بورتير_2_ستيب_2_هيلبير": "stemming.porter2.step_2_helper",
    "ستيمينج_بورتير_2_ستيب_3": "stemming.porter2.step_3",
    "ستيمينج_بورتير_2_ستيب_3_هيلبير": "stemming.porter2.step_3_helper",
    "ستيمينج_بورتير_2_ستيب_4": "stemming.porter2.step_4",
    "ستيمينج_بورتير_2_ستيب_5": "stemming.porter2.step_5",
    "ستيمينج_بورتير_2_ستيم": "stemming.porter2.stem",
    "ستيمينج_بورتير_2_كابيتاليز_كونسونانت_يس": "stemming.porter2.capitalize_consonant_ys",
    "ستيمينج_بورتير_2_نهاية_ويث_داوبل": "stemming.porter2.ends_with_double",
    "ستيمينج_بورتير_2_نهاية_ويث_شورت_سيلابل": "stemming.porter2.ends_with_short_syllable",
    "ستيمينج_بورتير_2_نورماليز_يس": "stemming.porter2.normalize_ys",
    "ستيمينج_بورتير_2_هل_شورت_كلمة": "stemming.porter2.is_short_word",
    "ستيمينج_بيسيهوسك_بيك_هوسك_ستيمير": "stemming.paicehusk.PaiceHuskStemmer",
    "ستيمينج_بيسيهوسك_بيك_هوسك_ستيمير_أول_فويل": "stemming.paicehusk.PaiceHuskStemmer.first_vowel",
    "ستيمينج_بيسيهوسك_بيك_هوسك_ستيمير_اقرأ_روليس": "stemming.paicehusk.PaiceHuskStemmer.read_rules",
    "ستيمينج_بيسيهوسك_بيك_هوسك_ستيمير_ستريب_بريفيكس": "stemming.paicehusk.PaiceHuskStemmer.strip_prefix",
    "ستيمينج_بيسيهوسك_بيك_هوسك_ستيمير_ستيم": "stemming.paicehusk.PaiceHuskStemmer.stem",
    "ستيمينج_لوفينس_A": "stemming.lovins.A",
    "ستيمينج_لوفينس_B": "stemming.lovins.B",
    "ستيمينج_لوفينس_C": "stemming.lovins.C",
    "ستيمينج_لوفينس_D": "stemming.lovins.D",
    "ستيمينج_لوفينس_E": "stemming.lovins.E",
    "ستيمينج_لوفينس_F": "stemming.lovins.F",
    "ستيمينج_لوفينس_G": "stemming.lovins.G",
    "ستيمينج_لوفينس_H": "stemming.lovins.H",
    "ستيمينج_لوفينس_I": "stemming.lovins.I",
    "ستيمينج_لوفينس_J": "stemming.lovins.J",
    "ستيمينج_لوفينس_K": "stemming.lovins.K",
    "ستيمينج_لوفينس_L": "stemming.lovins.L",
    "ستيمينج_لوفينس_M": "stemming.lovins.M",
    "ستيمينج_لوفينس_N": "stemming.lovins.N",
    "ستيمينج_لوفينس_O": "stemming.lovins.O",
    "ستيمينج_لوفينس_P": "stemming.lovins.P",
    "ستيمينج_لوفينس_Q": "stemming.lovins.Q",
    "ستيمينج_لوفينس_R": "stemming.lovins.R",
    "ستيمينج_لوفينس_S": "stemming.lovins.S",
    "ستيمينج_لوفينس_T": "stemming.lovins.T",
    "ستيمينج_لوفينس_U": "stemming.lovins.U",
    "ستيمينج_لوفينس_V": "stemming.lovins.V",
    "ستيمينج_لوفينس_W": "stemming.lovins.W",
    "ستيمينج_لوفينس_X": "stemming.lovins.X",
    "ستيمينج_لوفينس_Y": "stemming.lovins.Y",
    "ستيمينج_لوفينس_Z": "stemming.lovins.Z",
    "ستيمينج_لوفينس_ا": "stemming.lovins.a",
    "ستيمينج_لوفينس_احذف_يندينج": "stemming.lovins.remove_ending",
    "ستيمينج_لوفينس_ب": "stemming.lovins.b",
    "ستيمينج_لوفينس_ستيم": "stemming.lovins.stem",
    "ستيمينج_لوفينس_فيكس_يندينج": "stemming.lovins.fix_ending",
    "ستيمينج_لوفينس_ك": "stemming.lovins.c",
}

STEMMING_CONSTS = {
}

IMPORT_MODULES = ['stemming', 'stemming.lovins', 'stemming.paicehusk', 'stemming.porter2']
IMPORT_CHECK = r"(?<![\w.])(?:stemming)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STEMMING_HELP = [
    "# stemming - مكتبة stemming للغة APL",
]

_STEMMING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stemming_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STEMMING_CONSTS:
        return STEMMING_CONSTS[word]
    if word in STEMMING_FUNCS:
        return STEMMING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STEMMING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STEMMING_TOKEN.sub(_stemming_replace, text)
