"""مولّد تلقائياً — مكتبة pydevicetree لـ APL.

مكتبة pydevicetree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydevicetree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDEVICETREE_FUNCS = {
    "بيديفيسيتري_است_بروبيرتي_بروبيرتي": "pydevicetree.ast.property.Property",
    "بيديفيسيتري_است_بروبيرتي_بروبيرتي_إلى_دتس": "pydevicetree.ast.property.Property.to_dts",
    "بيديفيسيتري_است_بروبيرتي_بروبيرتي_فروم_دتس": "pydevicetree.ast.property.Property.from_dts",
    "بيديفيسيتري_است_بروبيرتي_بروبيرتي_قيم": "pydevicetree.ast.property.PropertyValues",
    "بيديفيسيتري_است_بروبيرتي_بروبيرتي_قيم_إلى_دتس": "pydevicetree.ast.property.PropertyValues.to_dts",
    "بيديفيسيتري_است_بروبيرتي_بيتيسترينج": "pydevicetree.ast.property.Bytestring",
    "بيديفيسيتري_است_بروبيرتي_بيتيسترينج_إلى_دتس": "pydevicetree.ast.property.Bytestring.to_dts",
    "بيديفيسيتري_است_بروبيرتي_ريج_اري": "pydevicetree.ast.property.RegArray",
    "بيديفيسيتري_است_بروبيرتي_ريج_اري_جلب_حسب_اسم": "pydevicetree.ast.property.RegArray.get_by_name",
    "بيديفيسيتري_است_بروبيرتي_سيل_اري": "pydevicetree.ast.property.CellArray",
    "بيديفيسيتري_است_بروبيرتي_سيل_اري_إلى_دتس": "pydevicetree.ast.property.CellArray.to_dts",
    "بيديفيسيتري_است_بروبيرتي_مدى_اري": "pydevicetree.ast.property.RangeArray",
    "بيديفيسيتري_است_بروبيرتي_نص_قائمة": "pydevicetree.ast.property.StringList",
    "بيديفيسيتري_است_بروبيرتي_نص_قائمة_إلى_دتس": "pydevicetree.ast.property.StringList.to_dts",
    "بيديفيسيتري_است_ديريكتيف_ديريكتيف": "pydevicetree.ast.directive.Directive",
    "بيديفيسيتري_است_ديريكتيف_ديريكتيف_إلى_دتس": "pydevicetree.ast.directive.Directive.to_dts",
    "بيديفيسيتري_است_ريفيرينك_ريفيرينك": "pydevicetree.ast.reference.Reference",
    "بيديفيسيتري_است_ريفيرينك_ريفيرينك_إلى_دتس": "pydevicetree.ast.reference.Reference.to_dts",
    "بيديفيسيتري_است_ريفيرينك_لابيل": "pydevicetree.ast.reference.Label",
    "بيديفيسيتري_است_ريفيرينك_لابيل_إلى_دتس": "pydevicetree.ast.reference.Label.to_dts",
    "بيديفيسيتري_است_ريفيرينك_لابيل_ريفيرينك": "pydevicetree.ast.reference.LabelReference",
    "بيديفيسيتري_است_ريفيرينك_لابيل_ريفيرينك_إلى_دتس": "pydevicetree.ast.reference.LabelReference.to_dts",
    "بيديفيسيتري_است_ريفيرينك_مسار": "pydevicetree.ast.reference.Path",
    "بيديفيسيتري_است_ريفيرينك_مسار_إلى_دتس": "pydevicetree.ast.reference.Path.to_dts",
    "بيديفيسيتري_است_ريفيرينك_مسار_ريبلاك": "pydevicetree.ast.reference.Path.replace",
    "بيديفيسيتري_است_ريفيرينك_مسار_ريفيرينك": "pydevicetree.ast.reference.PathReference",
    "بيديفيسيتري_است_ريفيرينك_مسار_ريفيرينك_إلى_دتس": "pydevicetree.ast.reference.PathReference.to_dts",
    "بيديفيسيتري_است_نود_ديفيسيتري": "pydevicetree.ast.node.Devicetree",
    "بيديفيسيتري_است_نود_ديفيسيتري_إلى_دتس": "pydevicetree.ast.node.Devicetree.to_dts",
    "بيديفيسيتري_است_نود_ديفيسيتري_الياسيس": "pydevicetree.ast.node.Devicetree.aliases",
    "بيديفيسيتري_است_نود_ديفيسيتري_بارس_ملف": "pydevicetree.ast.node.Devicetree.parseFile",
    "بيديفيسيتري_است_نود_ديفيسيتري_تشوسين": "pydevicetree.ast.node.Devicetree.chosen",
    "بيديفيسيتري_است_نود_ديفيسيتري_جلب_حسب_مسار": "pydevicetree.ast.node.Devicetree.get_by_path",
    "بيديفيسيتري_است_نود_ديفيسيتري_روت": "pydevicetree.ast.node.Devicetree.root",
    "بيديفيسيتري_است_نود_ديفيسيتري_فروم_دتس": "pydevicetree.ast.node.Devicetree.from_dts",
    "بيديفيسيتري_است_نود_ديفيسيتري_كل_نوديس": "pydevicetree.ast.node.Devicetree.all_nodes",
    "بيديفيسيتري_است_نود_نود": "pydevicetree.ast.node.Node",
    "بيديفيسيتري_است_نود_نود_أضف_تشيلد": "pydevicetree.ast.node.Node.add_child",
    "بيديفيسيتري_است_نود_نود_إلى_دتس": "pydevicetree.ast.node.Node.to_dts",
    "بيديفيسيتري_است_نود_نود_احذف_تشيلد": "pydevicetree.ast.node.Node.remove_child",
    "بيديفيسيتري_است_نود_نود_ادريس_سيلس": "pydevicetree.ast.node.Node.address_cells",
    "بيديفيسيتري_است_نود_نود_تشيلد_نوديس": "pydevicetree.ast.node.Node.child_nodes",
    "بيديفيسيتري_است_نود_نود_جلب_حسب_ريفيرينك": "pydevicetree.ast.node.Node.get_by_reference",
    "بيديفيسيتري_است_نود_نود_جلب_حسب_لابيل": "pydevicetree.ast.node.Node.get_by_label",
    "بيديفيسيتري_است_نود_نود_جلب_حسب_مسار": "pydevicetree.ast.node.Node.get_by_path",
    "بيديفيسيتري_است_نود_نود_جلب_رانجيس": "pydevicetree.ast.node.Node.get_ranges",
    "بيديفيسيتري_است_نود_نود_جلب_ريج": "pydevicetree.ast.node.Node.get_reg",
    "بيديفيسيتري_است_نود_نود_جلب_فيلد": "pydevicetree.ast.node.Node.get_field",
    "بيديفيسيتري_است_نود_نود_جلب_فيلدس": "pydevicetree.ast.node.Node.get_fields",
    "بيديفيسيتري_است_نود_نود_جلب_مسار": "pydevicetree.ast.node.Node.get_path",
    "بيديفيسيتري_است_نود_نود_حجم_سيلس": "pydevicetree.ast.node.Node.size_cells",
    "بيديفيسيتري_است_نود_نود_ريفيرينك": "pydevicetree.ast.node.NodeReference",
    "بيديفيسيتري_است_نود_نود_ريفيرينك_إلى_دتس": "pydevicetree.ast.node.NodeReference.to_dts",
    "بيديفيسيتري_است_نود_نود_ريفيرينك_ريسولف_ريفيرينك": "pydevicetree.ast.node.NodeReference.resolve_reference",
    "بيديفيسيتري_است_نود_نود_صفّي": "pydevicetree.ast.node.Node.filter",
    "بيديفيسيتري_است_نود_نود_طابق": "pydevicetree.ast.node.Node.match",
    "بيديفيسيتري_است_نود_نود_فروم_دتس": "pydevicetree.ast.node.Node.from_dts",
    "بيديفيسيتري_است_نود_نود_ميرج": "pydevicetree.ast.node.Node.merge",
    "بيديفيسيتري_است_نود_نود_ميرج_تري": "pydevicetree.ast.node.Node.merge_tree",
    "بيديفيسيتري_است_هيلبيرس_فورمات_ليفيل": "pydevicetree.ast.helpers.formatLevel",
    "بيديفيسيتري_است_هيلبيرس_وراب_سترينجس": "pydevicetree.ast.helpers.wrapStrings",
    "بيديفيسيتري_ساورك_بارسير_بارس_بروبيرتي": "pydevicetree.source.parser.parseProperty",
    "بيديفيسيتري_ساورك_بارسير_بارس_تري": "pydevicetree.source.parser.parseTree",
    "بيديفيسيتري_ساورك_بارسير_بارس_نود": "pydevicetree.source.parser.parseNode",
    "بيديفيسيتري_ساورك_بارسير_بارس_يليمينتس": "pydevicetree.source.parser.parseElements",
    "بيديفيسيتري_ساورك_بارسير_بارينت_نوديس": "pydevicetree.source.parser.parentNodes",
    "بيديفيسيتري_ساورك_بارسير_برينت_تري": "pydevicetree.source.parser.printTree",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_بروبيرتي_اسيجنمينت": "pydevicetree.source.parser.transformPropertyAssignment",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_بروبيرتي_قيم": "pydevicetree.source.parser.transformPropertyValues",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_بيتيسترينج": "pydevicetree.source.parser.transformBytestring",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_تيرناري": "pydevicetree.source.parser.transformTernary",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_ديريكتيف": "pydevicetree.source.parser.transformDirective",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_ريفيرينك": "pydevicetree.source.parser.transformReference",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_سيل_اري": "pydevicetree.source.parser.transformCellArray",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_لابيل": "pydevicetree.source.parser.transformLabel",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_لابيل_ريفيرينك": "pydevicetree.source.parser.transformLabelReference",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_مسار": "pydevicetree.source.parser.transformPath",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_مسار_ريفيرينك": "pydevicetree.source.parser.transformPathReference",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_نص_قائمة": "pydevicetree.source.parser.transformStringList",
    "بيديفيسيتري_ساورك_بارسير_ترانسفورم_نود": "pydevicetree.source.parser.transformNode",
    "بيديفيسيتري_ساورك_بارسير_ريكورس_تضمين_فيليس": "pydevicetree.source.parser.recurseIncludeFiles",
    "بيديفيسيتري_ساورك_بارسير_يفالوات_اريث_يكسبر": "pydevicetree.source.parser.evaluateArithExpr",
}

PYDEVICETREE_CONSTS = {
    "بيديفيسيتري_ساورك_جرامار_ENV_CACHE_خيار": "pydevicetree.source.grammar.ENV_CACHE_OPTION",
}

IMPORT_MODULES = ['pydevicetree', 'pydevicetree.ast.directive', 'pydevicetree.ast.helpers', 'pydevicetree.ast.node', 'pydevicetree.ast.property', 'pydevicetree.ast.reference', 'pydevicetree.source.grammar', 'pydevicetree.source.parser']
IMPORT_CHECK = r"(?<![\w.])(?:pydevicetree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDEVICETREE_HELP = [
    "# pydevicetree - مكتبة pydevicetree للغة APL",
]

_PYDEVICETREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydevicetree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDEVICETREE_CONSTS:
        return PYDEVICETREE_CONSTS[word]
    if word in PYDEVICETREE_FUNCS:
        return PYDEVICETREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDEVICETREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDEVICETREE_TOKEN.sub(_pydevicetree_replace, text)
