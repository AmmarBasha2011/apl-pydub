"""مولّد تلقائياً — مكتبة pydub لـ APL.

معالجة ملفات الصوت.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDUB_FUNCS = {
    "بايدب_اوديو_سيجمينت_اقرأ_واف_اوديو": "pydub.audio_segment.read_wav_audio",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت": "pydub.audio_segment.AudioSegment",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ألحق": "pydub.audio_segment.AudioSegment.append",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_جين": "pydub.audio_segment.AudioSegment.apply_gain",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_جين_ستيريو": "pydub.audio_segment.AudioSegment.apply_gain_stereo",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_مونو_صفّي_إلى_يتش_تشانيل": "pydub.audio_segment.AudioSegment.apply_mono_filter_to_each_channel",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_احذف_دك_وفسيت": "pydub.audio_segment.AudioSegment.remove_dc_offset",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_اعكس": "pydub.audio_segment.AudioSegment.reverse",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_بان": "pydub.audio_segment.AudioSegment.pan",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_باند_باس_صفّي": "pydub.audio_segment.AudioSegment.band_pass_filter",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_اري_من_سامبليس": "pydub.audio_segment.AudioSegment.get_array_of_samples",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_دك_وفسيت": "pydub.audio_segment.AudioSegment.get_dc_offset",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_عينة_شريحة": "pydub.audio_segment.AudioSegment.get_sample_slice",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_فرام": "pydub.audio_segment.AudioSegment.get_frame",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_سبيدوب": "pydub.audio_segment.AudioSegment.speedup",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ستريب_سيلينك": "pydub.audio_segment.AudioSegment.strip_silence",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_سيلينت": "pydub.audio_segment.AudioSegment.silent",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_تشانيلس": "pydub.audio_segment.AudioSegment.set_channels",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_عينة_ويدث": "pydub.audio_segment.AudioSegment.set_sample_width",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_فرام_معدل": "pydub.audio_segment.AudioSegment.set_frame_rate",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد": "pydub.audio_segment.AudioSegment.fade",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد_اوت": "pydub.audio_segment.AudioSegment.fade_out",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد_ين": "pydub.audio_segment.AudioSegment.fade_in",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فرام_عدد": "pydub.audio_segment.AudioSegment.frame_count",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_راو": "pydub.audio_segment.AudioSegment.from_raw",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_فلف": "pydub.audio_segment.AudioSegment.from_flv",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_مب_3": "pydub.audio_segment.AudioSegment.from_mp3",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_ملف": "pydub.audio_segment.AudioSegment.from_file",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_ملف_وسينج_تيمبوراري_فيليس": "pydub.audio_segment.AudioSegment.from_file_using_temporary_files",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_مونو_اوديوسيجمينتس": "pydub.audio_segment.AudioSegment.from_mono_audiosegments",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_واف": "pydub.audio_segment.AudioSegment.from_wav",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_وج": "pydub.audio_segment.AudioSegment.from_ogg",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_قسّم_إلى_مونو": "pydub.audio_segment.AudioSegment.split_to_mono",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_كومبريس_ديناميك_مدى": "pydub.audio_segment.AudioSegment.compress_dynamic_range",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_لو_باس_صفّي": "pydub.audio_segment.AudioSegment.low_pass_filter",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_نورماليز": "pydub.audio_segment.AudioSegment.normalize",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_هيغ_باس_صفّي": "pydub.audio_segment.AudioSegment.high_pass_filter",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_وفيرلي": "pydub.audio_segment.AudioSegment.overlay",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يق": "pydub.audio_segment.AudioSegment.eq",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يكسبورت": "pydub.audio_segment.AudioSegment.export",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يمبتي": "pydub.audio_segment.AudioSegment.empty",
    "بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ينفيرت_فاس": "pydub.audio_segment.AudioSegment.invert_phase",
    "بايدب_اوديو_سيجمينت_فيكس_واف_هيديرس": "pydub.audio_segment.fix_wav_headers",
    "بايدب_اوديو_سيجمينت_كلاس_بروبيرتي_ديسكريبتور": "pydub.audio_segment.ClassPropertyDescriptor",
    "بايدب_اوديو_سيجمينت_كلاس_بروبيرتي_ديسكريبتور_سيتير": "pydub.audio_segment.ClassPropertyDescriptor.setter",
    "بايدب_اوديو_سيجمينت_كلاسبروبيرتي": "pydub.audio_segment.classproperty",
    "بايدب_اوديو_سيجمينت_واف_بيانات": "pydub.audio_segment.WavData",
    "بايدب_اوديو_سيجمينت_واف_سوب_مقطع": "pydub.audio_segment.WavSubChunk",
    "بايدب_اوديو_سيجمينت_يكستراكت_واف_هيديرس": "pydub.audio_segment.extract_wav_headers",
    "بايدب_بليباك_بلي": "pydub.playback.play",
    "بايدب_بياوديوب_أضف": "pydub.pyaudioop.add",
    "بايدب_بياوديوب_أقصى": "pydub.pyaudioop.max",
    "بايدب_بياوديوب_ادبكم_2_لين": "pydub.pyaudioop.adpcm2lin",
    "بايدب_بياوديوب_اعكس": "pydub.pyaudioop.reverse",
    "بايدب_بياوديوب_افج": "pydub.pyaudioop.avg",
    "بايدب_بياوديوب_افجب": "pydub.pyaudioop.avgpp",
    "بايدب_بياوديوب_الاو_2_لين": "pydub.pyaudioop.alaw2lin",
    "بايدب_بياوديوب_انحياز": "pydub.pyaudioop.bias",
    "بايدب_بياوديوب_توستيريو": "pydub.pyaudioop.tostereo",
    "بايدب_بياوديوب_تومونو": "pydub.pyaudioop.tomono",
    "بايدب_بياوديوب_جيتسامبل": "pydub.pyaudioop.getsample",
    "بايدب_بياوديوب_خطأ": "pydub.pyaudioop.error",
    "بايدب_بياوديوب_راتيكف": "pydub.pyaudioop.ratecv",
    "بايدب_بياوديوب_رمس": "pydub.pyaudioop.rms",
    "بايدب_بياوديوب_فيندفاكتور": "pydub.pyaudioop.findfactor",
    "بايدب_بياوديوب_فيندفيت": "pydub.pyaudioop.findfit",
    "بايدب_بياوديوب_فيندماكس": "pydub.pyaudioop.findmax",
    "بايدب_بياوديوب_كروس": "pydub.pyaudioop.cross",
    "بايدب_بياوديوب_لين_2_ادبكم": "pydub.pyaudioop.lin2adpcm",
    "بايدب_بياوديوب_لين_2_الاو": "pydub.pyaudioop.lin2alaw",
    "بايدب_بياوديوب_لين_2_لين": "pydub.pyaudioop.lin2lin",
    "بايدب_بياوديوب_لين_2_ولاو": "pydub.pyaudioop.lin2ulaw",
    "بايدب_بياوديوب_ماكسب": "pydub.pyaudioop.maxpp",
    "بايدب_بياوديوب_مول": "pydub.pyaudioop.mul",
    "بايدب_بياوديوب_مينماكس": "pydub.pyaudioop.minmax",
    "بايدب_بياوديوب_ولاو_2_لين": "pydub.pyaudioop.ulaw2lin",
    "بايدب_تسجيل_وتيلس_سجل_سوبروسيس_اوتبوت": "pydub.logging_utils.log_subprocess_output",
    "بايدب_تسجيل_وتيلس_سجل_كونفيرسيون": "pydub.logging_utils.log_conversion",
    "بايدب_جينيراتورس_بولس": "pydub.generators.Pulse",
    "بايدب_جينيراتورس_بولس_جينيرات": "pydub.generators.Pulse.generate",
    "بايدب_جينيراتورس_تريانجل": "pydub.generators.Triangle",
    "بايدب_جينيراتورس_ساوتوث": "pydub.generators.Sawtooth",
    "بايدب_جينيراتورس_ساوتوث_جينيرات": "pydub.generators.Sawtooth.generate",
    "بايدب_جينيراتورس_سكوار": "pydub.generators.Square",
    "بايدب_جينيراتورس_سيجنال_جينيراتور": "pydub.generators.SignalGenerator",
    "بايدب_جينيراتورس_سيجنال_جينيراتور_إلى_اوديو_سيجمينت": "pydub.generators.SignalGenerator.to_audio_segment",
    "بايدب_جينيراتورس_سيجنال_جينيراتور_جينيرات": "pydub.generators.SignalGenerator.generate",
    "بايدب_جينيراتورس_سين": "pydub.generators.Sine",
    "بايدب_جينيراتورس_سين_جينيرات": "pydub.generators.Sine.generate",
    "بايدب_جينيراتورس_وهيت_نويس": "pydub.generators.WhiteNoise",
    "بايدب_جينيراتورس_وهيت_نويس_جينيرات": "pydub.generators.WhiteNoise.generate",
    "بايدب_سيبي_يفيكتس_باند_باس_صفّي": "pydub.scipy_effects.band_pass_filter",
    "بايدب_سيبي_يفيكتس_لو_باس_صفّي": "pydub.scipy_effects.low_pass_filter",
    "بايدب_سيبي_يفيكتس_هيغ_باس_صفّي": "pydub.scipy_effects.high_pass_filter",
    "بايدب_سيبي_يفيكتس_يق": "pydub.scipy_effects.eq",
    "بايدب_سيلينك_ديتيكت_سيلينك": "pydub.silence.detect_silence",
    "بايدب_سيلينك_ديتيكت_ليدينج_سيلينك": "pydub.silence.detect_leading_silence",
    "بايدب_سيلينك_ديتيكت_نونسيلينت": "pydub.silence.detect_nonsilent",
    "بايدب_سيلينك_قسّم_عند_سيلينك": "pydub.silence.split_on_silence",
    "بايدب_وتيلس_جلب_أدنى_أقصى_قيمة": "pydub.utils.get_min_max_value",
    "بايدب_وتيلس_جلب_اري_نوع": "pydub.utils.get_array_type",
    "بايدب_وتيلس_جلب_بروبير_اسم": "pydub.utils.get_prober_name",
    "بايدب_وتيلس_جلب_بلير_اسم": "pydub.utils.get_player_name",
    "بايدب_وتيلس_جلب_سوبورتيد_ديكوديرس": "pydub.utils.get_supported_decoders",
    "بايدب_وتيلس_جلب_سوبورتيد_كوديكس": "pydub.utils.get_supported_codecs",
    "بايدب_وتيلس_جلب_سوبورتيد_ينكوديرس": "pydub.utils.get_supported_encoders",
    "بايدب_وتيلس_جلب_فرام_ويدث": "pydub.utils.get_frame_width",
    "بايدب_وتيلس_جلب_يكسترا_معلومات": "pydub.utils.get_extra_info",
    "بايدب_وتيلس_جلب_ينكودير_اسم": "pydub.utils.get_encoder_name",
    "بايدب_وتيلس_دب_إلى_عشري": "pydub.utils.db_to_float",
    "بايدب_وتيلس_ذاكرة_مؤقتة_كوديكس": "pydub.utils.cache_codecs",
    "بايدب_وتيلس_راتيو_إلى_دب": "pydub.utils.ratio_to_db",
    "بايدب_وتيلس_ريجيستير_بيدوب_يفيكت": "pydub.utils.register_pydub_effect",
    "بايدب_وتيلس_ستيريو_إلى_مس": "pydub.utils.stereo_to_ms",
    "بايدب_وتيلس_فسديكود": "pydub.utils.fsdecode",
    "بايدب_وتيلس_ماك_تشونكس": "pydub.utils.make_chunks",
    "بايدب_وتيلس_مس_إلى_ستيريو": "pydub.utils.ms_to_stereo",
    "بايدب_وتيلس_ميدينفو": "pydub.utils.mediainfo",
    "بايدب_وتيلس_ميدينفو_جسون": "pydub.utils.mediainfo_json",
    "بايدب_وتيلس_وهيتش": "pydub.utils.which",
    "بايدب_يفيكتس_ابلي_جين_ستيريو": "pydub.effects.apply_gain_stereo",
    "بايدب_يفيكتس_ابلي_مونو_صفّي_إلى_يتش_تشانيل": "pydub.effects.apply_mono_filter_to_each_channel",
    "بايدب_يفيكتس_بان": "pydub.effects.pan",
    "بايدب_يفيكتس_سبيدوب": "pydub.effects.speedup",
    "بايدب_يفيكتس_ستريب_سيلينك": "pydub.effects.strip_silence",
    "بايدب_يفيكتس_كومبريس_ديناميك_مدى": "pydub.effects.compress_dynamic_range",
    "بايدب_يفيكتس_لو_باس_صفّي": "pydub.effects.low_pass_filter",
    "بايدب_يفيكتس_نورماليز": "pydub.effects.normalize",
    "بايدب_يفيكتس_هيغ_باس_صفّي": "pydub.effects.high_pass_filter",
    "بايدب_يفيكتس_ينفيرت_فاس": "pydub.effects.invert_phase",
    "بايدب_يكسيبتيونس_بيدوب_استثناء": "pydub.exceptions.PydubException",
    "بايدب_يكسيبتيونس_تو_كثير_ميسينج_فراميس": "pydub.exceptions.TooManyMissingFrames",
    "بايدب_يكسيبتيونس_كاولدنت_ديكود_خطأ": "pydub.exceptions.CouldntDecodeError",
    "بايدب_يكسيبتيونس_كاولدنت_ينكود_خطأ": "pydub.exceptions.CouldntEncodeError",
    "بايدب_يكسيبتيونس_ميسينج_اوديو_باراميتير": "pydub.exceptions.MissingAudioParameter",
    "بايدب_يكسيبتيونس_ينفاليد_ID_3_تاج_فيرسيون": "pydub.exceptions.InvalidID3TagVersion",
    "بايدب_يكسيبتيونس_ينفاليد_تاج": "pydub.exceptions.InvalidTag",
    "بايدب_يكسيبتيونس_ينفاليد_دوراتيون": "pydub.exceptions.InvalidDuration",
}

PYDUB_CONSTS = {
    "بايدب_وتيلس_PIPE": "pydub.utils.PIPE",
}

IMPORT_MODULES = ['pydub', 'pydub.audio_segment', 'pydub.effects', 'pydub.exceptions', 'pydub.generators', 'pydub.logging_utils', 'pydub.playback', 'pydub.pyaudioop', 'pydub.scipy_effects', 'pydub.silence', 'pydub.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pydub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDUB_HELP = [
    "# pydub - معالجة ملفات الصوت",
]

_PYDUB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydub_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDUB_CONSTS:
        return PYDUB_CONSTS[word]
    if word in PYDUB_FUNCS:
        return PYDUB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDUB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDUB_TOKEN.sub(_pydub_replace, text)
