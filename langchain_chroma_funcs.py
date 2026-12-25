"""مولّد تلقائياً — مكتبة langchain_chroma لـ APL.

مكتبة langchain_chroma للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_chroma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_CHROMA_FUNCS = {
    "مكتبة_فيكتورستوريس_تشروما": "langchain_chroma.vectorstores.Chroma",
    "مكتبة_فيكتورستوريس_تشروما_أضف_تيكستس": "langchain_chroma.vectorstores.Chroma.add_texts",
    "مكتبة_فيكتورستوريس_تشروما_أضف_يماجيس": "langchain_chroma.vectorstores.Chroma.add_images",
    "مكتبة_فيكتورستوريس_تشروما_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_chroma.vectorstores.Chroma.max_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_تشروما_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_chroma.vectorstores.Chroma.max_marginal_relevance_search_by_vector",
    "مكتبة_فيكتورستوريس_تشروما_احذف": "langchain_chroma.vectorstores.Chroma.delete",
    "مكتبة_فيكتورستوريس_تشروما_احذف_كوليكتيون": "langchain_chroma.vectorstores.Chroma.delete_collection",
    "مكتبة_فيكتورستوريس_تشروما_جلب": "langchain_chroma.vectorstores.Chroma.get",
    "مكتبة_فيكتورستوريس_تشروما_جلب_حسب_يدس": "langchain_chroma.vectorstores.Chroma.get_by_ids",
    "مكتبة_فيكتورستوريس_تشروما_حدّث_دوكومينت": "langchain_chroma.vectorstores.Chroma.update_document",
    "مكتبة_فيكتورستوريس_تشروما_حدّث_دوكومينتس": "langchain_chroma.vectorstores.Chroma.update_documents",
    "مكتبة_فيكتورستوريس_تشروما_ريسيت_كوليكتيون": "langchain_chroma.vectorstores.Chroma.reset_collection",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش": "langchain_chroma.vectorstores.Chroma.similarity_search",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_chroma.vectorstores.Chroma.similarity_search_by_vector",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_حسب_فيكتور_ويث_ريليفانك_سكوريس": "langchain_chroma.vectorstores.Chroma.similarity_search_by_vector_with_relevance_scores",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_حسب_يماج": "langchain_chroma.vectorstores.Chroma.similarity_search_by_image",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_حسب_يماج_ويث_ريليفانك_سكور": "langchain_chroma.vectorstores.Chroma.similarity_search_by_image_with_relevance_score",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_ويث_سكور": "langchain_chroma.vectorstores.Chroma.similarity_search_with_score",
    "مكتبة_فيكتورستوريس_تشروما_سيميلاريتي_سيرتش_ويث_فيكتورس": "langchain_chroma.vectorstores.Chroma.similarity_search_with_vectors",
    "مكتبة_فيكتورستوريس_تشروما_فروم_تيكستس": "langchain_chroma.vectorstores.Chroma.from_texts",
    "مكتبة_فيكتورستوريس_تشروما_فروم_دوكومينتس": "langchain_chroma.vectorstores.Chroma.from_documents",
    "مكتبة_فيكتورستوريس_تشروما_فورك": "langchain_chroma.vectorstores.Chroma.fork",
    "مكتبة_فيكتورستوريس_تشروما_هيبريد_سيرتش": "langchain_chroma.vectorstores.Chroma.hybrid_search",
    "مكتبة_فيكتورستوريس_تشروما_ينكود_يماج": "langchain_chroma.vectorstores.Chroma.encode_image",
    "مكتبة_فيكتورستوريس_كوسين_سيميلاريتي": "langchain_chroma.vectorstores.cosine_similarity",
    "مكتبة_فيكتورستوريس_ماكسيمال_مارجينال_ريليفانك": "langchain_chroma.vectorstores.maximal_marginal_relevance",
}

LANGCHAIN_CHROMA_CONSTS = {
    "مكتبة_فيكتورستوريس_TYPE_تشيكينج": "langchain_chroma.vectorstores.TYPE_CHECKING",
    "مكتبة_فيكتورستوريس_افتراضي_K": "langchain_chroma.vectorstores.DEFAULT_K",
}

IMPORT_MODULES = ['langchain_chroma', 'langchain_chroma.vectorstores']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_chroma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_CHROMA_HELP = [
    "# langchain_chroma - مكتبة langchain_chroma للغة APL",
]

_LANGCHAIN_CHROMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_chroma_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_CHROMA_CONSTS:
        return LANGCHAIN_CHROMA_CONSTS[word]
    if word in LANGCHAIN_CHROMA_FUNCS:
        return LANGCHAIN_CHROMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_CHROMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_CHROMA_TOKEN.sub(_langchain_chroma_replace, text)
