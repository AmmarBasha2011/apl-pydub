Last updated: 2026-12-02

# مكتبة pydub للغة APL

معالجة ملفات الصوت. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydub`.

## التثبيت

```
عمار مكتبة تحميل pydub
```

أو من داخل مشروعك:

```apl
استورد pydub
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydub`، فلازم تكون متسطبة:

```
pip install pydub
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 138، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايدب_اوديو_سيجمينت_اقرأ_واف_اوديو` | `pydub.audio_segment.read_wav_audio` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت` | `pydub.audio_segment.AudioSegment` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ألحق` | `pydub.audio_segment.AudioSegment.append` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_جين` | `pydub.audio_segment.AudioSegment.apply_gain` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_جين_ستيريو` | `pydub.audio_segment.AudioSegment.apply_gain_stereo` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ابلي_مونو_صفّي_إلى_يتش_تشانيل` | `pydub.audio_segment.AudioSegment.apply_mono_filter_to_each_channel` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_احذف_دك_وفسيت` | `pydub.audio_segment.AudioSegment.remove_dc_offset` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_اعكس` | `pydub.audio_segment.AudioSegment.reverse` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_بان` | `pydub.audio_segment.AudioSegment.pan` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_باند_باس_صفّي` | `pydub.audio_segment.AudioSegment.band_pass_filter` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_اري_من_سامبليس` | `pydub.audio_segment.AudioSegment.get_array_of_samples` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_دك_وفسيت` | `pydub.audio_segment.AudioSegment.get_dc_offset` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_عينة_شريحة` | `pydub.audio_segment.AudioSegment.get_sample_slice` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_جلب_فرام` | `pydub.audio_segment.AudioSegment.get_frame` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_سبيدوب` | `pydub.audio_segment.AudioSegment.speedup` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ستريب_سيلينك` | `pydub.audio_segment.AudioSegment.strip_silence` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_سيلينت` | `pydub.audio_segment.AudioSegment.silent` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_تشانيلس` | `pydub.audio_segment.AudioSegment.set_channels` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_عينة_ويدث` | `pydub.audio_segment.AudioSegment.set_sample_width` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ضبط_فرام_معدل` | `pydub.audio_segment.AudioSegment.set_frame_rate` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد` | `pydub.audio_segment.AudioSegment.fade` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد_اوت` | `pydub.audio_segment.AudioSegment.fade_out` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فاد_ين` | `pydub.audio_segment.AudioSegment.fade_in` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فرام_عدد` | `pydub.audio_segment.AudioSegment.frame_count` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_راو` | `pydub.audio_segment.AudioSegment.from_raw` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_فلف` | `pydub.audio_segment.AudioSegment.from_flv` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_مب_3` | `pydub.audio_segment.AudioSegment.from_mp3` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_ملف` | `pydub.audio_segment.AudioSegment.from_file` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_ملف_وسينج_تيمبوراري_فيليس` | `pydub.audio_segment.AudioSegment.from_file_using_temporary_files` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_مونو_اوديوسيجمينتس` | `pydub.audio_segment.AudioSegment.from_mono_audiosegments` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_واف` | `pydub.audio_segment.AudioSegment.from_wav` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_فروم_وج` | `pydub.audio_segment.AudioSegment.from_ogg` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_قسّم_إلى_مونو` | `pydub.audio_segment.AudioSegment.split_to_mono` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_كومبريس_ديناميك_مدى` | `pydub.audio_segment.AudioSegment.compress_dynamic_range` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_لو_باس_صفّي` | `pydub.audio_segment.AudioSegment.low_pass_filter` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_نورماليز` | `pydub.audio_segment.AudioSegment.normalize` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_هيغ_باس_صفّي` | `pydub.audio_segment.AudioSegment.high_pass_filter` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_وفيرلي` | `pydub.audio_segment.AudioSegment.overlay` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يق` | `pydub.audio_segment.AudioSegment.eq` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يكسبورت` | `pydub.audio_segment.AudioSegment.export` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_يمبتي` | `pydub.audio_segment.AudioSegment.empty` | دالة |
| `بايدب_اوديو_سيجمينت_اوديو_سيجمينت_ينفيرت_فاس` | `pydub.audio_segment.AudioSegment.invert_phase` | دالة |
| `بايدب_اوديو_سيجمينت_فيكس_واف_هيديرس` | `pydub.audio_segment.fix_wav_headers` | دالة |
| `بايدب_اوديو_سيجمينت_كلاس_بروبيرتي_ديسكريبتور` | `pydub.audio_segment.ClassPropertyDescriptor` | دالة |
| `بايدب_اوديو_سيجمينت_كلاس_بروبيرتي_ديسكريبتور_سيتير` | `pydub.audio_segment.ClassPropertyDescriptor.setter` | دالة |
| `بايدب_اوديو_سيجمينت_كلاسبروبيرتي` | `pydub.audio_segment.classproperty` | دالة |
| `بايدب_اوديو_سيجمينت_واف_بيانات` | `pydub.audio_segment.WavData` | دالة |
| `بايدب_اوديو_سيجمينت_واف_سوب_مقطع` | `pydub.audio_segment.WavSubChunk` | دالة |
| `بايدب_اوديو_سيجمينت_يكستراكت_واف_هيديرس` | `pydub.audio_segment.extract_wav_headers` | دالة |
| `بايدب_بليباك_بلي` | `pydub.playback.play` | دالة |
| `بايدب_بياوديوب_أضف` | `pydub.pyaudioop.add` | دالة |
| `بايدب_بياوديوب_أقصى` | `pydub.pyaudioop.max` | دالة |
| `بايدب_بياوديوب_ادبكم_2_لين` | `pydub.pyaudioop.adpcm2lin` | دالة |
| `بايدب_بياوديوب_اعكس` | `pydub.pyaudioop.reverse` | دالة |
| `بايدب_بياوديوب_افج` | `pydub.pyaudioop.avg` | دالة |
| `بايدب_بياوديوب_افجب` | `pydub.pyaudioop.avgpp` | دالة |
| `بايدب_بياوديوب_الاو_2_لين` | `pydub.pyaudioop.alaw2lin` | دالة |
| `بايدب_بياوديوب_انحياز` | `pydub.pyaudioop.bias` | دالة |
| `بايدب_بياوديوب_توستيريو` | `pydub.pyaudioop.tostereo` | دالة |
| `بايدب_بياوديوب_تومونو` | `pydub.pyaudioop.tomono` | دالة |
| `بايدب_بياوديوب_جيتسامبل` | `pydub.pyaudioop.getsample` | دالة |
| `بايدب_بياوديوب_خطأ` | `pydub.pyaudioop.error` | دالة |
| `بايدب_بياوديوب_راتيكف` | `pydub.pyaudioop.ratecv` | دالة |
| `بايدب_بياوديوب_رمس` | `pydub.pyaudioop.rms` | دالة |
| `بايدب_بياوديوب_فيندفاكتور` | `pydub.pyaudioop.findfactor` | دالة |
| `بايدب_بياوديوب_فيندفيت` | `pydub.pyaudioop.findfit` | دالة |
| `بايدب_بياوديوب_فيندماكس` | `pydub.pyaudioop.findmax` | دالة |
| `بايدب_بياوديوب_كروس` | `pydub.pyaudioop.cross` | دالة |
| `بايدب_بياوديوب_لين_2_ادبكم` | `pydub.pyaudioop.lin2adpcm` | دالة |
| `بايدب_بياوديوب_لين_2_الاو` | `pydub.pyaudioop.lin2alaw` | دالة |
| `بايدب_بياوديوب_لين_2_لين` | `pydub.pyaudioop.lin2lin` | دالة |
| `بايدب_بياوديوب_لين_2_ولاو` | `pydub.pyaudioop.lin2ulaw` | دالة |
| `بايدب_بياوديوب_ماكسب` | `pydub.pyaudioop.maxpp` | دالة |
| `بايدب_بياوديوب_مول` | `pydub.pyaudioop.mul` | دالة |
| `بايدب_بياوديوب_مينماكس` | `pydub.pyaudioop.minmax` | دالة |
| `بايدب_بياوديوب_ولاو_2_لين` | `pydub.pyaudioop.ulaw2lin` | دالة |
| `بايدب_تسجيل_وتيلس_سجل_سوبروسيس_اوتبوت` | `pydub.logging_utils.log_subprocess_output` | دالة |
| `بايدب_تسجيل_وتيلس_سجل_كونفيرسيون` | `pydub.logging_utils.log_conversion` | دالة |
| `بايدب_جينيراتورس_بولس` | `pydub.generators.Pulse` | دالة |
| `بايدب_جينيراتورس_بولس_جينيرات` | `pydub.generators.Pulse.generate` | دالة |
| `بايدب_جينيراتورس_تريانجل` | `pydub.generators.Triangle` | دالة |
| `بايدب_جينيراتورس_ساوتوث` | `pydub.generators.Sawtooth` | دالة |
| `بايدب_جينيراتورس_ساوتوث_جينيرات` | `pydub.generators.Sawtooth.generate` | دالة |
| `بايدب_جينيراتورس_سكوار` | `pydub.generators.Square` | دالة |
| `بايدب_جينيراتورس_سيجنال_جينيراتور` | `pydub.generators.SignalGenerator` | دالة |
| `بايدب_جينيراتورس_سيجنال_جينيراتور_إلى_اوديو_سيجمينت` | `pydub.generators.SignalGenerator.to_audio_segment` | دالة |
| `بايدب_جينيراتورس_سيجنال_جينيراتور_جينيرات` | `pydub.generators.SignalGenerator.generate` | دالة |
| `بايدب_جينيراتورس_سين` | `pydub.generators.Sine` | دالة |
| `بايدب_جينيراتورس_سين_جينيرات` | `pydub.generators.Sine.generate` | دالة |
| `بايدب_جينيراتورس_وهيت_نويس` | `pydub.generators.WhiteNoise` | دالة |
| `بايدب_جينيراتورس_وهيت_نويس_جينيرات` | `pydub.generators.WhiteNoise.generate` | دالة |
| `بايدب_سيبي_يفيكتس_باند_باس_صفّي` | `pydub.scipy_effects.band_pass_filter` | دالة |
| `بايدب_سيبي_يفيكتس_لو_باس_صفّي` | `pydub.scipy_effects.low_pass_filter` | دالة |
| `بايدب_سيبي_يفيكتس_هيغ_باس_صفّي` | `pydub.scipy_effects.high_pass_filter` | دالة |
| `بايدب_سيبي_يفيكتس_يق` | `pydub.scipy_effects.eq` | دالة |
| `بايدب_سيلينك_ديتيكت_سيلينك` | `pydub.silence.detect_silence` | دالة |
| `بايدب_سيلينك_ديتيكت_ليدينج_سيلينك` | `pydub.silence.detect_leading_silence` | دالة |
| `بايدب_سيلينك_ديتيكت_نونسيلينت` | `pydub.silence.detect_nonsilent` | دالة |
| `بايدب_سيلينك_قسّم_عند_سيلينك` | `pydub.silence.split_on_silence` | دالة |
| `بايدب_وتيلس_جلب_أدنى_أقصى_قيمة` | `pydub.utils.get_min_max_value` | دالة |
| `بايدب_وتيلس_جلب_اري_نوع` | `pydub.utils.get_array_type` | دالة |
| `بايدب_وتيلس_جلب_بروبير_اسم` | `pydub.utils.get_prober_name` | دالة |
| `بايدب_وتيلس_جلب_بلير_اسم` | `pydub.utils.get_player_name` | دالة |
| `بايدب_وتيلس_جلب_سوبورتيد_ديكوديرس` | `pydub.utils.get_supported_decoders` | دالة |
| `بايدب_وتيلس_جلب_سوبورتيد_كوديكس` | `pydub.utils.get_supported_codecs` | دالة |
| `بايدب_وتيلس_جلب_سوبورتيد_ينكوديرس` | `pydub.utils.get_supported_encoders` | دالة |
| `بايدب_وتيلس_جلب_فرام_ويدث` | `pydub.utils.get_frame_width` | دالة |
| `بايدب_وتيلس_جلب_يكسترا_معلومات` | `pydub.utils.get_extra_info` | دالة |
| `بايدب_وتيلس_جلب_ينكودير_اسم` | `pydub.utils.get_encoder_name` | دالة |
| `بايدب_وتيلس_دب_إلى_عشري` | `pydub.utils.db_to_float` | دالة |
| `بايدب_وتيلس_ذاكرة_مؤقتة_كوديكس` | `pydub.utils.cache_codecs` | دالة |
| `بايدب_وتيلس_راتيو_إلى_دب` | `pydub.utils.ratio_to_db` | دالة |
| `بايدب_وتيلس_ريجيستير_بيدوب_يفيكت` | `pydub.utils.register_pydub_effect` | دالة |
| `بايدب_وتيلس_ستيريو_إلى_مس` | `pydub.utils.stereo_to_ms` | دالة |
| `بايدب_وتيلس_فسديكود` | `pydub.utils.fsdecode` | دالة |
| `بايدب_وتيلس_ماك_تشونكس` | `pydub.utils.make_chunks` | دالة |
| `بايدب_وتيلس_مس_إلى_ستيريو` | `pydub.utils.ms_to_stereo` | دالة |
| `بايدب_وتيلس_ميدينفو` | `pydub.utils.mediainfo` | دالة |
| `بايدب_وتيلس_ميدينفو_جسون` | `pydub.utils.mediainfo_json` | دالة |
| `بايدب_وتيلس_وهيتش` | `pydub.utils.which` | دالة |
| `بايدب_يفيكتس_ابلي_جين_ستيريو` | `pydub.effects.apply_gain_stereo` | دالة |
| `بايدب_يفيكتس_ابلي_مونو_صفّي_إلى_يتش_تشانيل` | `pydub.effects.apply_mono_filter_to_each_channel` | دالة |
| `بايدب_يفيكتس_بان` | `pydub.effects.pan` | دالة |
| `بايدب_يفيكتس_سبيدوب` | `pydub.effects.speedup` | دالة |
| `بايدب_يفيكتس_ستريب_سيلينك` | `pydub.effects.strip_silence` | دالة |
| `بايدب_يفيكتس_كومبريس_ديناميك_مدى` | `pydub.effects.compress_dynamic_range` | دالة |
| `بايدب_يفيكتس_لو_باس_صفّي` | `pydub.effects.low_pass_filter` | دالة |
| `بايدب_يفيكتس_نورماليز` | `pydub.effects.normalize` | دالة |
| `بايدب_يفيكتس_هيغ_باس_صفّي` | `pydub.effects.high_pass_filter` | دالة |
| `بايدب_يفيكتس_ينفيرت_فاس` | `pydub.effects.invert_phase` | دالة |
| `بايدب_يكسيبتيونس_بيدوب_استثناء` | `pydub.exceptions.PydubException` | دالة |
| `بايدب_يكسيبتيونس_تو_كثير_ميسينج_فراميس` | `pydub.exceptions.TooManyMissingFrames` | دالة |
| `بايدب_يكسيبتيونس_كاولدنت_ديكود_خطأ` | `pydub.exceptions.CouldntDecodeError` | دالة |
| `بايدب_يكسيبتيونس_كاولدنت_ينكود_خطأ` | `pydub.exceptions.CouldntEncodeError` | دالة |
| `بايدب_يكسيبتيونس_ميسينج_اوديو_باراميتير` | `pydub.exceptions.MissingAudioParameter` | دالة |
| `بايدب_يكسيبتيونس_ينفاليد_ID_3_تاج_فيرسيون` | `pydub.exceptions.InvalidID3TagVersion` | دالة |
| `بايدب_يكسيبتيونس_ينفاليد_تاج` | `pydub.exceptions.InvalidTag` | دالة |
| `بايدب_يكسيبتيونس_ينفاليد_دوراتيون` | `pydub.exceptions.InvalidDuration` | دالة |
| `بايدب_وتيلس_PIPE` | `pydub.utils.PIPE` | ثابت |
