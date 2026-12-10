# Auto Emotion: each quoted line of dialogue gets an [emotion:...] tag when the book is parsed
# (lib/classes/emotion_tagger.py, core.get_blocks() / core.filter_blocks()). The classifier is the interludes' multilingual
# zero-shot (NLI) one: no new download when the interludes already use it, about 1.1 GB otherwise. It reads the book in
# its own language and compares it with the English sentences below, like the interludes do.
from lib.conf_models import TTS_ENGINES
from lib.conf_interlude import interlude_classifier_repo, interlude_classifier_languages

emotion_classifier_repo = interlude_classifier_repo
# ISO 639-1 codes the classifier was pretrained on: any other book language gets no tag rather than random ones
emotion_classifier_languages = interlude_classifier_languages
# the engines whose _convert_sml() turns [emotion:...] into a voice setting; the other engines would only ignore the tags
emotion_tag_engines = [TTS_ENGINES['ZONOS2'], TTS_ENGINES['ZONOS3']]
# template, labels and min score were picked on a test set of English, French, German, Spanish, Russian, Chinese and
# Japanese dialogue: with them no plain line ("Pass the salt," he said; questions) got a tag and no tagged line got a
# wrong emotion. Other wordings ("The speaker sounds {}", noun labels like joy/anger, one entailment test per label) tagged
# every question as surprised or mixed fear, disgust and anger up
emotion_hypothesis_template = 'The emotion of this line is {}.'
# label shown to the classifier -> value written in the [emotion:...] tag (TTS_SML['emotion'] values, aliases and maps).
# A label whose value an engine cannot read is not offered to the classifier for that engine (calm: zonos3 only)
emotion_labels = {
    'happy': 'happy',
    'sad': 'sad',
    'angry': 'angry',
    'afraid': 'fear',
    'surprised': 'surprised',
    'disgusted': 'disgust',
    'calm': 'calm',
    'neutral': 'neutral'
}
emotion_neutral_value = 'neutral'
# the winning label's score (all labels sum to 1) needed for a tag: below it the line keeps the plain voice. A missed
# emotion sounds normal, a wrong one does not, so the bar is set where the wrong ones stop
emotion_min_score = 0.5
# tag weight = score * emotion_tag_strength, so a sure 0.9 gives [emotion:angry=0.72]. The Zonos panel's
# emotion strength still multiplies it on top
emotion_tag_strength = 0.8
# quotes shorter than this many letters ("Yes", "Hm") or longer than emotion_max_quote_chars are left untagged:
# too short to judge, or more likely a quoted passage than a line of dialogue
emotion_min_letters = 8
emotion_max_quote_chars = 1500
# characters of the paragraph around a quote given with it ("..." John said angrily): the narration carries most of the cue
emotion_context_chars = 300
emotion_batch_size = 16
