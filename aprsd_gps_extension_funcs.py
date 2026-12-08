"""مولّد تلقائياً — مكتبة aprsd_gps_extension لـ APL.

مكتبة aprsd_gps_extension للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aprsd_gps_extension، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APRSD_GPS_EXTENSION_FUNCS = {
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_بوسيتيون": "aprsd_gps_extension.gps_processor.Position",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_جلب_سمارت_بيكون_بروسيسور": "aprsd_gps_extension.gps_processor.get_smart_beacon_processor",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_ريسيت_جلوبال_بروسيسور": "aprsd_gps_extension.gps_processor.reset_global_processor",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_سمارت_بيكون_بروسيسور": "aprsd_gps_extension.gps_processor.SmartBeaconProcessor",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_سمارت_بيكون_بروسيسور_ريسيت": "aprsd_gps_extension.gps_processor.SmartBeaconProcessor.reset",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_سمارت_بيكون_بروسيسور_شاولد_بيكون": "aprsd_gps_extension.gps_processor.SmartBeaconProcessor.should_beacon",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_سمارت_بيكون_بروسيسور_هافيرسين_ديستانك_فيت": "aprsd_gps_extension.gps_processor.SmartBeaconProcessor.haversine_distance_feet",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_سمارت_بيكون_بروسيسور_يكستراكت_بوسيتيون": "aprsd_gps_extension.gps_processor.SmartBeaconProcessor.extract_position",
    "ابرسد_جبس_يكستينسيون_جبس_بروسيسور_شاولد_بيكون_بوسيتيون": "aprsd_gps_extension.gps_processor.should_beacon_position",
}

APRSD_GPS_EXTENSION_CONSTS = {
}

IMPORT_MODULES = ['aprsd_gps_extension', 'aprsd_gps_extension.gps_processor']
IMPORT_CHECK = r"(?<![\w.])(?:aprsd_gps_extension)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APRSD_GPS_EXTENSION_HELP = [
    "# aprsd_gps_extension - مكتبة aprsd_gps_extension للغة APL",
]

_APRSD_GPS_EXTENSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aprsd_gps_extension_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APRSD_GPS_EXTENSION_CONSTS:
        return APRSD_GPS_EXTENSION_CONSTS[word]
    if word in APRSD_GPS_EXTENSION_FUNCS:
        return APRSD_GPS_EXTENSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APRSD_GPS_EXTENSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APRSD_GPS_EXTENSION_TOKEN.sub(_aprsd_gps_extension_replace, text)
