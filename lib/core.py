# NOTE!!NOTE!!!NOTE!!NOTE!!!NOTE!!NOTE!!!NOTE!!NOTE!!!
# THE WORD "CHAPTER" IN THE CODE DOES NOT MEAN
# IT'S THE REAL CHAPTER OF THE EBOOK SINCE NO STANDARDS
# ARE DEFINING A CHAPTER ON .EPUB FORMAT. THE WORD "BLOCK"
# IS USED TO PRINT IT OUT TO THE TERMINAL, AND "CHAPTER" TO THE CODE
# WHICH IS LESS GENERIC FOR THE DEVELOPERS

import argparse, asyncio, csv, difflib, errno, fnmatch, sqlite3, hashlib, io, json, math, os, gc
import functools, random, shutil, subprocess, sys, tempfile, threading, time, uvicorn, copy, base64, posixpath
import traceback, socket, unicodedata, codecs, urllib.request, uuid, zipfile, zlib, mmap, multiprocessing, ipaddress, platform
import ebooklib, psutil, requests, stanza, importlib, queue, pykakasi
import regex as re, gradio as gr

from typing import Any, Callable, Generator, Dict
from PIL import Image, ImageSequence
from tqdm import tqdm
from bs4 import BeautifulSoup, NavigableString, Tag
from collections import Counter
from collections.abc import MutableMapping
from datetime import datetime
from ebooklib import epub
from ebooklib.epub import EpubBook
from ebooklib.epub import EpubHtml
from glob import glob
from iso639 import Lang
from markdown import markdown
from multiprocessing import Pool, cpu_count
from multiprocessing import Manager, Event
from multiprocessing.managers import DictProxy, ListProxy, SyncManager
from stanza.pipeline.core import Pipeline, DownloadMethod
from num2words2 import num2words as num2words2
from pathlib import Path
from PIL import Image
from pydub import AudioSegment
from pydub.utils import mediainfo
from queue import Queue, Empty
from types import MappingProxyType
from langdetect import detect
from unidecode import unidecode
from urllib.parse import unquote
from phonemizer import phonemize
from pypinyin import pinyin, Style

from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.bug_reporter import bug_reporter
from lib.classes.vram_detector import VRAMDetector
from lib.classes.voice_extractor import VoiceExtractor, delete_stale_voice_scratch
from lib.classes.non_text_filter import NonTextFilter
#from lib.classes.redirect_console import RedirectConsole
from lib.classes.argos_translator import ArgosTranslator
from lib.classes.tts_manager import TTSManager
from lib.classes.models_storage import disk_full, models_retry, models_used, stanza_dir
from lib.classes.tts_engines.common.audio import get_audiolist_duration, get_audio_duration
from lib.classes.tts_engines.common.utils import build_vtt_file, format_timestamp, gpu_fault, gpu_fault_alert, is_block_spoken, out_of_memory, XttsVoiceConverter
from lib.classes.tts_engines.common.preset_loader import load_engine_presets

from lib import *
from lib.conf import no_proxy_host, cuda_archs_cover, gpu_unusable_flags
from lib.lang import legends, legends_langs, legends_iso1, ui_language, system_language

#import logging
#logging.basicConfig(
#    level=logging.INFO, # DEBUG for more verbosity
#    format="%(asctime)s [%(levelname)s] %(message)s"
#)

context = None
context_tracker = None
active_sessions = None

status_tags = {
    "OVERRIDE": "override",
    "DELETION": "deletion",
    "READY": "ready",
    "EDIT": "edit",
    "SKIP": "skip",
    "SWITCH": "switch",
    "CONVERTING": "converting",
    "END": "end",
    "DISCONNECTED": "disconnected"
}

ebook_modes = {
    "SINGLE": "single",
    "DIRECTORY": "directory",
    "TEXT": "text"
}

save_session_keys_except = [
    'blocks_orig',
    'blocks_saved',
    'blocks_current',
    # the voices a block may play (lib/gradio.py _block_voice_file()): built by the server only, never sent to the browser
    # nor taken back from it, a list restored from the browser would serve any file it names
    'voice_options'
]

file_prefixes = {
    "clone": "__",
    "saved": "__saved_",
    'current': "__current_"
}

footnote_markup = {
    # in-text markers: epub3, dpub-aria, generic, calibre docx, pandoc/python-markdown, sphinx, indesign, libreoffice, ms word, google docs, mediawiki
    "REF": ', '.join([
        '[epub\\:type~="noteref"]', '[role~="doc-noteref"]',
        'a.footnote', 'a.endnote', 'a.noteref', 'a.footnote-ref',
        'a.footnote-reference',
        'a._idFootnoteLink', 'a._idEndnoteLink',
        'a.sdfootnoteanc', 'a.sdendnoteanc',
        'a[style*="mso-footnote-id"]', 'a[style*="mso-endnote-id"]',
        'a[id^="ftnt_ref"]',
        'sup.reference'
    ]),
    # note bodies: epub3 (+ deprecated rearnote), dpub-aria, generic, pandoc/python-markdown/sphinx/calibre docx, indesign, libreoffice, ms word, mediawiki
    "BODY": ', '.join([
        '[epub\\:type~="footnote"]', '[epub\\:type~="footnotes"]', '[epub\\:type~="endnote"]', '[epub\\:type~="endnotes"]',
        '[epub\\:type~="rearnote"]', '[epub\\:type~="rearnotes"]', '[epub\\:type~="backlink"]',
        '[role~="doc-footnote"]', '[role~="doc-endnote"]', '[role~="doc-endnotes"]', '[role~="doc-backlink"]',
        '.footnote', '.footnotes', '.endnote', '.endnotes',
        '.footnote-list', '.footnote-back', '.footnote-backref', '.notes-header',
        '._idFootnotes', '._idFootnote', '._idEndnotes', '._idEndnote',
        'div[id^="sdfootnote"]', 'div[id^="sdendnote"]',
        'div[style*="mso-element:footnote"]', 'div[style*="mso-element:endnote"]',
        'ol.references', '.reflist', '.mw-references-wrap'
    ]),
    # containers a note reached only through its noteref href can live in
    "BLOCK": ['p', 'li', 'dd', 'dt', 'dl', 'aside', 'div', 'blockquote']
}

footnote_marker_re = re.compile(r'^[\[\(]?(?:\d{1,4}|[a-z]{1,2}|[ivxlc]{1,6}|[*†‡§¶#]{1,3})[\]\)]?\.?$', re.IGNORECASE)
footnote_href_re = re.compile(r'#[^#]*(?:note|fn|ftn|edn)', re.IGNORECASE)
# a number token: digits joined by "." or "," (arabic ٫ or ٬) or by a space (or NBSP) only when a 3 digits group follows, i.e. 1 234
number_token_pattern = r'\d+(?:(?:[.,٫٬]|[ \u00A0\u202F](?=\d{3}(?!\d)))\d+)*'
# word chars that cannot touch a number, CJK scripts excluded as they never put spaces around numbers
number_glue_class = r'[^\W\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}]'
# a number with separators is one behind letters too (Rp25.000, v2.0, و٢٬٥٠٠), its first digits were left otherwise: Rp25.zero.
# Without them it may be a name (A4, MP3, Boeing747)
number_glued_start = r'(?<=[\p{L}\p{M}])(?=\d+[.,٫٬]\d)'
# letters of the scripts written without spaces: glued to a number they stay glued (10个, 3つ)
no_space_script_re = re.compile(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}\p{Thai}\p{Lao}\p{Myanmar}\p{Khmer}\p{Tibetan}]')
# a latin passage inside a text of these scripts: from its first letter or digit (and the quote or bracket opening it) to
# the next char of another script, its own spaces and punctuation included
latin_run_re = re.compile(r'([("\'\[“‘]*[\p{Latin}0-9][\p{Latin}\u0300-\u036F\x20-\x7E\u00A0\u2010-\u2027]*)')
# a space between two chinese or japanese chars, their punctuation included: the OCR puts one between the words
cjk_space_re = re.compile(r'(?<=[\p{Han}\p{Hiragana}\p{Katakana}\u3000-\u303F\uFF00-\uFFEF]) +(?=[\p{Han}\p{Hiragana}\p{Katakana}\u3000-\u303F\uFF00-\uFFEF])')
# the unicode scripts of the language_mapping ones not named after a single one
script_classes = {
    "chinese": r'\p{Han}',
    "japanese": r'\p{Han}\p{Hiragana}\p{Katakana}',
    "hangul": r'\p{Hangul}\p{Han}',
    "odia": r'\p{Oriya}',
    "syllabics": r'\p{Canadian_Aboriginal}'
}
# a word counted by a title_key() of the TOC, before the number (canto 1) or behind it (1. canto), then its end or a punctuation
chapter_count_re = re.compile(
    r"(?P<before>\p{L}[\p{L}\p{M}'\u0F0B ]*?)\s*(?P<num>\d{1,5})(?![\p{L}\p{N}])"
    r"|(?P<num>\d{1,5})[.,\s]*(?P<after>\p{L}[\p{L}\p{M}'\u0F0B]*)(?=\s*(?:$|[^\p{L}\p{M}\p{N}\s]))"
)
# number x number, the x glued or spaced (4x4, 1920x1080, 3 x 3), never in a word or a hex number (0x1F)
number_by_number_re = re.compile(r'(?<![\w.,])(\d+(?:[.,]\d+)?)[ \u00A0]?[xX][ \u00A0]?(\d+(?:[.,]\d+)?)(?![\w.,]?\w)')

# SML escape codepoints are private-use characters: any char >= this value is part of an escaped SML tag run.
# precomputed once so the hot text-splitting loops avoid the global module lookup (lib/__init__.py re-exports it)
_sml_escape_tag = sml_escape_tag

########### Classes

class DependencyError(Exception):
    def __init__(self, message:str|None):
        super().__init__(message)
        print(message)
        # Automatically handle the exception when it's raised
        self.handle_exception()

    def handle_exception(self)->None:
        # Print the full traceback of the exception
        traceback.print_exc()      
        bug_reporter.report()
        # Print the exception message
        error = f'Caught DependencyError: {self}'
        print(error)

class SessionTracker:
    def __init__(self):
        self.lock = threading.Lock()
        # session id -> number of running tasks (conversion, edit, extraction, deletion...) holding the session.
        # Keyed by id, not by session dict: a page reload must not replace a session a task still works on
        self.tasks:dict[str, int] = {}
        # session id -> socket hash of its tab closed during a task. Kept here, not in session['status']: every status
        # write of the task (END, READY from exception_alert()...) would lose the DISCONNECTED on_unload() set
        self.disconnected:dict[str, str] = {}
        #self.blocks_autosave = AppAutosave()
        #self.blocks_autosave.start()

    def begin_task(self, session_id:str)->None:
        with self.lock:
            self.tasks[session_id] = self.tasks.get(session_id, 0) + 1

    def end_task(self, session_id:str)->None:
        with self.lock:
            count = self.tasks.get(session_id, 0) - 1
            if count > 0:
                self.tasks[session_id] = count
                return
            self.tasks.pop(session_id, None)
            # its tab was closed during the task: on_unload() only flagged it, the last task ends the session. Under the
            # same lock as the task removal: a page reload that finds the session free can no longer have it ended
            socket_hash = self.disconnected.pop(session_id, None)
            if socket_hash is not None:
                active_sessions.discard(socket_hash)
                context.sessions.pop(session_id, None)

    def disconnect(self, session_id:str, socket_hash:str)->bool:
        # tab closed: a session a task holds is flagged for end_task(), False when none does (the caller ends it now)
        with self.lock:
            if session_id not in self.tasks:
                return False
            self.disconnected[session_id] = socket_hash
            return True

    def is_busy(self, session_id:str)->bool:
        with self.lock:
            return session_id in self.tasks

    def start_session(self, session_id:str)->bool:
        with self.lock:
            session = context.get_session(session_id)
            if not session:
                return False
            session['status'] = status_tags['READY']
            return True

    def end_session(self, session_id:str, socket_hash:str)->None:
        #self.blocks_autosave.unregister(session_id)
        active_sessions.discard(socket_hash)
        with self.lock:
            self.disconnected.pop(session_id, None)
            context.sessions.pop(session_id, None)

def to_builtin(value:Any)->Any:
    # gr.File hands gradio.utils.NamedString (a str subclass): pickled into a session proxy it makes the Manager server
    # import gradio to unpickle it, and every write fails (RemoteError: No module named 'gradio') once it cannot,
    # e.g. a second e2a start reinstalling gradio under this one. Only builtins may cross into the Manager
    if isinstance(value, str):
        return str(value)
    if isinstance(value, list):
        return [to_builtin(v) for v in value]
    if isinstance(value, tuple):
        return tuple(to_builtin(v) for v in value)
    if isinstance(value, dict):
        return {to_builtin(k): to_builtin(v) for k, v in value.items()}
    return value

class SessionContext:
    def __init__(self):
        self.manager:Manager = Manager()
        self.sessions:DictProxy[str, DictProxy[str, Any]] = self.manager.dict()
        self.cancellation_events = {}

    def _recursive_proxy(self, data:Any, manager:SyncManager|None)->Any:
        if manager is None:
            manager = self.manager
        if isinstance(data, dict):
            proxy_dict = manager.dict()
            for key, value in data.items():
                proxy_dict[key] = self._recursive_proxy(value, manager)
            return proxy_dict
        elif isinstance(data, list):
            proxy_list = manager.list()
            for item in data:
                proxy_list.append(self._recursive_proxy(item, manager))
            return proxy_list
        elif isinstance(data, (str, int, float, bool, type(None))):
            return data
        else:
            error = f'Unsupported data type: {type(data)}'
            print(error)
            return None

    def set_session(self, session_id:str)->Any:
        self.sessions[session_id] = self._recursive_proxy({
            ####### Global settings
            "id": session_id,
            "script_mode": NATIVE,
            "tab_id": None,
            "socket_hash": None,
            "session_dir": None,
            "is_gui_process": False,
            "free_vram_gb": 0,
            "status": None,
            "ticker": 0,
            "cancellation_requested": False,
            "tts_init_error": None,
            "ebook_mode": ebook_modes['SINGLE'],
            "blocks_preview": False,
            "interlude_enabled": False,
            "interlude_model": default_interlude_model,
            "device": default_device,
            "tts_engine": default_tts_engine,
            "fine_tuned": default_fine_tuned,
            "model_cache": None,
            "model_zs_cache": None,
            "stanza_cache": None,
            "system": None,
            "client": None,
            "language": default_language_code,
            "ui_language": None,
            "ui_language_choice": None,
            "tooltips": False,
            "language_iso1": None,
            "translate_enabled": False,
            "translate": None,
            "translate_iso1": None,
            "voice": None,
            "voice_dir": None,
            # the voice list of this session, (label, voice) as lib/gradio.py _update_gr_voice_list() builds it
            "voice_options": [],
            "voice_map": {},
            "voice_default_alert": None,
            "vc_alert": False,
            "ebook_selected": None,
            "custom_model": None,
            # set from the start, never None: events of the same session can run while the GUI restores it
            "custom_model_dir": os.path.join(models_dir, '__sessions', f"model-{session_id}"),
            "output_dir": None,
            "output_format": default_output_format,
            "output_channel": default_output_channel,
            "output_split": default_output_split,
            "output_split_hours": default_output_split_hours,
            "abs_url": default_abs_url,
            "abs_api_token": default_abs_api_token,
            "abs_library": default_abs_library,
            ####### Xtts settings
            "xtts_temperature": default_engine_settings[TTS_ENGINES['XTTS']]['temperature'],
            "xtts_codec_temperature": default_engine_settings[TTS_ENGINES['XTTS']]['codec_temperature'],
            "xtts_length_penalty": default_engine_settings[TTS_ENGINES['XTTS']]['length_penalty'],
            "xtts_num_beams": default_engine_settings[TTS_ENGINES['XTTS']]['num_beams'],
            "xtts_repetition_penalty": default_engine_settings[TTS_ENGINES['XTTS']]['repetition_penalty'],
            "xtts_cvvp_weight": default_engine_settings[TTS_ENGINES['XTTS']]['cvvp_weight'],
            "xtts_top_k": default_engine_settings[TTS_ENGINES['XTTS']]['top_k'],
            "xtts_top_p": default_engine_settings[TTS_ENGINES['XTTS']]['top_p'],
            "xtts_speed": default_engine_settings[TTS_ENGINES['XTTS']]['speed'],
            "xtts_gpt_cond_len": default_engine_settings[TTS_ENGINES['XTTS']]['gpt_cond_len'],
            "xtts_gpt_batch_size": default_engine_settings[TTS_ENGINES['XTTS']]['gpt_batch_size'],
            "xtts_enable_text_splitting": default_engine_settings[TTS_ENGINES['XTTS']]['enable_text_splitting'],
            ####### Bark settings
            "bark_text_temp": default_engine_settings[TTS_ENGINES['BARK']]['text_temp'],
            "bark_waveform_temp": default_engine_settings[TTS_ENGINES['BARK']]['waveform_temp'],
            ####### Zonos settings (ZONOS2)
            "zonos_emotion_enabled": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_enabled'],
            "zonos_emotion_happy": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['happy'],
            "zonos_emotion_sad": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['sad'],
            "zonos_emotion_angry": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['angry'],
            "zonos_emotion_surprised": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['surprised'],
            "zonos_emotion_valence": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['valence'],
            "zonos_emotion_arousal": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion']['arousal'],
            "zonos_emotion_strength": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_strength'],
            "zonos_emotion_cfg_scale": default_engine_settings[TTS_ENGINES['ZONOS2']]['emotion_cfg_scale'],
            "zonos_speaking_rate": default_engine_settings[TTS_ENGINES['ZONOS2']]['speaking_rate'],
            ####### GPT-SoVITS settings
            "gptsovits_speed": default_engine_settings[TTS_ENGINES['GPTSOVITS']]['speed'],
            "gptsovits_top_k": default_engine_settings[TTS_ENGINES['GPTSOVITS']]['top_k'],
            "gptsovits_top_p": default_engine_settings[TTS_ENGINES['GPTSOVITS']]['top_p'],
            "gptsovits_temperature": default_engine_settings[TTS_ENGINES['GPTSOVITS']]['temperature'],
            "gptsovits_repetition_penalty": default_engine_settings[TTS_ENGINES['GPTSOVITS']]['repetition_penalty'],
            ####### Orpheus settings
            "orpheus_temperature": default_engine_settings[TTS_ENGINES['ORPHEUS']]['temperature'],
            "orpheus_top_p": default_engine_settings[TTS_ENGINES['ORPHEUS']]['top_p'],
            "orpheus_repetition_penalty": default_engine_settings[TTS_ENGINES['ORPHEUS']]['repetition_penalty'],
            ####### Spark-TTS settings
            "sparktts_temperature": default_engine_settings[TTS_ENGINES['SPARKTTS']]['temperature'],
            "sparktts_top_k": default_engine_settings[TTS_ENGINES['SPARKTTS']]['top_k'],
            "sparktts_top_p": default_engine_settings[TTS_ENGINES['SPARKTTS']]['top_p'],
            ####### ChatTTS settings
            "chattts_temperature": default_engine_settings[TTS_ENGINES['CHATTTS']]['temperature'],
            "chattts_top_k": default_engine_settings[TTS_ENGINES['CHATTTS']]['top_k'],
            "chattts_top_p": default_engine_settings[TTS_ENGINES['CHATTTS']]['top_p'],
            "chattts_repetition_penalty": default_engine_settings[TTS_ENGINES['CHATTTS']]['repetition_penalty'],
            ####### CSM settings
            "csm_temperature": default_engine_settings[TTS_ENGINES['CSM']]['temperature'],
            "csm_top_k": default_engine_settings[TTS_ENGINES['CSM']]['top_k'],
            ####### Audiobook editor
            "audiobook": None,
            "audiobooks_dir": None,
            "audiobook_edit_target": None,
            "audiobook_edit_block_id": None,
            "audiobook_edit_sentence_idx": None,
            "audiobook_edit_interlude": None,
            "audiobook_edit_preview": None,
            "audiobook_edit_preview_text": None,
            "audiobook_edit_pending": False,
            ####### Ebook conversion
            "ebook": None,
            "ebook_src": None,
            "ebook_list": None,
            "ebook_loaded": None,
            "ebook_textarea": None,
            "ebook_textarea_src": None,
            "audiobook_overridden": None,
            "process_dir": None,
            "chapters_dir": None,
            "sentences_dir": None,
            "epub_path": None,
            "final_name": None,
            "filename_noext": None,
            "cover": None,
            "blocks_orig": {},
            "blocks_saved": {},
            "blocks_current": {},
            "blocks_orig_json": None,
            "blocks_saved_json": None,
            "blocks_current_db": None,
            "duration": 0,
            "playback_time": 0,
            "playback_volume": 0,
            "metadata": {
                "title": None, 
                "creator": None,
                "contributor": None,
                "language": None,
                "identifier": None,
                "publisher": None,
                "date": None,
                "description": None,
                "subject": None,
                "rights": None,
                "format": None,
                "type": None,
                "coverage": None,
                "relation": None,
                "Source": None,
                "Modified": None,
                "series": None,
                "series_index": None,
            }
        }, manager=self.manager)
        return self.sessions[session_id]

    def get_session(self, session_id:str)->Any:
        # one manager call: an 'in' test then a read are two, and another thread can end the session in between
        # (end_session() on a closed tab or a finished task): KeyError on the read
        session = self.sessions.get(session_id)
        if session is None:
            return {}
        ui_language.set(session.get('ui_language') or system_language)
        return session

    def find_id_by_hash(self, socket_hash:str)->str|None:
        for session_id, session in list(self.sessions.items()):
            if socket_hash in session:
                return session_id
        return None
        
class JSONDictProxyEncoder(json.JSONEncoder):
    def default(self, o:Any)->Any:
        if isinstance(o, DictProxy):
            return dict(o)
        elif isinstance(o, ListProxy):
            return list(o)
        return super().default(o)

"""
class AppAutosave:
    def __init__(self, interval:float=15.0):
        self._interval = interval
        self._sessions: set[str] = set()
        self._lock = threading.Lock()
        self._started = False

    def start(self)->None:
        if self._started:
            return
        self._started = True
        t = threading.Thread(target=self._timer, daemon=True)
        t.start()

    def register(self, session_id:str)->None:
        with self._lock:
            self._sessions.add(session_id)

    def unregister(self, session_id:str)->None:
        with self._lock:
            self._sessions.discard(session_id)

    def _timer(self)->None:
        while True:
            time.sleep(self._interval)
            with self._lock:
                session_ids = set(self._sessions)
            for session_id in session_ids:
                try:
                    session = context.get_session(session_id)
                    if not session or not session.get('id', False):
                        with self._lock:
                            self._sessions.discard(session_id)
                        continue
                except Exception as e:
                    logger.error(f'AppAutosave._timer({session_id}): {e}!')
"""
        
############# End classes

def prepare_dirs(session_id:str)->bool:
    try:
        session = context.get_session(session_id)
        if session and session.get('id', False):
            resume = False
            os.makedirs(os.path.join(models_dir,'tts'), exist_ok=True)
            os.makedirs(session['session_dir'], exist_ok=True)
            os.makedirs(session['process_dir'], exist_ok=True)
            os.makedirs(session['custom_model_dir'], exist_ok=True)
            os.makedirs(session['voice_dir'], exist_ok=True)
            os.makedirs(session['audiobooks_dir'], exist_ok=True)
            os.makedirs(session['chapters_dir'], exist_ok=True)
            os.makedirs(session['sentences_dir'], exist_ok=True)
            os.makedirs(session['interludes_dir'], exist_ok=True)
            return True
    except Exception as e:
        # host folders removed under the container are no e2a bug: no report, the caller tells the user how to recover
        if get_deleted_host_dirs():
            print(e)
        else:
            DependencyError(e)
        return False

def get_deleted_host_dirs()->list:
    # a folder bind-mounted from the host (full_docker: ./ebooks ./audiobooks ./models ./voices ./tmp) and removed there
    # while the container runs: its path still exists in the container but no file nor folder can be created in it
    # (FileNotFoundError) until the container restarts. An unlinked directory has no link left. Without a mount a
    # removed folder does not resolve anymore and os.makedirs() creates it again
    deleted = []
    for path in [tmp_dir, models_dir, voices_dir, ebooks_dir, os.path.abspath('audiobooks')]:
        try:
            if os.stat(path).st_nlink == 0:
                deleted.append(path)
        except OSError:
            pass
    return deleted

def check_programs(prog_name:str, command:str, options:str)->bool:
    try:
        subprocess.run(
            [command, options],
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE,
            check=True,
            text=True,
            encoding='utf-8',
            errors='replace'
        )
        return True
    except FileNotFoundError:
        e = f'''********** Error: {prog_name} is not installed! if your OS calibre package version 
        is not compatible you still can run ebook2audiobook.sh (linux/mac) or ebook2audiobook.cmd (windows) **********'''
        DependencyError(e)
    except subprocess.CalledProcessError:
        e = f'Error: There was an issue running {prog_name}.'
        DependencyError(e)
    return False

def analyze_uploaded_file(zip_path:str, required_files:list[str], files_sharded:str|None=None)->bool:
    try:
        if not os.path.exists(zip_path):
            error = legends['error_file_does_not_exist'].format(name=os.path.basename(zip_path))
            print(error)
            return False
        files_in_zip = {}
        empty_files = set()
        with zipfile.ZipFile(zip_path, 'r') as zf:
            for file_info in zf.infolist():
                file_name = file_info.filename
                if file_info.is_dir():
                    continue
                base_name = os.path.basename(file_name)
                files_in_zip[base_name] = file_info.file_size
                if file_info.file_size == 0:
                    empty_files.add(base_name)
        required_files = [file for file in required_files]
        missing_files = [f for f in required_files if f not in files_in_zip]
        if files_sharded in missing_files and f'{files_sharded}.index.json' in files_in_zip:
            # engines loading through from_pretrained (default_engine_settings 'files_sharded') take the sharded
            # form of that file: its index and every shard the index names, none of them empty
            with zipfile.ZipFile(zip_path, 'r') as zf:
                index_name = next(n for n in zf.namelist() if os.path.basename(n) == f'{files_sharded}.index.json')
                shards = set(json.loads(zf.read(index_name)).get('weight_map', {}).values())
            if shards and all(files_in_zip.get(os.path.basename(shard)) for shard in shards):
                missing_files.remove(files_sharded)
        required_empty_files = [f for f in required_files if f in empty_files]
        if missing_files:
            msg = legends['msg_missing_required_files'].format(files=missing_files)
            print(msg)
        if required_empty_files:
            msg = legends['msg_required_files_empty'].format(files=required_empty_files)
            print(msg)
        return not missing_files and not required_empty_files
    except zipfile.BadZipFile:
        error = legends['error_invalid_zip']
        print(error)
        return False
    except Exception as e:
        error = legends['error_occurred'].format(e=e)
        print(error)
        return False

def extract_custom_model(session_id)->str|None:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    session = context.get_session(session_id)
    if session and session.get('id', False):
        file_src = session['custom_model']
        required_files = default_engine_settings[session['tts_engine']]['files']
        files_sharded = default_engine_settings[session['tts_engine']].get('files_sharded')
        model_path = None
        model_name = re.sub('.zip', '', os.path.basename(file_src), flags=re.IGNORECASE)
        model_name = get_sanitized(model_name)
        try:
            with zipfile.ZipFile(file_src, 'r') as zip_ref:
                files = zip_ref.namelist()
                files_length = len(files)
                if files_sharded:
                    # the sharded form of a required file (analyze_uploaded_file accepted it): its index and shards too
                    index_name = next((n for n in files if os.path.basename(n) == f'{files_sharded}.index.json'), None)
                    if index_name is not None:
                        required_files = list(required_files) + [os.path.basename(index_name)] + [os.path.basename(shard) for shard in set(json.loads(zip_ref.read(index_name)).get('weight_map', {}).values())]
                tts_dir = session['tts_engine']
                model_path = os.path.join(session['custom_model_dir'], tts_dir, model_name)
                os.makedirs(model_path, exist_ok=True)
                msg = legends['msg_extracting_files'].format(path=model_path)
                with tqdm(total=files_length, unit='files') as t:
                    for f in files:
                        base_f = os.path.basename(f)
                        if base_f in required_files:
                            out_path = os.path.join(model_path, base_f)
                            with zip_ref.open(f) as src, open(out_path, 'wb') as dst:
                                shutil.copyfileobj(src, dst)
                        t.update(1)
                        if session['is_gui_process']:
                            progress_bar((t.n + 1) / files_length, desc=msg)
            if model_path is not None:
                msg = legends['msg_normalizing_ref_wav']
                print(msg)
                voice_ref = os.path.join(model_path, 'ref.wav')
                voice_name = model_name
                final_voice_file = os.path.join(model_path, f'{voice_name}.wav')
                extractor = VoiceExtractor(session, voice_ref, voice_name, final_voice_file)
                status, msg = extractor.extract_voice()
                if status:
                    session['voice'] = final_voice_file
                    if os.path.exists(file_src):
                        os.remove(file_src)
                    # a model named "ref" has ref.wav as its final voice: never delete it as the source
                    if os.path.exists(voice_ref) and os.path.abspath(voice_ref) != os.path.abspath(final_voice_file):
                        os.remove(voice_ref)
                    return model_path
                else:
                    error = f'extract_custom_model() VoiceExtractor.extract_voice() error! {msg}'
                    print(error)
            else:
                error = legends['error_unzip'].format(file=file_src)
                print(error)
        except asyncio.exceptions.CancelledError as e:
            DependencyError(e)
            error = f'extract_custom_model asyncio.exceptions.CancelledError: {e}'
            print(error)
        except Exception as e:
            DependencyError(e)
            error = f'extract_custom_model Exception: {e}'
            print(error)
        if session['is_gui_process']:
            if os.path.exists(file_src):
                os.remove(file_src)
        session['custom_model'] = None
    return None
        
def hash_proxy_dict(proxy_dict:Any)->str:
    try:
        data = {k: v for k, v in dict(proxy_dict).items() if k not in save_session_keys_except}
    except Exception:
        data = {}
    data_str = json.dumps(data, default=str, sort_keys=True)
    return hashlib.md5(data_str.encode('utf-8')).hexdigest()

def compare_checksums(session_id:str)->tuple[bool, str|None]:
    try:
        session = context.get_session(session_id)
        if session and session.get('id', False):
            hash_algorithm:str = 'sha256'
            checksum_path = os.path.join(session['process_dir'], 'checksum')
            hash_func = hashlib.new(hash_algorithm)
            with open(session['ebook'], 'rb') as f:
                while chunk := f.read(8192):
                    hash_func.update(chunk)
            new_checksum = hash_func.hexdigest()
            if not os.path.exists(checksum_path):
                with open(checksum_path, 'w', encoding='utf-8') as f:
                    f.write(new_checksum)
                return False, None
            else:
                with open(checksum_path, 'r', encoding='utf-8') as f:
                    saved_checksum = f.read().strip()
                if saved_checksum == new_checksum:
                    return True, None
                else:
                    with open(checksum_path, 'w', encoding='utf-8') as f:
                        f.write(new_checksum)
                        return False, None
        error = f'compare_checksums() error: session does not exist'
        return False, error
    except Exception as e:
        error = f'compare_checksums() error: {e}'
        return False, error

def ocr2xhtml(img: Image.Image, lang:str, is_cover:bool=False)->tuple[str|bool, str|None]:

    def _get_traineddata(model:str, force:bool=False)->str|None:
        # None once the model is installed, else the error
        try:
            tessdata_dir = os.environ['TESSDATA_PREFIX']
            dest_path = os.path.join(tessdata_dir, f'{model}.traineddata')
            if os.path.exists(dest_path) and not force:
                return None
            os.makedirs(tessdata_dir, exist_ok=True)
            url = f'https://github.com/tesseract-ocr/tessdata_best/raw/main/{model}.traineddata'
            msg = legends['msg_downloading_traineddata'].format(lang=model, dir=tessdata_dir)
            print(msg)
            response = requests.get(url, timeout=15)
            if response.status_code != 200:
                return legends['error_traineddata_download'].format(lang=model, code=response.status_code)
            with open(dest_path, 'wb') as f:
                f.write(response.content)
            msg = legends['msg_traineddata_installed'].format(lang=model)
            print(msg)
            return None
        except Exception as e:
            return legends['error_auto_download_failed'].format(e=e)

    def _join_lines(left:str, right:str)->str:
        if len(left) > 1 and left[-1] in '-\u00AD\u2010' and left[-2].isalpha():
            # a word cut at the end of the line: Ge-|schichten. The hyphen of a name stays: Baden-|Baden
            return (left[:-1] if right[0].islower() else left) + right
        glued = script != 'hangul' and no_space_script_re.match(left[-1]) and no_space_script_re.match(right[0])
        return f"{left}{'' if glued else ' '}{right}"

    def _get_char_size(line:dict)->float:
        # the size of a chinese or japanese char of the line, a latin one is half as wide
        count = sum(1 if unicodedata.east_asian_width(c) in 'WF' else 0.5 for c in line['text'] if not c.isspace())
        return (line['right'] - line['left']) / max(count, 1)

    def _merge_pieces(lines:list[dict])->list[dict]:
        # the chinese and japanese models cut some lines in pieces, not always given in order, and read the furigana as a line
        def _is_furigana(line:dict)->bool:
            size = line['bottom'] - line['top']
            return re.fullmatch(r'[\p{Hiragana}\p{Katakana}ー\s]+', line['text']) is not None and any(
                other['bottom'] - other['top'] > size * 1.6 and other['left'] < line['right'] and line['left'] < other['right']
                and max(other['top'] - line['bottom'], line['top'] - other['bottom']) < size for other in lines
            )

        lines = [line for line in lines if not _is_furigana(line)]
        char_size = sorted(map(_get_char_size, lines))[len(lines) // 2] if lines else 0
        i = 0
        while i < len(lines):
            line = lines[i]
            for other in lines[i+1:]:
                size = min(line['bottom'] - line['top'], other['bottom'] - other['top'])
                gap = max(other['left'] - line['right'], line['left'] - other['right'])
                # a gap of one char, it was not read. The one between two columns is larger
                is_same_line = abs(line['top'] + line['bottom'] - other['top'] - other['bottom']) < size and not line['is_turned'] and not other['is_turned']
                if is_same_line and -size < gap < char_size * 1.9:
                    first, last = sorted((line, other), key=lambda piece: piece['left'])
                    line.update(
                        text=_join_lines(first['text'], last['text']), first=first['first'], left=first['left'], right=last['right'],
                        top=min(line['top'], other['top']), bottom=max(line['bottom'], other['bottom'])
                    )
                    lines.remove(other)
                    break
            else:
                i += 1
        return lines

    def _get_paragraphs(lines:list[dict])->list[str]:
        def _is_ended(text:str)->bool:
            return text[-1] in punctuation_split_hard_set or unicodedata.category(text[-1]) in ('Pe', 'Pf')

        # the distance to the line above when it is in the same column, the usual one is smaller than before a title or a paragraph apart
        pitches = [0]
        for prev, cur in zip(lines, lines[1:]):
            pitch = cur['top'] - prev['top']
            is_below = pitch * 2 > prev['bottom'] - prev['top'] and prev['left'] < cur['right'] and cur['left'] < prev['right']
            pitches.append(pitch if is_below and not prev['is_turned'] and not cur['is_turned'] else 0)
        pitch = sorted(filter(None, pitches))[sum(map(bool, pitches)) // 2] if any(pitches) else 0
        columns = []
        for i, cur in enumerate(lines):
            height = max(line['bottom'] - line['top'] for line in lines[max(i-1, 0):i+1])
            if 0 < pitches[i] < min(pitch * 1.4, height * 3):
                columns[-1].append(i)
            else:
                columns.append([i])
        is_new = [True] * len(lines)
        for n, column in enumerate(columns):
            for i in column:
                prev, cur = lines[i-1], lines[i]
                is_first = i == column[0]
                # the text can go on at the top of the next column, not after a line alone (header, title)
                if i == 0 or (is_first and not (len(columns[n-1]) > 1 and cur['top'] < prev['top'] and cur['left'] > prev['right'])):
                    continue
                height = max(prev['bottom'] - prev['top'], cur['bottom'] - cur['top'])
                margin_left = min(lines[k]['left'] for k in column)
                margin_right = max(lines[k]['right'] for k in columns[n - is_first])
                # a new title, verse or paragraph: its first word had room on the line before, or it is indented
                has_room = margin_right - prev['right'] > cur['first'] + height
                is_indented = (not is_first and cur['left'] - prev['left'] > height / 2) or (_is_ended(prev['text']) and cur['left'] - margin_left > height / 2)
                is_ended = prev['par'] != cur['par'] and _is_ended(prev['text'])
                is_resized = False
                if script in ('chinese', 'japanese'):
                    # not for the other scripts, the height of a line depends on its letters there
                    small, large = sorted((_get_char_size(prev), _get_char_size(cur)))
                    is_resized = large > small * 1.6 and not _is_ended(cur['text'])
                is_new[i] = not cur['text'][0].islower() and (has_room or is_indented or is_ended or is_resized)
            # the longest verses reach the margin like prose, but they all start with a capital letter
            breaks = sum(is_new[i] for i in column[1:])
            if all(lines[i]['text'][0].isupper() for i in column) and breaks * (2 if len(column) < 4 else len(column)) > len(column) - 1:
                for i in column:
                    is_new[i] = True
        paragraphs = []
        for line, new in zip(lines, is_new):
            if new:
                paragraphs.append(line['text'])
            else:
                paragraphs[-1] = _join_lines(paragraphs[-1], line['text'])
        return paragraphs

    def _read_image(models:list[str])->tuple[list[str]|None, bool]:
        # the paragraphs of the image, None when tesseract returns nothing, and if its lines are vertical. Its text has the real
        # spaces, its word list has not (새 들 이 노 래) but gives the position of the lines, more reliable than its own paragraphs
        # both from the same run, with options only: the models folder has not the config files of tesseract (txt)
        with pytesseract.pytesseract.save(img) as (output_name, input_name):
            pytesseract.pytesseract.run_tesseract(input_name, output_name, extension='tsv', lang='+'.join(models), config='-c tessedit_create_txt=1 -c tessedit_create_tsv=1')
            txt, tsv = (Path(f'{output_name}.{extension}').read_text(encoding='utf-8') for extension in ('txt', 'tsv'))
        if not tsv.strip():
            return None, False
        boxes = {}
        for row in tsv.split('\n')[1:]:
            cols = row.split('\t')
            if len(cols) == 12 and cols[11].strip():
                left, top, width, height = map(int, cols[6:10])
                box = boxes.setdefault(tuple(cols[2:5]), dict(par=cols[2:4], left=left, top=top, right=left, bottom=top, first=width, first_height=height))
                box['left'] = min(box['left'], left)
                box['top'] = min(box['top'], top)
                box['right'] = max(box['right'], left + width)
                box['bottom'] = max(box['bottom'], top + height)
        lines = list(boxes.values())
        texts = [line.strip() for line in txt.split('\n') if line.strip()]
        sizes = [(line['right'] - line['left'], line['bottom'] - line['top']) for line in lines]
        is_vertical = script in ('chinese', 'japanese') and sum(h for w, h in sizes if h > w) > sum(w for w, h in sizes if h <= w)
        if len(lines) != len(texts):
            # no position to rely on: the paragraphs as tesseract gives them
            return [functools.reduce(_join_lines, [line.strip() for line in p.split('\n') if line.strip()]) for p in re.split(r'\n\s*\n', txt) if p.strip()], is_vertical
        is_rtl = sum(unicodedata.bidirectional(c) in ('R', 'AL') for c in txt) > sum(unicodedata.bidirectional(c) == 'L' for c in txt)
        for line, text, (width, height) in zip(lines, texts, sizes):
            line['text'] = text
            # a horizontal line on a vertical page: a header, a page number
            line['is_turned'] = is_vertical and width > height * 1.5
            # every line as if it was read from left to right and the next one was below
            if is_vertical:
                line['left'], line['top'], line['right'], line['bottom'] = line['top'], -line['right'], line['bottom'], -line['left']
                line['first'] = line['first_height']
            elif is_rtl:
                line['left'], line['right'] = -line['right'], -line['left']
        if script in ('chinese', 'japanese'):
            lines = _merge_pieces(lines)
        return _get_paragraphs(lines), is_vertical

    try:
        import pytesseract
        from html import escape as html_escape
        debug = True
        script = language_mapping.get(lang, {}).get('script')
        # tesseract has no model named zho or yue. Both of its chinese ones: the language does not tell if the book is in
        # simplified or traditional characters, and each one misreads the other
        models = ['chi_sim', 'chi_tra'] if script == 'chinese' else [lang]
        if len(models) > 1:
            # tesseract ignores a missing model without an error when another one loads
            errors = [error for error in map(_get_traineddata, models) if error is not None]
            for error in errors:
                print(error)
            if len(errors) == len(models):
                return False, errors[0]
        try:
            merged_lines, is_vertical = _read_image(models)
            # Handle silent OCR failures (empty or None result)
            if merged_lines is None:
                error = legends['error_tesseract_empty'].format(lang=lang)
                return False, error
        except (pytesseract.TesseractError, Exception) as e:
            print(f'The OCR {lang} trained model must be downloaded.')
            for model in models:
                error = _get_traineddata(model, force=True)
                if error is not None:
                    return False, error
            try:
                merged_lines, is_vertical = _read_image(models)
                if merged_lines is None:
                    error = legends['error_tesseract_empty_after'].format(lang=lang)
                    return False, error
            except Exception as e:
                error = legends['error_auto_download_failed'].format(e=e)
                return False, error
        if is_vertical:
            # the models use their vertical one by themselves once it is installed, only gibberish is read without it
            vertical_models = [f'{model}_vert' for model in models]
            missing = [model for model in vertical_models if not os.path.exists(os.path.join(os.environ['TESSDATA_PREFIX'], f'{model}.traineddata'))]
            errors = [error for error in map(_get_traineddata, missing) if error is not None]
            if len(errors) == len(vertical_models):
                return False, errors[0]
            for error in errors:
                print(error)
            if len(errors) < len(missing):
                merged_lines = _read_image(models)[0] or merged_lines
        elif is_cover and script not in ('latin', 'chinese', 'japanese'):
            # a model without latin letters (rus) gives a latin title in its own ones, "The Old Garden" -> "Тре О!4 Сбагаеп":
            # read again with the english model. The chinese and japanese ones have them, it only garbles their titles
            error = _get_traineddata('eng')
            if error is None:
                merged_lines = _read_image([*models, 'eng'])[0] or merged_lines
            else:
                print(error)
        # Detect heading-like lines
        xhtml_parts = []
        debug_dump = []
        for i, p in enumerate(merged_lines):
            is_heading = False
            word_count = len(p.split())
            if script in ('chinese', 'japanese'):
                # no spaces to count the words with, about 2 characters each
                p = cjk_space_re.sub('', p)
                word_count = max(word_count, len(p) // 2)
            if p.isupper() and word_count <= 8:
                is_heading = True
            elif word_count <= 5 and p.istitle():
                is_heading = True
            elif (i == 0 or (i > 0 and merged_lines[i-1] == '')) and word_count <= 10:
                is_heading = True
            if is_heading:
                xhtml_parts.append(f'<h2>{html_escape(p)}</h2>')
                debug_dump.append(f'[H2] {p}')
            else:
                xhtml_parts.append(f'<p>{html_escape(p)}</p>')
                debug_dump.append(f'[P ] {p}')
        if debug:
            print('=== OCR DEBUG OUTPUT ===')
            for line in debug_dump:
                print(line)
            print('========================')
        return '\n'.join(xhtml_parts), None
    except Exception as e:
        DependencyError(e)
        error = f'ocr2xhtml error: {e}'
        return False, error

def create_db_blocks(db_path:str)->None:
    os.makedirs(os.path.dirname(db_path) or '.', exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute('PRAGMA journal_mode=WAL')
        conn.execute('PRAGMA synchronous=NORMAL')
        conn.execute('PRAGMA foreign_keys=ON')
        conn.executescript('''
            CREATE TABLE IF NOT EXISTS stamp (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                page INTEGER,
                block_resume INTEGER,
                sentence_resume INTEGER,
                voice TEXT,
                tts_engine TEXT,
                fine_tuned TEXT
            );
            CREATE TABLE IF NOT EXISTS blocks (
                id TEXT PRIMARY KEY,
                idx INTEGER NOT NULL,
                expand INTEGER NOT NULL,
                keep INTEGER NOT NULL,
                text TEXT NOT NULL,
                voice TEXT,
                tts_engine TEXT,
                fine_tuned TEXT,
                title TEXT
            );
            CREATE TABLE IF NOT EXISTS sentences (
                block_id TEXT NOT NULL,
                idx INTEGER NOT NULL,
                text TEXT NOT NULL,
                PRIMARY KEY (block_id, idx),
                FOREIGN KEY (block_id) REFERENCES blocks(id) ON DELETE CASCADE
            );
            CREATE INDEX IF NOT EXISTS idx_blocks_idx ON blocks(idx);
            INSERT OR IGNORE INTO stamp (id, page, block_resume, sentence_resume, voice, tts_engine, fine_tuned)
            VALUES (1, 0, 0, 0, NULL, NULL, NULL);
        ''')
        # a db made before TOC titles: CREATE TABLE IF NOT EXISTS left its blocks table without the column
        if 'title' not in {row[1] for row in conn.execute('PRAGMA table_info(blocks)')}:
            conn.execute('ALTER TABLE blocks ADD COLUMN title TEXT')

def load_db_blocks(db_path:str)->dict:
    try:
        if not os.path.exists(db_path):
            return {}
        with sqlite3.connect(db_path) as conn:
            conn.execute('PRAGMA foreign_keys=ON')
            stamp_row = conn.execute(
                'SELECT page, block_resume, sentence_resume, voice, tts_engine, fine_tuned FROM stamp WHERE id=1'
            ).fetchone()
            if stamp_row is None:
                return {}
            page, block_resume, sentence_resume, voice, tts_engine, fine_tuned = stamp_row
            sentences_by_block = {}
            for block_id, text in conn.execute('SELECT block_id, text FROM sentences ORDER BY block_id, idx'):
                sentences_by_block.setdefault(block_id, []).append(text)
            blocks = []
            # read only: a db made before TOC titles has no title column, its blocks get None (first sentence fallback)
            title_col = 'title' if 'title' in {row[1] for row in conn.execute('PRAGMA table_info(blocks)')} else 'NULL'
            for row in conn.execute(f'SELECT id, expand, keep, text, {title_col}, voice, tts_engine, fine_tuned FROM blocks ORDER BY idx'):
                bid, expand, keep, text, b_title, b_voice, b_tts_engine, b_fine_tuned = row
                blocks.append({
                    'id': bid,
                    'expand': bool(expand),
                    'keep': bool(keep),
                    'text': text,
                    'title': b_title,
                    'voice': b_voice,
                    'tts_engine': b_tts_engine,
                    'fine_tuned': b_fine_tuned,
                    'sentences': sentences_by_block.get(bid, []),
                })
            return {
                'page': page,
                'block_resume': block_resume,
                'sentence_resume': sentence_resume,
                'voice': voice,
                'tts_engine': tts_engine,
                'fine_tuned': fine_tuned,
                'blocks': blocks,
            }
    except Exception as e:
        error = f'load_db_blocks() error: {e}'
        print(error)
        return {}

def voice_name_of(voice:str|None)->str|None:
    if not voice:
        return None
    name = os.path.splitext(os.path.basename(voice))[0].replace('&', 'And')
    return get_sanitized(name)

def read_stamp_voice(db_path:str)->tuple:
    try:
        if not os.path.exists(db_path):
            return False, None
        with sqlite3.connect(db_path) as conn:
            row = conn.execute('SELECT voice FROM stamp WHERE id=1').fetchone()
            if row is None:
                return False, None
            return True, row[0]
    except Exception as e:
        print(f'read_stamp_voice() error: {e}')
        return False, None

def count_blocks_global_voice(db_path:str)->tuple:
    try:
        if not os.path.exists(db_path):
            return False, 0, 0
        with sqlite3.connect(db_path) as conn:
            row = conn.execute('SELECT voice FROM stamp WHERE id=1').fetchone()
            if row is None:
                return False, 0, 0
            stamp_voice = row[0]
            total = conn.execute(
                "SELECT COUNT(*) FROM blocks WHERE keep=1 AND TRIM(COALESCE(text,'')) <> ''"
            ).fetchone()[0]
            following = conn.execute(
                "SELECT COUNT(*) FROM blocks WHERE keep=1 AND TRIM(COALESCE(text,'')) <> '' AND voice IS ?",
                (stamp_voice,)
            ).fetchone()[0]
            return True, total, following
    except Exception as e:
        print(f'count_blocks_global_voice() error: {e}')
        return False, 0, 0

def build_voice_change_note(process_dir:str, current_voice:str|None, html:bool=True)->str|None:
    try:
        db_matches = glob(os.path.join(process_dir, f"{file_prefixes['current']}*.db"))
        if not db_matches:
            return None
        db_path = db_matches[0]
        has_prev, prev_voice = read_stamp_voice(db_path)
        if not has_prev or voice_name_of(prev_voice) == voice_name_of(current_voice):
            return None
        prev_label = voice_name_of(prev_voice) or legends['gr_voice_list_default']
        curr_label = voice_name_of(current_voice) or legends['gr_voice_list_default']
        b0, b1, br = ('<b>', '</b>', '<br/><br/>') if html else ('', '', '\n')
        note = br + legends['msg_voice_note_changed'].format(prev=f'{b0}{prev_label}{b1}', curr=f'{b0}{curr_label}{b1}')
        ok, total, following = count_blocks_global_voice(db_path)
        if not ok or total == 0:
            return note + ' ' + legends['msg_voice_note_whole']
        own_voice = total - following
        if following == 0:
            note += ' ' + legends['msg_voice_note_none'].format(total=total)
        elif own_voice == 0:
            note += ' ' + legends['msg_voice_note_all'].format(total=total)
        else:
            note += ' ' + legends['msg_voice_note_partial'].format(following=f'{b0}{following}{b1}', total=total, own=f'{b0}{own_voice}{b1}')
        return note
    except Exception as e:
        print(f'build_voice_change_note() error: {e}')
        return None

def save_db_stamp(session_id:str)->None:
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return
        data = session['blocks_current']
        if not data:
            return
        db_path = session['blocks_current_db']
        create_db_blocks(db_path)
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                'UPDATE stamp SET page=?, block_resume=?, sentence_resume=?, voice=?, tts_engine=?, fine_tuned=? WHERE id=1',
                (
                    data.get('page'),
                    data.get('block_resume'),
                    data.get('sentence_resume'),
                    data.get('voice'),
                    data.get('tts_engine'),
                    data.get('fine_tuned'),
                )
            )
            conn.commit()
    except Exception as e:
        error = f'save_db_stamp() error: {e}'
        print(error)

def save_db_blocks(session_id:str)->None:
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return
        data = session['blocks_current']
        if not data:
            return
        db_path = session['blocks_current_db']
        create_db_blocks(db_path)
        with sqlite3.connect(db_path) as conn:
            conn.execute('PRAGMA foreign_keys=ON')
            conn.execute(
                'UPDATE stamp SET page=?, block_resume=?, sentence_resume=?, voice=?, tts_engine=?, fine_tuned=? WHERE id=1',
                (
                    data.get('page'),
                    data.get('block_resume'),
                    data.get('sentence_resume'),
                    data.get('voice'),
                    data.get('tts_engine'),
                    data.get('fine_tuned'),
                )
            )
            new_blocks = data.get('blocks', [])
            new_ids = {b['id'] for b in new_blocks}
            existing_ids = {row[0] for row in conn.execute('SELECT id FROM blocks')}
            removed = existing_ids - new_ids
            if removed:
                conn.executemany('DELETE FROM blocks WHERE id=?', [(rid,) for rid in removed])
            for idx, block in enumerate(new_blocks):
                block_id = block['id']
                conn.execute(
                    'INSERT INTO blocks (id, idx, expand, keep, text, title, voice, tts_engine, fine_tuned) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(id) DO UPDATE SET '
                    'idx=excluded.idx, expand=excluded.expand, keep=excluded.keep, text=excluded.text, title=excluded.title, '
                    'voice=excluded.voice, tts_engine=excluded.tts_engine, fine_tuned=excluded.fine_tuned',
                    (
                        block_id,
                        idx,
                        1 if block.get('expand') else 0,
                        1 if block.get('keep') else 0,
                        block.get('text', ''),
                        block.get('title'),
                        block.get('voice'),
                        block.get('tts_engine'),
                        block.get('fine_tuned'),
                    )
                )
                conn.execute('DELETE FROM sentences WHERE block_id=?', (block_id,))
                sentences = block.get('sentences', [])
                if sentences:
                    conn.executemany(
                        'INSERT INTO sentences (block_id, idx, text) VALUES (?, ?, ?)',
                        [(block_id, i, s) for i, s in enumerate(sentences)]
                    )
            conn.commit()
    except Exception as e:
        error = f'save_db_blocks() error: {e}'
        print(error)

def load_json_blocks(filepath:str)->dict:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        error = f"load_json_blocks() error: {e}"
        print(error)
        return {}

def save_json_blocks(session_id:str, key:str)->None:
    try:
        session = context.get_session(session_id)
        if (session and session.get('id', False)):
            json_data = session[key]
            json_path = session[f'{key}_json']
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(json_data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f'save_json_blocks() error: {e}')

def sync_globals_to_blocks(session_id:str)->None:
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return
        blocks_current = session.get('blocks_current') or {}
        anchor_voice = blocks_current.get('voice')
        current_voice = session.get('voice')
        if anchor_voice == current_voice:
            return
        changed = False
        for block in blocks_current.get('blocks', []):
            if block.get('voice') == anchor_voice:
                block['voice'] = current_voice
                changed = True
        blocks_current['voice'] = current_voice
        session['blocks_current'] = blocks_current
    except Exception as e:
        exception_alert(session_id, f'sync_globals_to_blocks(): {e}')

def normalize_epub_zip(session_id:str, file_input:str)->str|None:
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return None
        with zipfile.ZipFile(file_input, 'r') as zf:
            names = [n for n in zf.namelist() if n and not n.endswith('/')]
            epubs = [n for n in names if n.lower().endswith('.epub')]
            if len(epubs) > 1:
                msg = legends['msg_zip_wrapper_nested'].format(count=len(epubs))
                print(msg)
                return None
            nested_epub = epubs[0] if epubs else None
            if nested_epub:
                # case 1 - a real .epub FILE sits inside the zip, just extract it verbatim
                target_name = f'{get_sanitized(Path(nested_epub).stem)}.epub'
                target_path = os.path.join(os.path.dirname(file_input), target_name)
                with open(target_path, 'wb') as out:
                    out.write(zf.read(nested_epub))
            else:
                # case 2/3 - epub contents are at root or under a single top dir
                root_mimetype = 'mimetype' in names
                prefix = ''
                if not root_mimetype:
                    dirs = {n.split('/', 1)[0] for n in names if '/' in n}
                    cands = [d for d in dirs if f'{d}/mimetype' in names and f'{d}/META-INF/container.xml' in names]
                    if len(cands) != 1:
                        msg = legends['msg_zip_wrapper_root'].format(count=len(cands))
                        print(msg)
                        return None
                    prefix = cands[0]
                stem = Path(prefix).stem if prefix else Path(file_input).stem
                target_name = f'{get_sanitized(stem)}.epub'
                target_path = os.path.join(os.path.dirname(file_input), target_name)
                strip = f'{prefix}/' if prefix else ''
                members = [n for n in names if n.startswith(strip)]
                mimetype_name = f'{strip}mimetype'
                if mimetype_name not in members:
                    msg = legends['msg_zip_wrapper_mimetype']
                    print(msg)
                    return None
                with zipfile.ZipFile(target_path, 'w') as out:
                    mt = zipfile.ZipInfo('mimetype')
                    mt.compress_type = zipfile.ZIP_STORED
                    out.writestr(mt, zf.read(mimetype_name))
                    for name in members:
                        if name == mimetype_name:
                            continue
                        arcname = name[len(strip):]
                        if not arcname:
                            continue
                        out.writestr(arcname, zf.read(name), zipfile.ZIP_DEFLATED)
        session = context.get_session(session_id)
        session['ebook'] = target_path
        session['filename_noext'] = os.path.splitext(os.path.basename(target_path))[0]
        session['epub_path'] = os.path.join(session['process_dir'], f"__{session['filename_noext']}.epub")
        msg = legends['msg_epub_zip_normalized'].format(src=Path(file_input).name, dst=Path(target_path).name)
        print(msg)
        return target_path
    except zipfile.BadZipFile:
        error = legends['error_zip_wrapper_bad'].format(file=file_input)
        print(error)
    except Exception as e:
        error = f'normalize_epub_zip(): {e}'
        exception_alert(session_id, error)
    return None

def legacy_codepages(lang:str|None)->list[str]:
    if not lang:
        return []
    if lang in language_legacy_codepages:
        return language_legacy_codepages[lang]
    return script_legacy_codepages.get(language_mapping.get(lang, {}).get('script'), [])

def decode_noise(text:str)->float:
    # share of the non-ASCII characters that are symbols or control characters: a wrong single byte code page turns
    # letters into them (Polish ś ą of an iso8859_2 file read as cp1250's ¶ ±), the right one seldom shows many
    sample = text[:1000000]
    non_ascii = len(re.findall(r'[^\x00-\x7f]', sample))
    return len(re.findall(r'(?=[^\x00-\x7f])[\p{S}\p{C}]', sample)) / non_ascii if non_ascii else 0.0

def decode_guess(raw:bytes, lang:str|None=None)->str:
    # charset_normalizer's guess (a requests dependency) among the legacy code pages of the book's language, then among
    # all, then those code pages, cp1252 and latin-1 strictly, latin-1 never fails. Unhinted it ranks close single byte
    # code pages badly: a cp1252 French .txt came out cp1257 (ç -> ē, à -> ą). A text written in another script than
    # its language's finds no match among them and gets the unhinted guess
    codepages = legacy_codepages(lang)
    try:
        from charset_normalizer import from_bytes
        if codepages:
            rank = {codecs.lookup(cp).name: i for i, cp in enumerate(codepages)}
            matches = list(from_bytes(raw, cp_isolation=codepages))
            if matches:
                # ranked by noise, then charset_normalizer's own chaos and coherence: chaos alone preferred cp1250 for
                # an iso8859_2 Polish .txt, and charset_normalizer 3.4 gives a koi8_r Russian .txt read as cp1251 no
                # chaos either. Ties left (cp949 / euc_kr, big5hkscs / cp950 on common text) go to the first, the superset
                ranked = [(round(decode_noise(text), 2), round(m.chaos, 2), -round(m.coherence, 2), rank.get(codecs.lookup(m.encoding).name, len(rank)), text) for m in matches for text in [str(m)]]
                return min(ranked)[4]
        best = from_bytes(raw).best()
        if best is not None:
            return str(best)
    except Exception:
        pass
    for codec in codepages + ['cp1252']:
        try:
            return raw.decode(codec)
        except UnicodeDecodeError:
            pass
    return raw.decode('latin-1')

def decode_utf8_lossy(raw:bytes)->tuple[str, int, bool]:
    # UTF-8 with its bad bytes dropped, how many were dropped, and whether UTF-8 dominates: the bytes that formed
    # multi-byte characters outnumber the dropped ones. A GBK or cp1252 text forms multi-byte UTF-8 only by chance,
    # a UTF-8 text with a few corrupt bytes forms little else
    text = raw.decode('utf-8', errors='ignore')
    kept = len(text.encode('utf-8'))
    dropped = len(raw) - kept
    multibyte = kept - len(text.encode('ascii', errors='ignore'))
    return text, dropped, multibyte > dropped

def read_text_file(path:str, lang:str|None=None)->str:
    # a .txt is not always UTF-8: Windows Notepad's "Unicode" writes UTF-16 with a BOM (FF FE), older files use a
    # local code page. Decode by BOM (UTF-32 LE before UTF-16 LE, both start with FF FE), then UTF-8, then a guess
    # hinted by lang, the book's ISO-639-3 language
    with open(path, 'rb') as f:
        raw = f.read()
    for bom, codec in ((codecs.BOM_UTF32_LE, 'utf-32'), (codecs.BOM_UTF32_BE, 'utf-32'), (codecs.BOM_UTF8, 'utf-8-sig'), (codecs.BOM_UTF16_LE, 'utf-16'), (codecs.BOM_UTF16_BE, 'utf-16')):
        if raw.startswith(bom):
            try:
                return raw.decode(codec)
            except UnicodeDecodeError:
                pass
            if codec != 'utf-8-sig':
                # a truncated last code unit or a lone surrogate: the BOM still names the codec
                return raw.decode(codec, errors='ignore')
            # a BOM vouches for the head of the file only: crash report 81e0f6a94f4f435c, a Chinese .txt whose
            # 'utf-8-sig' decode raised on a stray 0xbc at byte 42280. The body goes the BOM-less way below
            raw = raw[len(bom):]
            break
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        pass
    if not decode_utf8_lossy(raw)[2]:
        return decode_guess(raw, lang)
    # UTF-8 with damage: a truncated multi-byte character, a stray byte from a bad copy or download, chapters pasted
    # in from a GBK or cp1252 file. A guess over the whole file finds no codec for such a mix and ends on latin-1,
    # which garbles every character. Repaired line by line instead (0x0A is never inside a UTF-8, GBK, Big5 or
    # Shift_JIS character): a line still UTF-8 at heart drops its bad bytes, the others are decoded together by guess
    lines = []
    foreign = {}
    dropped = 0
    for i, line in enumerate(raw.split(b'\n')):
        try:
            lines.append(line.decode('utf-8'))
            continue
        except UnicodeDecodeError:
            pass
        line_text, line_dropped, line_utf8 = decode_utf8_lossy(line)
        if line_utf8:
            lines.append(line_text)
            dropped += line_dropped
        else:
            lines.append('')
            foreign[i] = line
    if foreign:
        decoded = decode_guess(b'\n'.join(foreign.values()), lang).split('\n')
        if len(decoded) != len(foreign):
            decoded = [decode_guess(line, lang) for line in foreign.values()]
        for i, line_text in zip(foreign, decoded):
            lines[i] = line_text
    msg = legends['msg_txt_encoding_repaired'].format(file=Path(path).name, dropped=dropped, lines=len(foreign))
    print(msg)
    return '\n'.join(lines)

def is_encrypted_ooxml(file_path:str)->bool:
    # a .docx / .pptx saved with a password is no zip but an OLE compound file holding the
    # EncryptionInfo and EncryptedPackage streams ([MS-OFFCRYPTO] 2.3.4). A legacy .doc / .ppt is one too, without them
    try:
        with open(file_path, 'rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            if mm[:8] != b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1':
                return False
            # directory entry, 128 bytes aligned: UTF-16LE name zero padded to 64 bytes, name length with its terminator, type 2 = stream
            entry = 'EncryptedPackage'.encode('utf-16-le').ljust(64, b'\x00') + (34).to_bytes(2, 'little') + b'\x02'
            pos = mm.find(entry, 512)
            while pos != -1:
                if pos % 128 == 0:
                    return True
                pos = mm.find(entry, pos + 1)
    except (OSError, ValueError):
        pass
    return False

def convert2epub(session_id:str)->bool:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session['cancellation_requested']:
            return False
        try:
            title = False
            author = False
            ebook_convert = shutil.which('ebook-convert')
            if not ebook_convert:
                error = legends['error_ebook_convert_missing']
                print(error)
                return False
            file_input = session['ebook']
            if os.path.getsize(file_input) == 0:
                error = legends['error_input_file_empty'].format(file=file_input)
                print(error)
                return False
            file_ext = os.path.splitext(file_input)[1].lower()
            if file_ext not in ebook_formats:
                error = legends['error_unsupported_file_format'].format(ext=file_ext)
                print(error)
                return False
            if file_ext == '.zip':
                file_input = normalize_epub_zip(session_id, file_input)
                if file_input is None:
                    return False
                file_ext = '.epub'
            if file_ext == '.txt':
                # written back below as plain UTF-8 for ebook-convert, whatever the source encoding
                text = read_text_file(file_input, session['language'])
                text = text.replace('\r\n', '\n')
                text = re.sub(r'\n{2,}', f".{TTS_SML['pause']['static']}", text)
                with open(file_input, 'w', encoding='utf-8') as f:
                    f.write(text)
            elif file_ext == '.pdf':
                import pymupdf
                msg = legends['msg_pdf_flatten']
                print(msg)
                try:
                    doc = pymupdf.open(file_input)
                except pymupdf.FileDataError:
                    # not a PDF mupdf can read (no objects found: another format renamed to .pdf, or a broken download)
                    # User error, not a crash to report
                    error = legends['error_invalid_document'].format(name=os.path.basename(file_input), ext=file_ext)
                    print(error)
                    show_alert(session_id, {"type": "error", "msg": error})
                    return False
                if doc.needs_pass:
                    # a user password is needed to read anything (metadata None, every page raises)
                    # User error, not a crash to report. An owner password alone opens and reads fine
                    doc.close()
                    error = legends['error_encrypted_document'].format(name=os.path.basename(file_input))
                    print(error)
                    show_alert(session_id, {"type": "error", "msg": error})
                    return False
                file_meta = doc.metadata
                filename_noext = os.path.splitext(os.path.basename(session['ebook']))[0]
                title = file_meta.get('title') or filename_noext
                author = file_meta.get('author') or False
                xhtml_pages = []
                for i, page in enumerate(doc):
                    has_text = page.get_text('text').strip()
                    if has_text:
                        try:
                            xhtml_content = page.get_text('xhtml').strip()
                        except Exception as e:
                            print(f'Error extracting text from page {i+1}: {e}')
                            xhtml_content = ''
                        error = None
                    else:
                        xhtml_content = ''
                        error = None
                    if not xhtml_content:
                        msg = legends['msg_page_image_ocr'].format(page=i+1)
                        show_alert(session_id, {"type": "warning", "msg": msg})
                        pix = page.get_pixmap(dpi=300)
                        img = Image.open(io.BytesIO(pix.tobytes('png')))
                        xhtml_content, error = ocr2xhtml(img, session['language'])
                    if xhtml_content:
                        xhtml_pages.append(xhtml_content)
                    else:
                        show_alert(session_id, {"type": "warning", "msg": error})
                if xhtml_pages:
                    xhtml_body = '\n'.join(xhtml_pages)
                    xhtml_text = (
                        '<?xml version="1.0" encoding="utf-8"?>\n'
                        '<html xmlns="http://www.w3.org/1999/xhtml">\n'
                        '<head>\n'
                        f'<meta charset="utf-8"/>\n<title>{title}</title>\n'
                        '</head>\n'
                        '<body>\n'
                        f'{xhtml_body}\n'
                        '</body>\n'
                        '</html>\n'
                    )
                    file_input = os.path.join(session['process_dir'], f'{filename_noext}.xhtml')
                    with open(file_input, 'w', encoding='utf-8') as html_file:
                        html_file.write(xhtml_text)
                else:
                    return False
            elif file_ext == '.pptx':
                from html import escape as html_escape
                from pptx import Presentation as PptxPresentation
                from pptx.exc import PackageNotFoundError as PptxPackageNotFoundError
                filename_noext = os.path.splitext(os.path.basename(session['ebook']))[0]
                msg = legends['msg_presentation_extract'].format(ext=file_ext)
                print(msg)
                try:
                    prs = PptxPresentation(file_input)
                except (PptxPackageNotFoundError, zipfile.BadZipFile, zlib.error) as e:
                    # PackageNotFoundError: not a zip at all (saved with a password, another format renamed to .pptx, or a broken download)
                    # BadZipFile / zlib.error: a zip whose central directory or a member is damaged (a broken download)
                    # either way not a readable OOXML document. User error, not a crash to report
                    if isinstance(e, PptxPackageNotFoundError) and is_encrypted_ooxml(file_input):
                        error = legends['error_encrypted_document'].format(name=os.path.basename(file_input))
                    else:
                        error = legends['error_invalid_document'].format(name=os.path.basename(file_input), ext=file_ext)
                    print(error)
                    show_alert(session_id, {"type": "error", "msg": error})
                    return False
                title = prs.core_properties.title or filename_noext
                author = prs.core_properties.author or False
                xhtml_pages = []
                for i, slide in enumerate(prs.slides):
                    slide_texts = []
                    slide_images = []
                    for shape in slide.shapes:
                        if shape.has_text_frame:
                            for para in shape.text_frame.paragraphs:
                                text = para.text.strip()
                                if text:
                                    slide_texts.append(text)
                        if shape.has_table:
                            for row in shape.table.rows:
                                row_texts = [c.text.strip() for c in row.cells if c.text.strip()]
                                if row_texts:
                                    slide_texts.append(' | '.join(row_texts))
                        try:
                            slide_images.append(shape.image.blob)
                        except (AttributeError, ValueError):
                            pass
                    if slide_texts:
                        xhtml_content = '\n'.join(f'<p>{html_escape(t)}</p>' for t in slide_texts)
                    elif slide_images:
                        msg = legends['msg_slide_image_ocr'].format(slide=i+1)
                        show_alert(session_id, {"type": "warning", "msg": msg})
                        xhtml_parts = []
                        for blob in slide_images:
                            img = Image.open(io.BytesIO(blob))
                            xhtml_content, error = ocr2xhtml(img, session['language'])
                            if xhtml_content:
                                xhtml_parts.append(xhtml_content)
                            else:
                                show_alert(session_id, {"type": "warning", "msg": error})
                        xhtml_content = '\n'.join(xhtml_parts) if xhtml_parts else ''
                    else:
                        xhtml_content = ''
                    if xhtml_content:
                        xhtml_pages.append(xhtml_content)
                if xhtml_pages:
                    xhtml_body = '\n'.join(xhtml_pages)
                    xhtml_text = (
                        '<?xml version="1.0" encoding="utf-8"?>\n'
                        '<html xmlns="http://www.w3.org/1999/xhtml">\n'
                        '<head>\n'
                        f'<meta charset="utf-8"/>\n<title>{title}</title>\n'
                        '</head>\n'
                        '<body>\n'
                        f'{xhtml_body}\n'
                        '</body>\n'
                        '</html>\n'
                    )
                    file_input = os.path.join(session['process_dir'], f'{filename_noext}.xhtml')
                    with open(file_input, 'w', encoding='utf-8') as html_file:
                        html_file.write(xhtml_text)
                else:
                    return False
            elif file_ext == '.docx':
                from docx import Document as DocxDocument
                from docx.opc.exceptions import PackageNotFoundError as DocxPackageNotFoundError
                filename_noext = os.path.splitext(os.path.basename(session['ebook']))[0]
                try:
                    docx_doc = DocxDocument(file_input)
                except (DocxPackageNotFoundError, zipfile.BadZipFile, zlib.error, KeyError) as e:
                    # PackageNotFoundError: not a zip at all (saved with a password, a .doc or another format renamed to .docx, or a broken download)
                    # BadZipFile / zlib.error: a zip whose central directory or a member is damaged (a broken download)
                    # KeyError officeDocument: a zip whose [Content_Types].xml lacks the officeDocument relationship
                    # either way not a readable OOXML document. User error, not a crash to report
                    if isinstance(e, KeyError) and 'officeDocument' not in str(e):
                        raise
                    if isinstance(e, DocxPackageNotFoundError) and is_encrypted_ooxml(file_input):
                        error = legends['error_encrypted_document'].format(name=os.path.basename(file_input))
                    else:
                        error = legends['error_invalid_document'].format(name=os.path.basename(file_input), ext=file_ext)
                    print(error)
                    show_alert(session_id, {"type": "error", "msg": error})
                    return False
                all_text = ''.join(p.text.strip() for p in docx_doc.paragraphs)
                if not all_text:
                    for table in docx_doc.tables:
                        for row in table.rows:
                            for cell in row.cells:
                                all_text += cell.text.strip()
                                if all_text:
                                    break
                            if all_text:
                                break
                        if all_text:
                            break
                if not all_text:
                    msg = legends['msg_docx_no_text_ocr']
                    print(msg)
                    title = docx_doc.core_properties.title or filename_noext
                    author = docx_doc.core_properties.author or False
                    xhtml_pages = []
                    for rel in docx_doc.part.rels.values():
                        if 'image' in rel.reltype:
                            try:
                                img = Image.open(io.BytesIO(rel.target_part.blob))
                                xhtml_content, error = ocr2xhtml(img, session['language'])
                                if xhtml_content:
                                    xhtml_pages.append(xhtml_content)
                                else:
                                    show_alert(session_id, {"type": "warning", "msg": error})
                            except Exception as e:
                                print(f'Error processing embedded image: {e}')
                    if xhtml_pages:
                        xhtml_body = '\n'.join(xhtml_pages)
                        xhtml_text = (
                            '<?xml version="1.0" encoding="utf-8"?>\n'
                            '<html xmlns="http://www.w3.org/1999/xhtml">\n'
                            '<head>\n'
                            f'<meta charset="utf-8"/>\n<title>{title}</title>\n'
                            '</head>\n'
                            '<body>\n'
                            f'{xhtml_body}\n'
                            '</body>\n'
                            '</html>\n'
                        )
                        file_input = os.path.join(session['process_dir'], f'{filename_noext}.xhtml')
                        with open(file_input, 'w', encoding='utf-8') as html_file:
                            html_file.write(xhtml_text)
                    else:
                        return False
            elif file_ext in ['.png', '.jpg', '.jpeg', '.tif', '.tiff', '.bmp']:
                filename_noext = os.path.splitext(os.path.basename(session['ebook']))[0]
                msg = legends['msg_image_ocr'].format(ext=file_ext)
                print(msg)
                img = Image.open(file_input)
                xhtml_pages = []
                page_count = 0
                for i, frame in enumerate(ImageSequence.Iterator(img)):
                    page_count += 1
                    frame = frame.convert('RGB')
                    xhtml_content, error = ocr2xhtml(frame, session['language'])
                    if xhtml_content:
                        xhtml_pages.append(xhtml_content)
                    else:
                        show_alert(session_id, {"type": "warning", "msg": error})
                if xhtml_pages:
                    xhtml_body = '\n'.join(xhtml_pages)
                    xhtml_text = (
                        '<?xml version="1.0" encoding="utf-8"?>\n'
                        '<html xmlns="http://www.w3.org/1999/xhtml">\n'
                        '<head>\n'
                        f'<meta charset="utf-8"/>\n<title>{filename_noext}</title>\n'
                        '</head>\n'
                        '<body>\n'
                        f'{xhtml_body}\n'
                        '</body>\n'
                        '</html>\n'
                    )
                    file_input = os.path.join(session['process_dir'], f'{filename_noext}.xhtml')
                    with open(file_input, 'w', encoding='utf-8') as html_file:
                        html_file.write(xhtml_text)
                    print(f'OCR completed for {page_count} image page(s).')
                else:
                    return False
            env = dict(os.environ)
            for key in ('PYTHONPATH', 'PYTHONHOME', 'PYTHONSTARTUP', 'PYTHONEXECUTABLE', 'PYTHONNOUSERSITE', 'LD_LIBRARY_PATH', 'LD_PRELOAD', 'DYLD_LIBRARY_PATH', 'DYLD_INSERT_LIBRARIES'):
                env.pop(key, None)
            prefixes = [os.path.normcase(os.path.normpath(p)) for p in (os.environ.get('CONDA_PREFIX'), os.environ.get('VIRTUAL_ENV'), sys.prefix if sys.prefix != sys.base_prefix else None) if p]
            env['PATH'] = os.pathsep.join([p for p in env.get('PATH', '').split(os.pathsep) if p and not any(os.path.normcase(os.path.normpath(p)) == pre or os.path.normcase(os.path.normpath(p)).startswith(pre + os.sep) for pre in prefixes)])
            env.setdefault('LANG', 'C.UTF-8')
            env.setdefault('LC_ALL', 'C.UTF-8')
            if sys.platform == systems['LINUX'] and not env.get('DISPLAY') and not env.get('WAYLAND_DISPLAY'):
                env.setdefault('QT_QPA_PLATFORM', 'offscreen')
            cmd_prefix = [ebook_convert]
            if sys.platform != systems['WINDOWS']:
                try:
                    with open(ebook_convert, 'rb') as f:
                        head = f.readline(256)
                    if head.startswith(b'#!'):
                        shebang = head[2:].decode('utf-8', 'replace').strip()
                        if shebang.startswith('/usr/bin/env') and 'python' in shebang:
                            interpreter = shutil.which(shebang.split()[-1], path=env['PATH'])
                            if interpreter:
                                cmd_prefix = [interpreter, ebook_convert]
                except OSError:
                    pass
            msg = f"Running command: {' '.join(cmd_prefix)} {file_input} {session['epub_path']}"
            print(msg)
            cmd = cmd_prefix + [
                    file_input, session['epub_path'],
                    '--input-encoding=utf-8',
                    '--output-profile=generic_eink',
                    '--flow-size=0',
                    '--chapter-mark=pagebreak',
                    '--page-breaks-before',
                    "//*[name()='h1' or name()='h2' or name()='h3' or name()='h4' or name()='h5']",
                    '--disable-font-rescaling',
                    '--pretty-print',
                    '--smarten-punctuation',
                    '--verbose'
                ]
            if title:
                cmd += ['--title', title]
            if author:
                cmd += ['--authors', author]
            result = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding='utf-8',
                # calibre is a frozen python that ignores PYTHONUTF8: on Windows its --verbose log (title, authors,
                # paths) comes in the ANSI code page, and a strict decode killed subprocess' reader thread (crash
                # report 9b817267de6f4244, Russian Windows: byte 0xc0, 'А' in cp1251), stdout and stderr then None
                errors='replace',
                env=env
            )
            if result.returncode != 0:
                error = f'ebook-convert exited {result.returncode}\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}'
                print(error)
                show_alert(session_id, {"type": "error", "msg": error})
                return False
            if not os.path.exists(session['epub_path']) or os.path.getsize(session['epub_path']) == 0:
                error = legends['error_ebook_convert_no_output'].format(path=session['epub_path'])
                print(error)
                return False
            print(result.stdout)
            return True
        except subprocess.CalledProcessError as e:
            DependencyError(e)
            error = f'convert2epub subprocess.CalledProcessError: {e.stderr}'
            print(error)
            return False
        except FileNotFoundError as e:
            DependencyError(e)
            error = f'convert2epub FileNotFoundError: {e}'
            print(error)
            return False
        except Exception as e:
            DependencyError(e)
            error = f'convert2epub error: {e}'
            print(error)
            return False

def get_ebook_title(epubBook:EpubBook, all_docs:list[Any])->str|None:
    # 1. Try metadata (official EPUB title)
    meta_title = epubBook.get_metadata('DC','title')
    if meta_title and meta_title[0][0].strip():
        return meta_title[0][0].strip()
    # 2. Try <title> in the head of the first XHTML document
    if all_docs:
        html = all_docs[0].get_content().decode('utf-8')
        soup = BeautifulSoup(html,'html.parser')
        title_tag = soup.select_one('head > title')
        if title_tag and title_tag.text.strip():
            return title_tag.text.strip()
        # 3. Try <img alt = '…'> if no visible <title>
        img = soup.find('img',alt = True)
        if img:
            alt = img['alt'].strip()
            if alt and 'cover' not in alt.lower():
                return alt
    return None

def get_toc_titles(epubBook:EpubBook, spine_names:set[str])->dict[str, str]:
    # spine file name (opf relative) -> the TOC title pointing into it, nested sections included. EPUB3 nav hrefs come
    # back opf relative from ebooklib, NCX hrefs stay relative to the .ncx file, so both bases are tried.
    # A file reached by several entries keeps the first one, unless a later one points at the file itself (no #fragment).
    # Placeholders calibre writes when the source has no TOC (Start, Unknown, (unlabeled), part0003.html) are not titles
    nav_dirs = [posixpath.dirname(item.get_name()) for item in epubBook.get_items_of_type(ebooklib.ITEM_NAVIGATION)]
    toc_junk = re.compile(r'^(?:start|unknown|untitled|\(unlabeled\))$|\.x?html?$', re.IGNORECASE)
    titles:dict = {}
    is_anchor:dict = {}

    def _resolve(href:str)->tuple[str|None, bool]:
        path, _, fragment = unquote(href).partition('#')
        if not path:
            return None, False
        for base in ['', *nav_dirs]:
            name = posixpath.normpath(posixpath.join(base, path))
            if name in spine_names:
                return name, bool(fragment)
        return None, False

    def _walk(nodes:list)->None:
        for node in nodes:
            entry, children = node if isinstance(node, tuple) else (node, [])
            title = ' '.join(str(getattr(entry, 'title', '') or '').split())
            name, anchor = _resolve(str(getattr(entry, 'href', '') or ''))
            if title and name and not toc_junk.search(title):
                if name not in titles or (is_anchor[name] and not anchor):
                    titles[name] = title
                    is_anchor[name] = anchor
            _walk(children)

    _walk(epubBook.toc or [])
    return titles

def get_epub_series(epubBook:EpubBook)->tuple[str|None, str|None]:
    # series lives in opf <meta>, not in DC: calibre/EPUB2 writes <meta name="calibre:series" content="..."/> and
    # calibre:series_index, EPUB3 a <meta property="belongs-to-collection" id="x"> refined by collection-type
    # and group-position. ebooklib files these under a prefix or a namespace depending on the opf nsmap, so scan all
    def _index(value:Any)->str|None:
        try:
            num = float(str(value).strip())
        except (TypeError, ValueError):
            return None
        if not math.isfinite(num) or num < 0:
            return None
        return str(int(num)) if num.is_integer() else f'{num:.2f}'.rstrip('0').rstrip('.')

    try:
        calibre_series = None
        calibre_index = None
        collections:dict = {}
        refines:dict = {}
        for names in (getattr(epubBook, 'metadata', None) or {}).values():
            for items in names.values():
                for value, attributes in items:
                    attributes = attributes or {}
                    text = ' '.join(str(attributes.get('content') or value or '').split())
                    if attributes.get('name') == 'calibre:series':
                        calibre_series = calibre_series or text or None
                    elif attributes.get('name') == 'calibre:series_index':
                        calibre_index = calibre_index or text or None
                    elif attributes.get('property') == 'belongs-to-collection' and attributes.get('id'):
                        collections[attributes['id']] = text
                    elif attributes.get('refines') and attributes.get('property'):
                        refines.setdefault(attributes['refines'].lstrip('#'), {})[attributes['property']] = text
        # EPUB3 first, same order and collection types as calibre
        for collection_id, name in collections.items():
            props = refines.get(collection_id, {})
            if name and props.get('collection-type') in ['series', 'set']:
                return name, _index(props.get('group-position'))
        if calibre_series:
            return calibre_series, _index(calibre_index)
    except Exception as e:
        error = f'get_epub_series(): {e}'
        print(error)
    return None, None

def get_cover_items(epubBook:EpubBook)->list:
    # the images that can be the cover, the most likely first.
    # EPUB3 marks its cover with the cover-image property, the only one ebooklib reads (ITEM_COVER). EPUB2 names it
    # in <meta name="cover" content="<id>"/> (an href in some books), which ebooklib leaves in the metadata, under
    # "cover" or "meta" depending on its version: convert2epub() always gives calibre's EPUB2 output, so ITEM_COVER
    # was empty for every book and only the images named cover were found (no cover for images/00001.jpeg, a
    # backcover.jpeg listed first taken for the front one). The images named cover come last
    candidates = list(epubBook.get_items_of_type(ebooklib.ITEM_COVER))
    for tags in epubBook.metadata.values():
        for entries in tags.values():
            for _, attrs in entries:
                if isinstance(attrs, dict) and str(attrs.get('name', '')).lower() == 'cover' and attrs.get('content'):
                    item = epubBook.get_item_with_id(attrs['content']) or epubBook.get_item_with_href(attrs['content'])
                    if item is not None and (item.media_type or '').startswith('image/'):
                        candidates.append(item)
    candidates += [item for item in epubBook.get_items_of_type(ebooklib.ITEM_IMAGE) if 'cover' in item.file_name.lower() or 'cover' in item.get_id().lower()]
    # one try per item, in the order above: the meta cover is often the cover-image or named cover too
    return list({id(item): item for item in candidates}.values())

def has_script_text(text:str, lang:str)->bool:
    # at least two letters of the language's own script: a decoration of the cover is read as one (二)
    script = language_mapping.get(lang, {}).get('script')
    if not script:
        return True
    letters = script_classes.get(script, rf'\p{{{script}}}')
    return len(re.findall(rf'[{letters}]', text)) > 1

def get_cover(epubBook:EpubBook, session_id:str)->str|None|bool:
    # the cover saved as jpg, None when the epub has no cover PIL can read, False when cancelled or failed. A cover
    # that does not decode is skipped for the next one and none is no reason to stop: an svg cover-image (ebooklib
    # lists image/svg+xml with the images) or a broken file failed every conversion of the book with "get_cover()
    # failed!" (bug 87f941fe0b57c941: UnidentifiedImageError). A jpg that cannot be written is False, not None: a full
    # disk is no missing cover. None, not True as before: finalize_audiobook() opened session['cover'] True as file
    # descriptor 1 for the cover of an epub without one
    try:
        session = context.get_session(session_id)
        if session and session.get('id', False):
            if session['cancellation_requested']:
                return False
            if not session['process_dir'] or not session['filename_noext']:
                return False
            cover_path = os.path.join(session['process_dir'], session['filename_noext'] + '.jpg')
            for item in get_cover_items(epubBook):
                cover_image = item.get_content()
                if not cover_image:
                    continue
                # encoded in memory: a cover PIL cannot decode, convert or encode is skipped, but a write failure on
                # cover_path (ENOSPC, EACCES, EROFS...) is the storage, not the cover, and stops the conversion
                try:
                    image = Image.open(io.BytesIO(cover_image))
                    # open() reads the header only: a truncated file fails at load()
                    image.load()
                    # JPEG has no alpha nor palette (RGBA, LA, P) and players handle CMYK poorly
                    if image.mode not in ('RGB', 'L'):
                        image = image.convert('RGB')
                    jpeg = io.BytesIO()
                    image.save(jpeg, format='JPEG')
                except Exception as e:
                    print(f'get_cover() skipped {item.file_name}: {e}')
                    continue
                try:
                    with open(cover_path, 'wb') as f:
                        f.write(jpeg.getvalue())
                except Exception:
                    # no half-written jpg left: a session loaded again takes cover_path when it exists
                    if os.path.exists(cover_path):
                        os.remove(cover_path)
                    raise
                return cover_path
            return None
        return False
    except Exception as e:
        DependencyError(e)
        return False

def get_note_marker(ref:Tag)->str:
    return ref.get_text(strip=True).strip('[]().:, ')

def find_noterefs(soup:BeautifulSoup)->list[Tag]:
    # explicit markup first, then heuristic links: marker-like text + (superscript, [bracketed] or note-like fragment)
    explicit = soup.select(footnote_markup['REF'])
    explicit_ids = {id(node) for node in explicit}
    in_notes = {id(node) for node in soup.select(footnote_markup['BODY']) if node.name not in ('a', 'sup', 'span')}
    refs = []
    seen = set()
    for node in explicit + soup.select('a[href*="#"]'):
        if id(node) in seen or any(id(p) in seen or id(p) in in_notes for p in node.parents):
            continue
        if id(node) not in explicit_ids:
            text = node.get_text(strip=True)
            if not footnote_marker_re.match(text):
                continue
            if not (node.find_parent('sup') or node.find('sup') or text.startswith('[') or footnote_href_re.search(node['href'])):
                continue
        seen.add(id(node))
        refs.append(node)
    return refs

def get_note_targets(all_docs:list[Any])->dict[str, dict[str, str]]:
    # {doc_name: {fragment: marker}} for every noteref, endnotes usually live in another doc than their markers
    note_targets = {}
    for doc in all_docs:
        try:
            doc_name = posixpath.normpath(doc.get_name())
            soup = BeautifulSoup(doc.get_body_content(), 'html.parser')
            for ref in find_noterefs(soup):
                link = ref if ref.name == 'a' and ref.get('href') else ref.find('a', href=True)
                if not link:
                    continue
                path, _, frag = link['href'].partition('#')
                if not frag or ':' in path:
                    continue
                target_doc = posixpath.normpath(posixpath.join(posixpath.dirname(doc_name), unquote(path))) if path else doc_name
                note_targets.setdefault(target_doc, {}).setdefault(unquote(frag), get_note_marker(ref))
        except Exception as e:
            print(f'get_note_targets() skipped {doc.get_name()}: {e}')
    return note_targets

def get_note_block(anchor:Tag, marker:str)->Tag|None:
    # a note opens with its anchor and its marker ("1", "[1]", "1."), anything else is running text and is kept
    block = anchor if anchor.name in footnote_markup['BLOCK'] else anchor.find_parent(footnote_markup['BLOCK'])
    if block is None or not marker or block.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        return None
    prefix = ''
    if block is not anchor:
        for node in block.descendants:
            if node is anchor:
                break
            if isinstance(node, NavigableString):
                prefix += node
    if prefix.strip().strip('[]().:, ') not in ('', marker):
        return None
    if not re.match(rf'^[\[\(]?\s*{re.escape(marker)}(?!\w)', block.get_text(' ', strip=True)):
        return None
    return block

def remove_footnotes(soup:BeautifulSoup, note_targets:dict|None=None)->int:
    # returns the number of note bodies removed (markers not counted)
    removed = 0
    # 1) note bodies declared by markup
    for node in soup.select(footnote_markup['BODY']):
        if node.decomposed or node.name in ('html', 'body'):
            continue
        if node.name not in ('a', 'sup', 'span'):
            removed += 1
        node.decompose()
    # 2) notes only reachable through a noteref href (kindle/docx sources converted by calibre often carry no semantics)
    if note_targets:
        anchors = {}
        for tag in soup.find_all(True):
            for key in (tag.get('id'), tag.get('name')):
                if key:
                    anchors.setdefault(key, tag)
        for frag, marker in note_targets.items():
            anchor = anchors.get(frag)
            if anchor is None or anchor.decomposed:
                continue
            block = get_note_block(anchor, marker)
            if block is not None:
                block.decompose()
                removed += 1
    # 3) in-text markers, with their <sup> wrapper when it holds nothing else
    for ref in find_noterefs(soup):
        if ref.decomposed:
            continue
        parent = ref.parent
        if parent is not None and parent.name == 'sup' and parent.get_text(strip=True) == ref.get_text(strip=True):
            parent.decompose()
        else:
            ref.decompose()
    return removed

def remove_nav_lists(soup:BeautifulSoup)->int:
    # inline tables of contents, read otherwise as one unpunctuated line ("Chapter one Chapter two... 156 157 158") that
    # AR engines (Higgs) cannot end: <nav>, and lists whose text is all in 3+ links inside the book (calibre's FB2 input
    # writes the whole TOC, notes included, as <ul><li><a href="#TOC_...">). Returns the number removed
    removed = 0
    for node in soup.find_all('nav'):
        if not node.decomposed:
            node.decompose()
            removed += 1
    for node in soup.find_all(['ul', 'ol']):
        if node.decomposed:
            continue
        links = {id(a) for a in node.find_all('a', href=True) if not re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', a['href'].strip())}
        if len(links) < 3:
            continue
        if all(id(s.find_parent('a')) in links for s in node.find_all(string=True) if s.strip()):
            node.decompose()
            removed += 1
    return removed

def get_number_words(number:int, lang:str, lang_iso1:str, is_num2words_compat:bool)->list[str]:
    # every way a title may write a number, as title_key(): first as numbers2words() reads it (a language without num2words
    # too), then from language_math_phonemes, or as an ordinal in each gender the language has (premier, première, erste, erstes)
    cardinal = title_key(set_formatted_number(str(number), lang, lang_iso1, is_num2words_compat))
    words = {language_math_phonemes.get(lang, {}).get(str(number), '')}
    if is_num2words_compat:
        try:
            ordinal = num2words(number, lang=lang_iso1.replace('zh', 'zh_CN'), to='ordinal')
            rules = language_ordinal_before.get(lang, {})
            words |= {ordinal, rules.get('spoken', {}).get(number, '')}
            forms = [(ordinal, dict(endings)) for endings in rules.get('endings', {}).values()]
            for entry in language_ordinal_suffixes.get(lang, {}).get('suffixes', []):
                if entry.get('only', number) == number:
                    forms.append((entry.get('spoken', '{ordinal}').format(ordinal=ordinal), entry.get('endings', {})))
            words |= {' '.join(get_suffixed_words(word, endings) for word in spoken.split()) for spoken, endings in forms}
        except Exception:
            pass
    return [cardinal, *({title_key(word) for word in words} - {'', cardinal})]

@functools.lru_cache(maxsize=4)
def get_chapter_labels(lang:str, lang_iso1:str, is_num2words_compat:bool, toc_titles:tuple[str, ...])->tuple[re.Pattern|None, dict[str, int]]:
    # the pattern of the book's chapter labels (Chapter 1, Erstes Kapitel, 第1章, 1-тарау), matching a title_key(), and the
    # numbers written in words it knows. The words naming a chapter are the language's ones, and the ones the TOC counts
    # with (Canto 1, Canto 2), so any language has them without an entry in chapter_word_mapping. Never its other words:
    # a part or a section holds chapters
    def _alt(words:Any)->str:
        return '|'.join(map(re.escape, sorted(words, key=len, reverse=True)))

    mapped = chapter_word_mapping.get(lang, [])
    names = {title_key(word) for word in chapter_name_mapping.get(lang, mapped[:1])}
    others = {title_key(word) for word in mapped} - names
    counted:dict = {}
    numbers = set(range(1, 101))
    for title in toc_titles:
        m = chapter_count_re.match(title_key(roman2number(title, lang)))
        if m:
            counted.setdefault(m['before'] or m['after'], set()).add(int(m['num']))
            numbers.add(int(m['num']))
    names |= {word for word, counts in counted.items() if word not in others and any(n + 1 in counts for n in counts)}
    if not names:
        return None, {}
    forms = {number: get_number_words(number, lang, lang_iso1, is_num2words_compat) for number in sorted(numbers)}
    # a cardinal is never taken for another number written the same way
    number_words = {words[0]: number for number, words in forms.items()}
    for number, words in forms.items():
        for word in words[1:]:
            number_words.setdefault(word, number)
    no_space = any(no_space_script_re.search(name) for name in names)
    gap = r'\s*' if no_space else r'\s+'
    name, word = f'(?:{_alt(names)})', f'(?P<word>{_alt(number_words)})'
    digits = r'(?P<digits>\d{1,5})(?!\d)'
    # 第1章, 제1장: the ordinal mark of the CJK numbers
    label = rf'(?:{name}(?:\s*{digits}|{gap}{word})|[第제]?\s*(?:{digits}[.,]?\s*|{word}{gap}){name})'
    return re.compile(label + ('' if no_space else r'(?![\p{L}\p{M}\p{N}])')), number_words

def get_chapter_number(title:str, labels:tuple[re.Pattern|None, dict[str, int]], whole:bool=False)->int|None:
    # the number of the chapter label opening a title, or being all of it
    pattern, number_words = labels
    if pattern is None:
        return None
    m = pattern.fullmatch(title_key(title)) if whole else pattern.match(title_key(title))
    if not m:
        return None
    return int(m['digits']) if m['digits'] else number_words[m['word']]

def join_split_chapter(number_text:str, title:str, continuation:str, lang:str, lang_iso1:str, is_num2words_compat:bool, toc_titles:tuple[str, ...])->str|None:
    # A standalone heading with a pause is followed by an untitled spine item with
    # one subtitle and prose. Keep the TOC label and the speech text as imported.
    heading = re.fullmatch(r'([^;\[\]]+);\s*\[pause\](?:\[break\])?\s*', number_text)
    if not heading:
        return None
    subtitle, separator, body = continuation.partition('; [pause][break]')
    if not separator or not subtitle.strip() or '[' in subtitle or ';' in subtitle:
        return None
    if not body.strip() or body.lstrip().startswith('[') or '; [pause]' in body.partition('[break]')[0]:
        return None
    # The TOC can include a subtitle, but the first spine item must contain only the
    # number, the same one. A subtitle being a chapter label is the next chapter.
    labels = get_chapter_labels(lang, lang_iso1, is_num2words_compat, toc_titles)
    number = get_chapter_number(heading[1], labels, whole=True)
    if number is None or number != get_chapter_number(roman2number(title, lang), labels) or get_chapter_number(subtitle, labels) is not None:
        return None
    return f"{heading[1]}; {subtitle}; [pause] {body.lstrip()}"

def get_blocks(session_id:str, epubBook:EpubBook)->list:
    try:
        msg = legends['msg_vocab_warning']
        print(msg)
        session = context.get_session(session_id)
        if session and session.get('id', False):
            if session['cancellation_requested']:
                return []
            # Manifest order can differ from the spine's reading order.
            spine_ids = {item[0]: i for i, item in enumerate(epubBook.spine)}
            # Filter only spine documents (i.e., reading order)
            all_docs = [
                item for item in epubBook.get_items_of_type(ebooklib.ITEM_DOCUMENT)
                if item.id in spine_ids
            ]
            if not all_docs:
                error = legends['error_no_document_body']
                print(error)
                return []
            # TOC (Table of Contents): the chapter title of each block, kept as written (metadata, not speech)
            toc_titles = {}
            try:
                toc_titles = get_toc_titles(epubBook, {posixpath.normpath(doc.get_name()) for doc in all_docs})
            except Exception as toc_error:
                error = legends['error_toc_extract'].format(e=toc_error)
                show_alert(session_id, {"type": "warning", "msg": error})
            title = get_ebook_title(epubBook, all_docs)
            note_targets = get_note_targets(all_docs)
            # words the whole book writes in lowercase or capitalized: an all caps word (SECRET) is not spelled like an acronym (CIA),
            # and the roman numbers its titles count with (I, II, III): a title word made of roman letters (DIX, MIX) is not a number
            from html import unescape as html_unescape
            known_words = set()
            doc_bodies = []
            doc_texts = []
            doc_paragraphs = []
            for doc in all_docs:
                doc_body = doc.get_body_content()
                doc_body = doc_body.decode('utf-8', errors='replace') if isinstance(doc_body, bytes) else (doc_body or '')
                doc_body = re.sub(r'<(script|style)\b.*?</\1\s*>', ' ', doc_body, flags=re.DOTALL | re.IGNORECASE)
                doc_bodies.append(doc_body)
                doc_texts.append(html_unescape(re.sub(r'<[^>]+>', ' ', doc_body)))
                doc_paragraphs.append(html_unescape(re.sub(r'<[^>]+>', ' ', paragraph_tags_re.sub('\ue000', doc_body))))
                known_words |= get_known_words(doc_texts[-1])
            title_romans = get_title_romans(doc_bodies)
            # and the abbreviations it writes, for the ones abbreviations_mapping does not have
            known_abbrs = get_abbreviations('\n'.join(doc_texts))
            # and the words it starts its sentences with, for the full stop after an acronym (in the U.S. The, not the U.S. Army)
            sentence_words = get_sentence_words('\ue000'.join(doc_paragraphs))
            blocks = []
            stanza_nlp = False
            if session['language'] in year_to_decades_languages:
                try:
                    stanza_model = f"stanza-{session['language_iso1']}"
                    stanza_nlp = loaded_tts.get(stanza_model, False)
                    if stanza_nlp:
                        msg = legends['msg_nlp_model_loaded'].format(model=stanza_model)
                        print(msg)
                    else:
                        use_gpu = True if (
                            (session['device'] == devices['CUDA']['proc'] and devices['CUDA']['found']) or
                            (session['device'] == devices['ROCM']['proc'] and devices['ROCM']['found']) or
                            (session['device'] == devices['XPU']['proc'] and devices['XPU']['found']) or
                            (session['device'] == devices['JETSON']['proc'] and devices['JETSON']['found'])
                        ) else False
                        # the first model of a conversion on the GPU: a native crash here reported 'where: -' (crash
                        # report ec3a0208c4c44215), the note says what ran and carries the GPU probe's verdict
                        bug_reporter.note(f"loading {stanza_model} on {session['device'] if use_gpu else devices['CPU']['proc']}", ram=True)
                        stanza_nlp = load_stanza_nlp(session['language_iso1'], use_gpu)
                        bug_reporter.note(f'{stanza_model} loaded')
                        if stanza_nlp:
                            session['stanza_cache'] = stanza_model
                            loaded_tts[stanza_model] = stanza_nlp
                            msg = legends['msg_nlp_model_loaded'].format(model=stanza_model)
                            print(msg)
                except (ConnectionError, TimeoutError) as e:
                    error = legends['error_stanza_download'].format(e=e)
                    print(error)
                    return []
                except Exception as e:
                    error = legends['error_stanza_init'].format(e=e)
                    print(error)
                    return []
            lang_iso1 = get_num2words_lang(session['language'], session['language_iso1'])
            is_num2words_compat = get_num2words_compat(lang_iso1)
            non_text_filter = NonTextFilter(sml_pattern=SML_TAG_PATTERN, lang=session['language'])
            cover_name = next((item.file_name for item in get_cover_items(epubBook)), None)
            try:
                with zipfile.ZipFile(session['epub_path'], 'r') as zf:
                    zip_names = set(zf.namelist())
                    zip_basenames = {os.path.basename(n): n for n in zip_names}
                    for doc_idx, doc in enumerate(all_docs):
                        text = filter_blocks(session_id, doc_idx, doc, stanza_nlp, is_num2words_compat, non_text_filter, zf, zip_names, zip_basenames, note_targets.get(posixpath.normpath(doc.get_name())), known_words, title_romans, known_abbrs, sentence_words, cover_name)
                        if text is None:
                            error = legends['error_doc_extract'].format(doc=doc_idx + 1)
                            show_alert(session_id, {"type": "warning", "msg": error})
                            return []
                        toc_title = toc_titles.get(posixpath.normpath(doc.get_name()))
                        if (text and not toc_title and blocks and blocks[-1][1]
                                and spine_ids[doc.id] == spine_ids[all_docs[doc_idx - 1].id] + 1):
                            previous, previous_title = blocks[-1]
                            joined = join_split_chapter(previous, previous_title, text, session['language'], lang_iso1, is_num2words_compat, tuple(toc_titles.values()))
                            if joined:
                                blocks[-1] = (joined, previous_title)
                                continue
                        blocks.append((text, toc_title))
            finally:
                if stanza_nlp:
                    import gc, torch
                    try:
                        cache_key = session.get('stanza_cache')
                        if cache_key:
                            loaded_tts.pop(cache_key, None)
                        session['stanza_cache'] = None
                    except Exception:
                        pass
                    stanza_nlp = False
                    gc.collect()
                    if torch.cuda.is_available():
                        torch.cuda.empty_cache()
                        torch.cuda.ipc_collect()
            if len(blocks) == 0:
                error = legends['error_no_blocks_found']
                print(error)
                return []
            return blocks
        return []
    except Exception as e:
        error = legends['error_main_content'].format(e=e)
        DependencyError(error)
        return []

def load_stanza_nlp(lang_iso1:str, use_gpu:bool)->Pipeline:
    # the NER pipeline telling the years of the dates apart (see numbers2words()). Raises on failure: get_blocks() stops,
    # the sentence edit goes on without it. mwt only where the language has it
    stanza_has_mwt = False
    stanza_lang = lang_iso1
    try:
        stanza_resources = stanza.resources.common.load_resources_json(os.getenv('STANZA_RESOURCES_DIR', stanza.resources.common.DEFAULT_MODEL_DIR))
        stanza_has_mwt = 'mwt' in stanza_resources.get(lang_iso1, {})
        # its language folder: stanza resolves an alias (zh is zh-hans) the same way
        stanza_lang = stanza_resources.get(lang_iso1, {}).get('alias', lang_iso1)
    except Exception:
        pass
    stanza_processors = 'tokenize,mwt,ner' if stanza_has_mwt else 'tokenize,ner'
    # the language folder stamped as used (never removed to make room while e2a uses it), the pipeline loaded again
    # when its download fills the models drive and removing the unused models made room
    lang_dir = os.path.join(stanza_dir, stanza_lang)
    models_used(lang_dir)
    nlp = models_retry(lambda: stanza.Pipeline(lang_iso1, processors=stanza_processors, use_gpu=use_gpu, download_method=DownloadMethod.REUSE_RESOURCES, dir=os.getenv('STANZA_RESOURCES_DIR')), stanza_dir, f'stanza {lang_iso1}')
    models_used(lang_dir)
    return nlp

def filter_blocks(session_id:str, idx:int, doc:EpubHtml, stanza_nlp:Pipeline, is_num2words_compat:bool, non_text_filter:NonTextFilter, zf:zipfile.ZipFile=None, zip_names:set=None, zip_basenames:dict=None, note_targets:dict|None=None, known_words:set|None=None, title_romans:set|None=None, known_abbrs:set|None=None, sentence_words:dict|None=None, cover_name:str|None=None)->str|None:

    def _tuple_row(node:Any, last_text_char:str|None=None, in_heading:bool=False)->Generator[tuple[str, Any], None, None]|None:
        try:
            prev_child_had_data = False
            for idx, child in enumerate(node.children):
                current_child_had_data = False
                if isinstance(child, NavigableString):
                    text = child.strip()
                    if text:
                        # Only add break if not inside a heading and previous had data
                        if prev_child_had_data and not in_heading:
                            yield ('break', sml_token("break"))
                        # Yield as heading if inside heading, else text
                        yield ('heading' if in_heading else 'text', text)
                        last_text_char = text[-1]
                        current_child_had_data = True
                elif isinstance(child, Tag):
                    name = child.name.lower()
                    if name in heading_tags:
                        # Process heading tag and all its children as heading content
                        title = child.get_text(strip=True)
                        if title:
                            # Add break before heading if needed (only if not already in heading)
                            if prev_child_had_data and not in_heading:
                                yield ('break', sml_token("break"))
                            # Always process heading children recursively to handle nested elements
                            for inner in _tuple_row(child, last_text_char, in_heading=True):
                                yield inner
                            # After finishing the heading, yield a pause marker
                            yield ('pause', sml_token("pause"))
                            last_text_char = title[-1]
                            current_child_had_data = True
                    elif name == 'table':
                        if prev_child_had_data and not in_heading:
                            yield ('break', sml_token("break"))
                        yield ('table', child)
                        current_child_had_data = True
                    else:
                        return_data = False
                        if name in proc_tags:
                            is_header = False
                            # Add break before processing tag content if needed
                            if prev_child_had_data and name in break_tags and not in_heading:
                                yield ('break', sml_token("break"))
                            for inner in _tuple_row(child, last_text_char, in_heading=in_heading):
                                return_data = True
                                yield inner
                                if len(inner) > 1 and isinstance(inner[1], str) and inner[1]:
                                    last_text_char = inner[1][-1]
                                current_child_had_data = True
                                if inner[0] in ('text', 'heading') and isinstance(inner[1], str) and inner[1]:
                                    is_header = True
                            if return_data:
                                if name in break_tags and name != 'span' and not in_heading:
                                    if is_header or (last_text_char and not last_text_char.isalnum() and not last_text_char.isspace()):
                                        yield ('break', sml_token("break"))
                                elif name in pause_tags and not in_heading:
                                    yield ('pause', sml_token("pause"))
                        else:
                            yield from _tuple_row(child, last_text_char, in_heading=in_heading)
                            current_child_had_data = True
                if current_child_had_data:
                    prev_child_had_data = True
        except Exception as e:
            error = f'filter_blocks() _tuple_row() error: {e}'
            DependencyError(error)
            return None

    try:
        msg = legends['msg_parsing_doc'].format(idx=idx)
        print(msg)
        session = context.get_session(session_id)
        if session and session.get('id', False):
            lang, lang_iso1, tts_engine = session['language'], session['language_iso1'], session['tts_engine']
            heading_tags = [f'h{i}' for i in range(1, 5)]
            # li: list items are lines of their own, not one run-on sentence
            break_tags = ['br', 'p', 'span', 'li']
            pause_tags = ['div']
            proc_tags = heading_tags + break_tags + pause_tags
            lang_iso1 = get_num2words_lang(lang, lang_iso1)
            doc_body = doc.get_body_content()
            raw_html = doc_body.decode('utf-8') if isinstance(doc_body, bytes) else doc_body
            soup = BeautifulSoup(raw_html, 'html.parser')
            body = soup.body
            # EbookLib returns only the contents of a <body> without attributes.
            if body is None and raw_html.strip():
                body = soup.new_tag('body')
                body.extend(list(soup.contents))
                soup.append(body)
            if not body:
                msg = legends['msg_no_body_skip']
                print(msg)
                return ''
            # Skip known non-chapter types
            epub_type = body.get('epub:type', '').lower()
            if not epub_type:
                section_tag = soup.find('section')
                if section_tag:
                    epub_type = section_tag.get('epub:type', '').lower()
            excluded = {
                'frontmatter', 'backmatter', 'toc', 'titlepage', 'colophon',
                'acknowledgments', 'dedication', 'glossary', 'index',
                'appendix', 'bibliography', 'copyright-page', 'landmark'
            }
            if any(part in epub_type for part in excluded):
                msg = legends['msg_no_body_part_skip']
                print(msg)
                return ''
            # whole doc declared as notes (body only, a trailing notes <section> must not skip its chapter)
            body_type = f"{body.get('epub:type', '')} {body.get('role', '')}".lower()
            if any(part in body_type for part in ('footnote', 'endnote', 'rearnote')):
                msg = legends['msg_no_body_part_skip']
                print(msg)
                return ''
            # remove scripts/styles
            for tag in soup(['script', 'style']):
                tag.decompose()
            # Some EPUBs put printed page numbers in the margin or inside a paragraph.
            # Match the page anchor as well as the text since "pb" alone can style prose.
            removed_page = False
            for marker in body.select('div.pb[id^="Page_"], span.pb[id^="Page_"]'):
                page = marker.get_text(strip=True)
                if page.isdecimal() and marker['id'] == f'Page_{page}':
                    marker.decompose()
                    removed_page = True
            if removed_page:
                # Join adjacent text nodes so a page boundary does not insert a speech break.
                body.smooth()
            # remove footnotes/endnotes: markers, declared note bodies and notes reached through a noteref href
            had_text = bool(body.get_text(strip=True))
            notes_removed = remove_footnotes(soup, note_targets)
            lists_removed = remove_nav_lists(soup)
            if had_text:
                has_prose = any(s.strip() for s in body.find_all(string=True) if not s.find_parent(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']))
                # notes-only or contents-only doc: nothing left, or only its headings ("Notes", "Contents", "Chapter 1"...)
                if not body.get_text(strip=True) or ((notes_removed > 1 or lists_removed) and not has_prose):
                    msg = legends['msg_no_body_part_skip']
                    print(msg)
                    return ''
            if not body.get_text(strip=True):
                images = body.find_all('img') + body.find_all('image')
                if images and zf:
                    msg = legends['msg_doc_images_ocr'].format(idx=idx, count=len(images))
                    show_alert(session_id, {"type": "info", "msg": msg})
                    doc_dir = os.path.dirname(doc.get_name())
                    for img_tag in images:
                        img_ref = (
                            img_tag.get('src')
                            or img_tag.get('href')
                            or img_tag.get('{http://www.w3.org/1999/xlink}href')
                            or img_tag.get('xlink:href')
                        )
                        if not img_ref:
                            continue
                        img_ref = unquote(img_ref)
                        img_zip_path = os.path.normpath(os.path.join(doc_dir, img_ref)).replace('\\', '/')
                        if img_zip_path not in zip_names:
                            img_zip_path = zip_basenames.get(os.path.basename(img_ref))
                        if not img_zip_path:
                            print(f'Could not resolve image in EPUB: {img_ref}')
                            continue
                        try:
                            img_data = zf.read(img_zip_path)
                            img = Image.open(io.BytesIO(img_data))
                            img = img.convert('RGB')
                            # the cover is read only when it has text in the book's language: calibre makes one for a book
                            # without, its latin title misread (]Dn-test) from one run to the next
                            is_cover = bool(cover_name) and f'/{img_zip_path}'.endswith(f'/{cover_name}')
                            xhtml_content, error = ocr2xhtml(img, lang, is_cover)
                            if xhtml_content and is_cover and not has_script_text(BeautifulSoup(xhtml_content, 'html.parser').get_text(), lang):
                                print(f'{img_zip_path}: no {language_mapping[lang]["name"]} text on the cover, skipping')
                            elif xhtml_content:
                                # OCR text takes the image's place so _tuple_row() reads it in page order
                                img_tag.replace_with(BeautifulSoup(f'<div>{xhtml_content}</div>', 'html.parser').div)
                            else:
                                show_alert(session_id, {"type": "warning", "msg": error})
                        except Exception as ocr_err:
                            print(f'OCR error on {img_zip_path}: {ocr_err}')
            # a superscript suffix joins its number or abbreviation (2<sup>e</sup>, XIX<sup>e</sup>, 1.<sup>o</sup>, M<sup>me</sup>):
            # _tuple_row() reads every string apart, and "2 e" was never read as an ordinal
            for sup in body.find_all('sup'):
                sup_text = sup.get_text(strip=True)
                prev = sup.previous_sibling
                if type(prev) is NavigableString and re.fullmatch(r'[^\W\d_]{1,4}', sup_text) and re.search(r'(?:\d\.?|[IVXLCDM])$', prev):
                    prev.replace_with(NavigableString(f'{prev}{sup_text}'))
                    sup.decompose()
            tuples_list = list(_tuple_row(body))
            if not tuples_list:
                msg = legends['msg_no_text_no_images_skip']
                print(msg)
                return ''
            msg = legends['msg_parsing_xhtml']
            print(msg)
            text_list = []
            handled_tables = set()
            prev_typ = None
            for typ, payload in tuples_list:
                if typ == 'heading':
                    text_list.append(roman2number(payload.strip(), lang, lang_iso1, title_romans=title_romans))
                elif typ in ('break', 'pause'):
                    # Original logic: add token if different from previous type
                    if prev_typ != typ:
                        token = sml_token(typ)
                        if text_list and text_list[-1] not in {v['static'] for v in TTS_SML.values() if 'static' in v}:
                            sep = '; ' if prev_typ == 'heading' else ''
                            text_list[-1] = text_list[-1] + sep + token
                        else:
                            text_list.append(token)
                elif typ == 'table':
                    table = payload
                    if table in handled_tables:
                        prev_typ = typ
                        continue
                    handled_tables.add(table)
                    rows = table.find_all('tr')
                    if not rows:
                        prev_typ = typ
                        continue
                    headers = [c.get_text(strip=True) for c in rows[0].find_all(['td', 'th'])]
                    for row in rows[1:]:
                        cells = [c.get_text(strip=True).replace('\xa0', ' ') for c in row.find_all('td')]
                        if not cells:
                            continue
                        if len(cells) == len(headers) and headers:
                            line = ' — '.join(f'{h}: {c}' for h, c in zip(headers, cells))
                        else:
                            line = ' — '.join(cells)
                        if line:
                            text_list.append(line.strip())
                else:
                    text = payload.strip()
                    if text:
                        # a paragraph used as a title (CHAPTER IV) converts its roman number too
                        text_list.append(roman2number(text, lang, lang_iso1, at_start=True, title_romans=title_romans))
                prev_typ = typ
            msg = legends['msg_flattening_raw']
            print(msg)
            max_chars = int(language_mapping[lang]['max_chars'] / 1.5)
            clean_list = []
            i = 0
            while i < len(text_list):
                current = text_list[i]
                if current in {v['static'] for v in TTS_SML.values() if "static" in v}:
                    if clean_list:
                        prev = clean_list[-1]
                        if prev in {v['static'] for v in TTS_SML.values() if "static" in v}:
                            i += 1
                            continue
                    clean_list.append(current)
                    i += 1
                    continue
                clean_list.append(current)
                i += 1
            text = ' '.join(clean_list)
            if not re.search(r"[^\W_]", text):
                # a page of ornaments (* * *, —) is skipped like an empty one, None stops the whole conversion
                error = legends['error_no_valid_text']
                print(error)
                return ''
            # clean SML tags badly coded
            res, text = normalize_sml_tags(text)
            if res is False:
                show_alert(session_id, {"type": "warning", "msg": text})
                return None
            # remove any [break] between words or cutting words
            break_token = re.escape(sml_token('break'))
            strip_break_spaces_re = re.compile(rf'\s*{break_token}\s*')
            break_between_alnum_re = re.compile(rf'(?<=[\w]){break_token}(?=[\w])', flags=re.UNICODE)
            text = strip_break_spaces_re.sub(sml_token('break'), text)
            text = break_between_alnum_re.sub(' ', text)
            # strip non-prose content; preserves math signs for math2words
            text = non_text_filter(text)
            # escape all SML tags to not be touched by any text treatment
            text, sml_blocks = escape_sml(text)
            text = abbreviations2words(text, lang)
            text = numbers2words(text, lang, lang_iso1, tts_engine, is_num2words_compat, stanza_nlp)
            msg = legends['msg_normalize_text']
            print(msg)
            text = normalize_text(text, lang, lang_iso1, tts_engine, known_words, known_abbrs, sentence_words)
            text = restore_sml(text, sml_blocks)
            return text
        return None
    except Exception as e:
        error = f'filter_blocks() error: {e}'
        DependencyError(error)
        return None

def numbers2words(text:str, lang:str, lang_iso1:str, tts_engine:str, is_num2words_compat:bool, stanza_nlp:Pipeline|bool=False, stanza_loader:Callable[[], Pipeline]|None=None)->str:
    # every number of an SML escaped text to words, for the book (filter_blocks()) and an edited sentence (sentence2words()),
    # so both read 1960s, 15%, $5, 10:30 or 3rd the same. stanza_nlp tells the years of the dates apart; stanza_loader
    # loads it only for a text holding a year or an ordinal, a failed load reads every year as a year

    def _get_nlp()->Pipeline|bool:
        if stanza_nlp:
            return stanza_nlp
        try:
            return stanza_loader()
        except Exception as e:
            error = legends['error_stanza_init'].format(e=e)
            print(error)
            return False

    def _num_repl(m):
        s = m.group(0)
        # leave years alone (already handled above)
        if re.fullmatch(r"\d{4}", s):
            return s
        n = float(s) if '.' in s else int(s)
        if is_num2words_compat:
            try:
                return num2words(n, lang=(lang_iso1 or 'en'))
            except OverflowError:
                # beyond num2words' range for this language: math2words reads it digit by digit
                pass
        return math2words(s, lang, lang_iso1, tts_engine, is_num2words_compat)

    # the number abbreviation before anything reads its ° as degrees or its º as an ordinal: N° 5 -> numero 5
    text = numero2words(text, lang)
    # the page abbreviation (p. 5, pp. 5-7) before range2words(), which reads the range of pages
    text = page2words(text, lang)
    # ranges, currencies and percents first so years conversion does not eat 1990-2000, $1500 or 15%
    text = range2words(text, lang)
    text = currency2words(text, lang, lang_iso1, is_num2words_compat)
    text = percent2words(text, lang)
    # decades before years and numbers: 1960s is a decade, not 1960 with an "s" left over
    text = decade2words(text, lang, lang_iso1, is_num2words_compat)
    if stanza_nlp or stanza_loader is not None:
        msg = legends['msg_converting_dates']
        print(msg)
        re_ordinal = re.compile(
            r'(?<!\w)(0?[1-9]|[12][0-9]|3[01])(?:\s|\u00A0)*(?:st|nd|rd|th)(?!\w)',
            re.IGNORECASE
        )
        re_num = re.compile(r'(?<!\w)[-+]?\d+(?:\.\d+)?(?!\w)')
        text = unicodedata.normalize('NFKC', text).replace('\u00A0', ' ')
        re_year = re.compile(r'\b(?:1[0-9]|20)\d{2}\b')
        if re_num.search(text) and (re_ordinal.search(text) or re_year.search(text)):
            nlp = _get_nlp()
            date_spans = get_date_entities(text, nlp) if nlp else False
            nlp = None
            if date_spans:
                result = []
                last_pos = 0
                for start, end, date_text in date_spans:
                    result.append(text[last_pos:start])
                    # 1) convert 4-digit years (your original behavior)
                    processed = re.sub(
                        r"\b\d{4}\b",
                        lambda m: year2words(m.group(), lang, lang_iso1, is_num2words_compat),
                        date_text
                    )
                    # 2) convert ordinal days like "16th"/"16 th"->"sixteenth"
                    if is_num2words_compat:
                        processed = re_ordinal.sub(
                            lambda m: num2words(int(m.group(1)), to='ordinal', lang=(lang_iso1 or 'en')),
                            processed
                        )
                    else:
                        processed = re_ordinal.sub(
                            lambda m: math2words(m.group(), lang, lang_iso1, tts_engine, is_num2words_compat),
                            processed
                        )
                    # 3) convert other numbers (skip 4-digit years)
                    processed = re_num.sub(_num_repl, processed)
                    result.append(processed)
                    last_pos = end
                result.append(text[last_pos:])
                text = ' '.join(result)
            else:
                if is_num2words_compat:
                    text = re_ordinal.sub(
                        lambda m: num2words(int(m.group(1)), to='ordinal', lang=(lang_iso1 or 'en')),
                        text
                    )
                else:
                    text = re_ordinal.sub(
                        lambda m: math2words(m.group(1), lang, lang_iso1, tts_engine, is_num2words_compat),
                        text
                    )
                text = re.sub(
                    r"\b\d{4}\b",
                    lambda m: year2words(m.group(), lang, lang_iso1, is_num2words_compat),
                    text
                )
    msg = legends['msg_convert_time']
    print(msg)
    text = clock2words(text, lang, lang_iso1, tts_engine, is_num2words_compat)
    msg = legends['msg_convert_numbers']
    print(msg)
    text = math2words(text, lang, lang_iso1, tts_engine, is_num2words_compat)
    return text

def sentence2words(sentence:str, lang:str, lang_iso1:str, tts_engine:str, block_text:str='')->str:
    # an edited sentence gets the abbreviations and numbers conversion of the book, SML tags untouched. stanza is loaded on
    # the CPU, the GPU is left to the TTS engine, and only when the sentence holds a year or an ordinal (get_blocks() released
    # its own). block_text: the sentences around, see abbreviations2words()
    try:
        text, sml_blocks = escape_sml(sentence)
        text = abbreviations2words(text, lang, block_text)
        lang_iso1 = get_num2words_lang(lang, lang_iso1)
        stanza_loader = (lambda: load_stanza_nlp(lang_iso1, False)) if lang in year_to_decades_languages else None
        text = numbers2words(text, lang, lang_iso1, tts_engine, get_num2words_compat(lang_iso1), stanza_loader=stanza_loader)
        return ' '.join(restore_sml(text, sml_blocks).split())
    except Exception as e:
        # the sentence is spoken as typed rather than not at all
        error = f'sentence2words() error: {e}'
        print(error)
        return sentence

def get_sentence_max_chars(lang:str)->int:
    # the longest sentence (SML tags excluded) a TTS engine is given: get_sentences() never merges beyond it and
    # the sentence edit (lib/gradio.py) refuses a longer one, one bound for both so a split sentence can always be saved back
    return int(language_mapping[lang]['max_chars'] / 1.5)

def get_sentences(session_id:str, text:str)->list|None:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)

    def _split_inclusive(text:str, pattern:re.Pattern[str])->list[str]:
        result = []
        last_end = 0
        for match in pattern.finditer(text):
            result.append(text[last_end:match.end()].strip())
            last_end = match.end()
        if last_end < len(text):
            tail = text[last_end:].strip()
            if tail:
                result.append(tail)
        return result

    def _strip_escaped_sml(s:str)->str:
        return ''.join(c for c in s if ord(c) < _sml_escape_tag)

    def _clean_len(s:str)->int:
        return len(_strip_escaped_sml(s))

    def _segment_ideogramms(text:str)->list[str]:
        result = []
        try:
            if lang in ['yue','yue-Hant','yue-Hans','zh-yue','cantonese']:
                import pycantonese as pc
                result.extend([t for t in pc.segment(text) if t.strip()])
            elif lang == 'zho':
                import jieba
                jieba.dt.cache_file = os.path.join(models_dir, 'jieba.cache')
                result.extend([t for t in jieba.cut(text) if t.strip()])
            elif lang == 'jpn':
                import nagisa
                result.extend(nagisa.tagging(text).words)
            elif lang in ['tha','lao','mya','khm']:
                from pythainlp.tokenize import word_tokenize
                result.extend([t for t in word_tokenize(text, engine='newmm') if t.strip()])
            else:
                result.append(text.strip())
            return result
        except Exception as e:
            DependencyError(e)
            return [text]

    def _get_ideogramms_sep(left:str, right:str)->str:
        # a space only between a latin word and its neighbour
        is_latin = [c.isascii() and c.isalnum() for c in (left[-1:], right[:1])]
        return ' ' if all(is_latin) or (any(is_latin) and not (left[-1:] + right[:1]).isascii()) else ''

    def _merge_sentences(left:str, right:str)->str:
        sep = ' '
        if lang in no_space_langs and lang not in phrase_space_langs:
            sep = _get_ideogramms_sep(next((c for c in reversed(left) if c.isalnum()), ''), next((c for c in right if c.isalnum()), ''))
        return f'{left.rstrip()}{sep}{right.lstrip()}'

    def _split_ideogramms(segments:list[tuple[str, str]])->list[str]:
        # (token, separator, None when it depends on its neighbours, behind a space of the text)
        tokens = []
        for seg_type, seg_content in segments:
            if seg_type == 'sml':
                tokens.append((seg_content, None, False))
                continue
            runs = latin_run_re.split(seg_content)
            for i, run in enumerate(runs):
                is_latin = i % 2 == 1
                # a latin run ends with the space before the next one
                is_run_spaced = lang in phrase_space_langs and i > 0 and (run[:1].isspace() or runs[i-1][-1:].isspace())
                for j, chunk in enumerate(run.split()):
                    # the segmenters lose the spaces of a latin passage, its words are already known
                    words = [chunk] if is_latin else [t.strip() for t in _segment_ideogramms(chunk) if t.strip()]
                    for k, word in enumerate(words):
                        for n, piece in enumerate(_force_split_segment(word)):
                            is_spaced = (j > 0 or is_run_spaced) and k == 0 and n == 0
                            sep = '' if n else ' ' if is_spaced and (is_latin or lang in phrase_space_langs) else None
                            tokens.append((piece, sep, is_spaced and not is_latin))
        result = []
        buffer = ''
        # the places where the buffer can be cut: (rank, position), 3 = end of a sentence or SML tag, 2 = end of a quote,
        # 1 = comma or space, 0 = word
        cuts = []
        for token, sep, is_spaced in tokens:
            if not buffer:
                sep = ''
            elif sep is None:
                sep = _get_ideogramms_sep(buffer, token)
            # a closing punctuation or an SML tag stays with its sentence, it was one of its own otherwise: ".[break]"
            is_start = any(c.isalnum() for c in token) or unicodedata.category(token[0]) in ('Ps', 'Pi')
            if is_start and any(c.isalnum() for c in buffer) and unicodedata.category(buffer[-1]) not in ('Ps', 'Pi'):
                end = buffer[-1]
                if ord(end) >= _sml_escape_tag or end in _hard_punct_set:
                    rank = 3
                elif unicodedata.category(end) in ('Pe', 'Pf') and buffer[-2:-1] in _hard_punct_set:
                    # the sentence can go on: 「はい。」と彼は答えた
                    rank = 2
                else:
                    rank = 1 if is_spaced or end in _soft_punct_set else 0
                cuts.append((rank, len(buffer)))
            # a sentence is cut only when it is longer than merge_ceiling, max_chars is for adding the next one to it
            while cuts and len(buffer) + len(sep) + len(token) > (max_chars if is_start and max(cuts)[0] == 3 else merge_ceiling):
                _, pos = max(cuts, key=lambda cut: (cut[0], cut[1] <= max_chars, cut[1]))
                result.append(buffer[:pos].rstrip())
                rest = buffer[pos:].lstrip()
                shift = len(buffer) - len(rest)
                cuts = [(rank, cut - shift) for rank, cut in cuts if cut > pos]
                buffer = rest
                if not buffer:
                    sep = ''
            buffer += sep + token
        if any(c.isalnum() for c in buffer):
            result.append(buffer.rstrip())
        elif result:
            result[-1] += buffer.rstrip()
        return result

    def _strip_leading_noise(s:str)->str:
        i = 0
        n = len(s)
        while i < n:
            c = s[i]
            if c.isalnum() or c == '_' or c.isspace() or ord(c) >= _sml_escape_tag:
                break
            i += 1
        return s[i:].lstrip()

    # frozen sets built once per call instead of a tuple() copy on every _force_split_segment() call
    _hard_punct_set = frozenset(punctuation_split_hard_set)
    _soft_punct_set = frozenset(punctuation_split_soft_set)

    def _force_split_segment(segment:str)->list[str]:
        results = []
        rest = segment
        hard_set = _hard_punct_set
        soft_set = _soft_punct_set
        while rest:
            if _clean_len(rest) <= max_chars:
                results.append(rest.strip())
                break
            cut = rest[:max_chars + 1]
            best_idx = -1
            # 1) regress to the last hard punctuation in the window
            for i in range(len(cut) - 1, -1, -1):
                if cut[i] in hard_set:
                    best_idx = i + 1
                    break
            # 2) no hard punct -> regress to the last soft punctuation
            if best_idx == -1:
                for i in range(len(cut) - 1, -1, -1):
                    if cut[i] in soft_set:
                        best_idx = i + 1
                        break
            # 3) no punctuation at all -> fall back to last whitespace (space, NBSP, NNBSP, tab, newline...)
            if best_idx == -1:
                for i in range(len(cut) - 1, 0, -1):
                    if cut[i].isspace():
                        best_idx = i
                        break
            # 4) last resort -> hard cut at max_chars
            if best_idx <= 0:
                best_idx = max_chars
            # Safety: never cut inside an SML group
            while best_idx < len(rest) and ord(rest[best_idx]) >= _sml_escape_tag:
                best_idx += 1
            left = rest[:best_idx].strip()
            right = rest[best_idx:].strip()
            if not left or right == rest:
                results.append(rest.strip())
                break
            results.append(left)
            rest = right
        return results

    try:
        session = context.get_session(session_id)
        if not session:
            return None
        lang = session['language']
        if session.get('translate_enabled') and session.get('translate'):
            lang = session['translate']
        tts_engine = session['tts_engine']
        max_chars = int(language_mapping[lang]['max_chars'] / 2)
        # max_chars + overhead of max_chars/2, capped by the sentence edit limit: a merge up to max_chars * 1.5
        # (lang max_chars / 1.33) went past it, and that sentence could not be saved back even unchanged
        merge_ceiling = min(max_chars + max_chars // 2, get_sentence_max_chars(lang))
        # the languages written without spaces between words. Not korean: its own spaces were lost, "오늘은 하늘이" -> "오늘은하늘이"
        no_space_langs = ['zho', 'jpn', 'tha', 'lao', 'mya', 'khm']
        # these have one between their phrases, the pause other languages have a comma or a full stop for
        phrase_space_langs = ['tha', 'lao', 'mya', 'khm']
        text, sml_blocks = escape_sml(text)
        assert not SML_TAG_PATTERN.search(text)
        if session['is_gui_process']:
            msg = legends['msg_segment'].format(n=1)
            progress_bar(0, desc=msg)
        # Tokenize into content and SML runs
        segments = []
        idx = 0
        tlen = len(text)
        current_text = []
        while idx < tlen:
            c = text[idx]
            if ord(c) >= _sml_escape_tag:
                if current_text:
                    segments.append(('text', ''.join(current_text)))
                    current_text = []
                start = idx
                while idx < tlen and ord(text[idx]) >= _sml_escape_tag:
                    idx += 1
                segments.append(('sml', text[start:idx]))
            else:
                current_text.append(c)
                idx += 1
        if current_text:
            segments.append(('text', ''.join(current_text)))
        # SINGLE inline buffer — SML stays in position next to its surrounding text.
        # On overflow, cut at the LAST SML position in the buffer (a natural pause point).
        final_list = []
        buffer = []
        current_len = 0
        if lang in no_space_langs:
            # only their segmenters know where a word ends
            final_list = _split_ideogramms(segments)
            segments = []
        for seg_type, seg_content in segments:
            if seg_type == 'sml':
                buffer.append(seg_content)
                continue
            seg_clean_len = _clean_len(seg_content)
            potential_len = current_len + seg_clean_len
            if potential_len <= max_chars:
                buffer.append(seg_content)
                current_len = potential_len
                continue
            # Doesn't fit. Try to cut at the rightmost SML run in the buffer.
            combined = ''.join(buffer)
            cut_idx = -1
            j = len(combined) - 1
            while j >= 0:
                if ord(combined[j]) >= _sml_escape_tag:
                    cut_idx = j + 1
                    break
                j -= 1
            cut_done = False
            if 0 < cut_idx <= len(combined):
                part1 = combined[:cut_idx]
                part2 = combined[cut_idx:]
                if seg_clean_len <= max_chars and _clean_len(part2) + seg_clean_len <= max_chars:
                    if _strip_escaped_sml(part1).strip():
                        final_list.append(part1.strip())
                    elif part1.strip() and final_list:
                        # part1 is pure SML — attach to previous sentence, no standalone tag
                        final_list[-1] = final_list[-1].rstrip() + ' ' + part1.strip()
                    buffer = [part2, seg_content] if part2 else [seg_content]
                    current_len = _clean_len(part2) + seg_clean_len
                    cut_done = True
            if not cut_done:
                # No usable SML cut. Flush buffer wholesale (force-split if too long).
                if _strip_escaped_sml(combined).strip():
                    if current_len <= max_chars:
                        final_list.append(combined.strip())
                    else:
                        final_list.extend(_force_split_segment(combined.strip()))
                    if seg_clean_len > max_chars:
                        parts = _force_split_segment(seg_content)
                        for p in parts[:-1]:
                            if p:
                                final_list.append(p)
                        buffer = [parts[-1]]
                        current_len = _clean_len(parts[-1])
                    else:
                        buffer = [seg_content]
                        current_len = seg_clean_len
                else:
                    # Buffer is pure SML — carry forward, never emit a standalone [break]
                    pending = combined
                    if seg_clean_len > max_chars:
                        parts = _force_split_segment(seg_content)
                        if parts and pending.strip():
                            parts[0] = pending + parts[0]
                        for p in parts[:-1]:
                            if p:
                                final_list.append(p)
                        buffer = [parts[-1]]
                        current_len = _clean_len(parts[-1])
                    else:
                        buffer = [pending, seg_content] if pending.strip() else [seg_content]
                        current_len = seg_clean_len
        # Final flush
        if buffer:
            combined = ''.join(buffer).strip()
            if combined:
                if _strip_escaped_sml(combined).strip():
                    if _clean_len(combined) <= max_chars:
                        final_list.append(combined)
                    else:
                        final_list.extend(_force_split_segment(combined))
                elif final_list:
                    # Trailing pure-SML — attach to last sentence, no standalone
                    final_list[-1] = final_list[-1].rstrip() + ' ' + combined

        final_list = [n for n in (_strip_leading_noise(s) for s in final_list if s.strip()) if n]
        # Merge orphan-short sentences. A sentence below max_chars/2 is "too short";
        # absorb it into the previous (preferred) or next sentence when that fits.
        merge_threshold = max_chars // 2
        merged_list = []
        i = 0
        n = len(final_list)
        while i < n:
            if session['is_gui_process']:
                msg = legends['msg_segment'].format(n=i + 1) 
                progress_bar(0, desc=msg)
            cur = final_list[i].strip()
            if not cur:
                i += 1
                continue
            cur_len = _clean_len(cur)
            if cur_len <= merge_threshold:
                # 1) try to attach to the previous sentence
                if merged_list:
                    prev = merged_list[-1]
                    if _clean_len(prev) + 1 + cur_len <= merge_ceiling:
                        merged_list[-1] = _merge_sentences(prev, cur)
                        i += 1
                        continue
                # 2) otherwise try to glue it onto the next sentence
                if i + 1 < n:
                    nxt = final_list[i + 1].strip()
                    if cur_len + 1 + _clean_len(nxt) <= merge_ceiling:
                        merged_list.append(_merge_sentences(cur, nxt))
                        i += 2
                        continue
            merged_list.append(cur)
            i += 1
        final_list = merged_list
        if final_list:
            final_list = [restore_sml(s, sml_blocks) for s in final_list]
        return final_list
    except Exception as e:
        print(f'get_sentences() error: {e}')
        return None

def natural_sort_key(path:str)->list:
    """Natural sort key on the file BASENAME only.
    Full paths must NOT be sorted: gradio uploaded files live in per-file
    hashed cache dirs (<cache>/<hash>/<name>.<ext>) whose hash would
    dominate the order. Digit runs compare numerically so
    'volume-2' < 'volume-10'."""
    name = os.path.basename(str(path)).casefold()
    return [int(chunk) if chunk.isdigit() else chunk
            for chunk in re.split(r'(\d+)', name)]

def get_sanitized(str:str, replacement:str='_')->str:
    str = str.replace('&', 'And')
    forbidden_chars = r'[<>:"/\\|?*\x00-\x1F ().,;]'
    sanitized = re.sub(r'\s+', replacement, str)
    sanitized = re.sub(forbidden_chars, replacement, sanitized)
    sanitized = sanitized.strip('_')
    return sanitized
    
def get_date_entities(text:str, stanza_nlp:Pipeline)->list[tuple[int,int,str]]|bool:
    try:
        doc = stanza_nlp(text)
        date_spans = []
        for ent in doc.ents:
            if ent.type == 'DATE':
                date_spans.append((ent.start_char, ent.end_char, ent.text))
        return date_spans
    except Exception as e:
        error = f'get_date_entities() error: {e}'
        print(error)
        return False

def get_num2words_lang(lang:str, lang_iso1:str|None)->str:
    # the code num2words() reads the numbers of a language with
    return lang if lang in language_num2words else lang_iso1 or ''

def num2words(number:Any, lang:str='en', **kwargs:Any)->str:
    # num2words2 for every language, the ones it does not know read as language_num2words tells

    def _own_words(n:int, table:str='numbers')->str:
        # the rule of the highest number up to n, see language_num2words
        first = max(value for value in rules[table] if value <= n)
        rule, zeros = rules[table][first], len(str(first)) - 1
        # 200 counts the hundreds, 2000 and 20000 both the thousands
        count, rest = divmod(n, 10 ** (zeros if zeros < 3 else zeros - zeros % 3)) if re.search(r'[<#]', rule) else (1, n - first)
        rule = re.sub(r'\[([^|\]]*)\|?([^\]]*)\]', r'\1' if rest else r'\2', rule)
        parts = {'<': (count, table), '#': (count, 'counts'), '>': (rest, table), '&': (rest, 'rests'), '=': (n, 'numbers')}
        return re.sub(r'[<#>&=]', lambda m: _own_words(*parts[m.group(0)]), rule)

    def _joined(words:str)->str:
        for pattern, replacement in rules.get('sandhi', []):
            words = re.sub(pattern, replacement, words)
        return words

    rules = language_num2words.get(lang)
    if rules is None:
        return num2words2(number, lang=lang, **kwargs)
    if 'numbers' not in rules:
        whole, _, decimals = str(number).partition('.')
        if 'point' in rules and decimals.strip('0') and decimals.isdecimal() and not kwargs:
            return ' '.join([num2words2(int(whole), lang=rules['base']), rules['point'], *(num2words2(int(digit), lang=rules['base']) for digit in decimals)])
        words, own_words = num2words2(number, lang=rules['base'], **kwargs), rules.get('words', {})
        words = _joined(re.sub(r'[\p{L}\p{M}]+', lambda m: own_words.get(m.group(0), m.group(0)), words))
        return words.translate(str.maketrans(*rules['letters'])) if 'letters' in rules else words
    if kwargs.get('to', 'cardinal') != 'cardinal':
        if kwargs['to'] == 'ordinal' and 'ordinals' in rules:
            return _joined(_own_words(number, 'ordinals'))
        if 'base' not in rules:
            raise NotImplementedError(f"{lang}: {kwargs['to']}")
        # the base's ordinal or price, its numbers as the language reads them: sepuluh loro dolar seket sen -> rolas dolar sèket sen
        words, (whole, cents) = num2words2(number, lang=rules['base'], **kwargs), divmod(round(number * 100), 100)
        before, found, after = words.partition(num2words2(whole, lang=rules['base']))
        if cents:
            after = _own_words(cents).join(after.rsplit(num2words2(cents, lang=rules['base']), 1))
        return _joined(before + _own_words(whole) + after) if found else words
    if number < 0:
        raise OverflowError(number)
    whole, _, decimals = (f'{number:.12f}'.rstrip('0') if isinstance(number, float) else str(number)).partition('.')
    words = [_own_words(int(whole))] if int(whole) <= rules.get('max', int(whole)) else [_own_words(int(digit)) for digit in whole]
    if len(decimals) in rules.get('decimals', {}):
        words += [rules['decimals'][len(decimals)], _own_words(int(decimals))]
    elif decimals:
        words += [rules.get('point', ''), *(_own_words(int(digit)) for digit in decimals)]
    return _joined(' '.join(filter(None, words)))

def get_num2words_compat(lang_iso1:str)->bool:
    try:
        test = num2words(1, lang=lang_iso1.replace('zh', 'zh_CN'))
        return True
    except NotImplementedError:
        return False
    except Exception as e:
        return False

def parse_number(num_str:str, lang:str)->str|None:
    # locale number to a bare number using "." as decimal point, i.e. 1.234,5 (deu) or 1,234.5 (eng) -> 1234.5
    # thousands groups are exactly 3 digits; returns None when it is not a single number (date, version, list…)
    tok = unicodedata.normalize('NFKC', num_str)
    if re.search(r'[٫٬]', tok):
        # the arabic separators are the same in every language: 1٬234٫5
        if not re.fullmatch(r'\d{1,3}(?:٬\d{3})+(?:٫\d{1,12})?|\d{1,18}(?:٫\d{1,12})?', tok):
            return None
        integer_part, _, decimal_part = tok.partition('٫')
    elif lang in language_decimal_mixed:
        # 1.234,5 or 1,234.5, never thousands of a 0 (0,125)
        grouped = re.fullmatch(r'(\d{1,3}([., ])\d{3}(?:\2\d{3})*)(?:(?!\2)[.,](\d{1,12}))?', tok)
        if grouped and int(tok[0]):
            integer_part, decimal_part = grouped.group(1), grouped.group(3)
        elif re.fullmatch(r'\d{1,18}(?:[.,]\d{1,12})?', tok):
            integer_part, _, decimal_part = tok.replace(',', '.').partition('.')
        else:
            return None
    elif lang in language_decimal_comma:
        if re.fullmatch(r'\d{1,3}(?:[. ]\d{3})+(?:,\d{1,12})?|\d{1,18}(?:,\d{1,12})?', tok):
            integer_part, _, decimal_part = tok.partition(',')
        elif re.fullmatch(r'\d{1,18}\.\d{1,12}', tok):
            # comma locales still meet dot decimals (i.e. 3.14) when the dot is not a thousands group
            integer_part, _, decimal_part = tok.partition('.')
        else:
            return None
    elif re.fullmatch(r'\d{1,3}(?:,\d{3})+(?:\.\d{1,12})?|\d{1,18}(?:\.\d{1,12})?', tok):
        integer_part, _, decimal_part = tok.partition('.')
    else:
        return None
    integer_part = re.sub(r'\D', '', integer_part)
    return f'{integer_part}.{decimal_part}' if decimal_part else integer_part

def set_formatted_number(text:str, lang:str, lang_iso1:str, is_num2words_compat:bool, max_single_value:int=999_999_999_999_999_999)->str:
    # separators follow the language locale (see parse_number), so lists like "1,2,3" are never merged
    # into a single number, and chains like dates or versions (12.03.2024, 1.2.3) are read part by part.
    # letters glued to a number are read apart from it, never "tenx" or "fivekm": see _glued_words()
    number_re = re.compile(r'(?:(?<!\w)|' + number_glued_start + r')(' + number_token_pattern + r')([^\W\d_]++(?!\d))?', re.UNICODE)
    number_suffix = language_number_suffixes.get(lang)
    times_word = language_number_words.get(lang, {}).get('times')
    phoneme_map = language_math_phonemes.get(lang, language_math_phonemes[default_language_code])
    dec_sep = ',' if lang in language_decimal_comma else '.'
    dec_word = phoneme_map.get(dec_sep) or phoneme_map.get('.') or phoneme_map.get(',') or dec_sep

    def _to_words(clean:str, fallback:str)->str:
        # clean is a bare number using "." as decimal point, i.e. 1234.5
        try:
            num = float(clean) if '.' in clean else int(clean)
        except (ValueError, OverflowError):
            return fallback
        if not math.isfinite(num) or abs(num) > max_single_value:
            return fallback
        if is_num2words_compat:
            new_lang_iso1 = (lang_iso1 or 'en').replace('zh', 'zh_CN')
            try:
                return num2words(num, lang=new_lang_iso1)
            except OverflowError:
                # num2words has its own range per language, far below max_single_value for some (te, kn: under
                # 10**10, ta, ml: 10**14): a number beyond it is read digit by digit
                pass
        return ' '.join(dec_word if ch == '.' else phoneme_map.get(ch, ch) for ch in clean)

    def _clean_single_num(num_str:str)->str:
        clean = parse_number(num_str, lang)
        if clean is not None:
            return _to_words(clean, num_str)
        # not a number for this locale (date, version, list…): read each part on its own
        return ''.join(
            _to_words(part, part) if part.isdigit()
            else ', ' if part in (',', '٬')
            else ' ' if part in ('.', '٫')
            else part
            for part in re.split(r'(\d+)', unicodedata.normalize('NFKC', num_str))
        )

    def _glued_words(words:str, letters:str)->str:
        # 10x -> ten times (the language multiplier word), 747s -> seven hundred and forty-sevens (the language suffix
        # spoken glued), 5km / 4K / 3pm -> five km / four K / three pm. Scripts writing without spaces (10个) stay glued
        if no_space_script_re.match(letters):
            return words + letters
        if letters in ('x', 'X') and times_word:
            return f'{words} {times_word}'
        if number_suffix and re.fullmatch(number_suffix['suffix'], letters, re.IGNORECASE):
            return get_suffixed_words(words, number_suffix['endings'])
        return f'{words} {letters}'

    def clean_match(match:re.Match)->str:
        words = _clean_single_num(match.group(1))
        letters = match.group(2)
        before = re.search(r'[\p{L}\p{M}]$', match.string[:match.start()])
        if before and words != match.group(1) and not no_space_script_re.match(before.group(0)):
            words = f' {words}'
        if not letters or words == match.group(1):
            # not read as words (out of range): left as it was
            return words + (letters or '')
        return _glued_words(words, letters)

    return number_re.sub(clean_match, text)

@functools.lru_cache(maxsize=None)
def _abbreviation_tables(lang:str)->tuple:
    # compile-once tables for abbreviations2words(), from the abbreviations_mapping of the language alone
    def _key_pattern(key:str)->str:
        # an inner period with or without its space: NonTextFilter cuts e.g. into e. g.
        parts = [re.escape(part.strip()) for part in key.rstrip('.').split('.')]
        pattern = r'\.[ \u00A0]?'.join(parts) + (r'\.' if key.endswith('.') else '')
        # a one letter abbreviation is another word in the other case: M. Dupont, 2 m. / г. Москва, Г. Иванов
        if len(key.rstrip('.')) > 1:
            pattern = f'(?i:{pattern})'
        # no word boundary around a symbol, 東京㈱ is written without spaces
        before = r'(?<![\p{L}\p{M}\p{N}])(?<!\p{L}\.)' if key[0].isalnum() else ''
        after = r'(?![\p{L}\p{M}\p{N}])' if key[-1].isalnum() or key[-1] == '.' else ''
        return before + pattern + after

    entries = {}
    for key, entry in abbreviations_mapping[lang].items():
        entry = dict(entry) if isinstance(entry, dict) else {"spoken": entry}
        entry['rules'] = [
            {
                **rule,
                "before": re.compile(f"(?:{rule['before']})$") if rule.get('before') else None,
                "after": re.compile(rule['after']) if rule.get('after') else None
            } for rule in entry.get('rules', [])
        ]
        entry['one_letter'] = len(key.rstrip('.')) == 1
        entry['lowercase_letters'] = key.islower() and re.fullmatch(r'(?:\p{L}\.\s?){2,}', key) is not None
        entries[_abbreviation_key(key)] = entry
    # longest first: т.д. before т.
    keys = sorted(abbreviations_mapping[lang], key=len, reverse=True)
    return re.compile('|'.join(_key_pattern(key) for key in keys)), entries

def _abbreviation_key(abbr:str)->str:
    return ''.join(abbr.split()).lower()

# the word after an abbreviation, past the quotes closing or opening around: "at Main St." They left
abbr_word_after_re = re.compile(r'[\s\p{Pf}\p{Pi}\p{Ps}"\']*(\S)([\p{L}\p{M}]*)')
abbr_initial_before_re = re.compile(r'(?<![\p{L}\p{M}\p{N}])\p{L}\.[ \u00A0]*$')

def abbreviations2words(text:str, lang:str, block_text:str='')->str:
    # the abbreviations of the language (abbreviations_mapping) read as words: Mr. -> Mister, z. B. -> zum Beispiel. Their period
    # goes, or the engines pause on it, but the one also ending a sentence: milk, etc. Then -> et cetera. Then. Before
    # numbers2words(), as a rule may look at a number (123 Oak Dr. -> Drive, 1990 г. -> года). block_text: more text of the
    # book for a short one, an edited sentence, to know a common word (He) from a name (Smith)
    if not abbreviations_mapping.get(lang):
        return text
    abbr_re, entries = _abbreviation_tables(lang)
    lowercase_words:set|None = None

    def _is_name(word:str)->bool:
        nonlocal lowercase_words
        if not word[:1].isupper():
            return False
        if lowercase_words is None:
            lowercase_words = {w for w in re.findall(r'[\p{L}\p{M}]+', f'{text} {block_text}') if w.islower()}
        return word.lower() not in lowercase_words

    def _repl(m:re.Match)->str:
        entry = entries[_abbreviation_key(m.group())]
        before = m.string[max(0, m.start() - 80):m.start()]
        # J. M. Dupont: an initial, not Monsieur
        if entry['one_letter'] and abbr_initial_before_re.search(before):
            return m.group()
        # S.H.I.E.L.D., D. H. Lawrence: initials, not i.e. nor d. h.
        if entry['lowercase_letters'] and m.group().isupper():
            return m.group()
        word = abbr_word_after_re.match(m.string, m.end())
        first, word = (word.group(1), word.group(1) + word.group(2)) if word else ('', '')
        for rule in entry['rules']:
            if (
                (rule['before'] is None or rule['before'].search(before))
                and (rule['after'] is None or rule['after'].match(m.string[m.end():m.end() + 80]))
                and not (rule.get('no_name') and _is_name(word))
            ):
                entry = rule
                break
        if entry['spoken'] is None:
            return m.group()
        # the end of the text, or an escaped SML tag or a capital letter after an abbreviation that names nothing
        ends = not first or (not entry.get('name') and (first.isupper() or unicodedata.category(first) == 'Co'))
        return entry['spoken'] + ('.' if ends and m.group().endswith('.') else '')

    return abbr_re.sub(_repl, text)

def numero2words(text:str, lang:str)->str:
    # the number abbreviation read as the language word (language_number_words number / numbers): N° 5, n°5, Nº 12,
    # n.º 3, № 7, N°s 5 et 6, n.os 5 y 6 and the language's own (eng No. 5, deu Nr. 5, ita n. 5) -> numéro, número,
    # numero, number, Nummer, номер. Was "N degrees five" (math2words read the °), "N o" (the º) or nothing (№ dropped)
    number_words = language_number_words.get(lang, {})
    word = number_words.get('number')
    if not word:
        # no word for the language: № is dropped as NonTextFilter did before it kept it (第№5号 -> 第5号, № 7 -> 7)
        return re.sub(r'№+[ \u00A0]*', '', text)
    singular = [r'№', r'[Nn]\.?[°º]'] + ([number_words['number_abbr'] + number_abbr_lookahead] if number_words.get('number_abbr') else [])
    plural = [r'№№', r'[Nn]\.?[°º]s', r'[Nn]\.os'] + ([number_words['numbers_abbr'] + number_abbr_lookahead] if number_words.get('numbers_abbr') else [])
    return abbr2words(text, singular, plural, word, number_words.get('numbers', word))

def page2words(text:str, lang:str)->str:
    # the page abbreviation before a number read as the language word (language_number_words page / pages): p. 5 -> page
    # five, pp. 5-7 or p. 5-7 -> pages five to seven, S. 5 -> Seite, pág. 5 -> página, стр. 5 -> страница. Was "p five", or
    # "p" alone when the number ended the sentence (See p. 5.: NonTextFilter dropped the lone 5.). A roman page of the
    # front matter is read as its number: p. xii -> page twelve, pp. iv-vi -> pages four to six, p. XII -> page twelve,
    # pp. iv, vi and ix -> pages four, six and nine
    number_words = language_number_words.get(lang, {})
    word = number_words.get('page')
    if not word or not number_words.get('page_abbr'):
        return text
    abbrs = [number_words[k] for k in ('pages_abbr', 'page_abbr') if number_words.get(k)]
    and_words = '&' + ('|' + number_words['and'] if number_words.get('and') else '')
    # all lowercase or all caps, a lone I is the pronoun (p. I think), a lone l, c (50, 100) a letter more than a page
    roman = r'(?:[ivxlc]+|[IVXLC]{2,}|[VX])'
    range_sep = r'[ \u00A0]?[-–—][ \u00A0]?'
    list_sep = r'(?:' + range_sep + r'|,[ \u00A0]?|,?[ \u00A0]+(?:' + and_words + r')[ \u00A0]+)'
    item = r'(?:' + roman + r'|\d+)'
    page_roman_re = re.compile(
        r'(?<![\p{L}\p{M}\p{N}])((?:' + '|'.join(abbrs) + r')[ \u00A0]?)(' + item + r'(?:' + list_sep + item + r')*)(?![\p{L}\p{M}\p{N}])'
    )
    list_sep_re = re.compile(r'(' + list_sep + r')')
    range_sep_re = re.compile(range_sep)
    word_after_re = re.compile(r'[ \u00A0]+\p{L}')

    def _page_roman(token:str)->int|None:
        return None if token in ('l', 'c') else roman_to_int(token.upper())

    def _repl_roman(m:re.Match)->str:
        # every roman page of a range or a list (pp. iv–vi, pp. iv, vi and ix): items at even, separators at odd indexes
        tokens = list_sep_re.split(m.group(2))
        items = tokens[0::2]
        spoken = ''
        count = 0
        for n, page in enumerate(items):
            sep = tokens[2 * n - 1] if n else ''
            value = page if page.isdigit() else _page_roman(page)
            # a short word may follow the list (pag. xii, vi si trova, s. xii, i dalej, s. xii a v kapitole): a one letter
            # last item or a two letter one ending in i (vi, ci, li), not after a dash, is a page only before a punctuation
            # or at the end. ix, iv, xv are no word: pp. iv, vi and ix for details
            if (
                value is not None and n and n == len(items) - 1 and page.islower()
                and (len(page) == 1 or (len(page) == 2 and page.endswith('i')))
                and not range_sep_re.fullmatch(sep) and word_after_re.match(m.string, m.end())
            ):
                value = None
            if value is None:
                break
            spoken += f'{sep}{value}'
            count = n + 1
        if all(page.isdigit() for page in items[:count]):
            return m.group(0)
        rest = ''.join(tokens[2 * count - 1:]) if count < len(items) else ''
        return f'{m.group(1)}{spoken}{rest}'

    text = page_roman_re.sub(_repl_roman, text)
    singular = [number_words['page_abbr'] + number_abbr_lookahead]
    plural = [number_words['pages_abbr'] + number_abbr_lookahead] if number_words.get('pages_abbr') else []
    # a range or a list closed by and after the singular one reads pages (p. 5-7, p. 12, 15 et 18)
    plural_after = re.compile(
        r'\d+(?:[-–—]|[ \u00A0][–—][ \u00A0])\d'
        r'|\d+(?:,[ \u00A0]?\d+)*,?[ \u00A0]+(?:' + and_words + r')[ \u00A0]+\d'
    )
    return abbr2words(text, singular, plural, word, number_words.get('pages', word), plural_after)

def abbr2words(text:str, singular:list[str], plural:list[str], word:str, plural_word:str, plural_after:re.Pattern|None=None)->str:
    # an abbreviation before a number read as its word, a plural one as plural_word, and a singular one too before what
    # plural_after matches (p. 5-7 -> pages): numero2words() and page2words(). Not for N° 12-345, an identifier more than a range
    abbr_re = re.compile(
        r'(?<![\p{L}\p{M}\p{N}])(?:(?P<plural>' + ('|'.join(plural) or r'(?!)') + r')|(?:' + '|'.join(singular) + r'))'
        r'(?![\p{L}\p{M}])(?P<sep>[ \u00A0]*)'
    )

    def _repl(m:re.Match)->str:
        is_plural = m.group('plural') or (plural_after is not None and plural_after.match(m.string, m.end()))
        spoken = plural_word if is_plural else word
        # a no-space script word keeps the source spacing (№5の -> ナンバー5の), a spaced one is always spaced (N°5 -> numéro 5).
        # the whole word is looked at: ー (ナンバー) is of the Common script, not Katakana
        sep = ' ' if m.group('sep') or not no_space_script_re.search(spoken) else ''
        return f'{spoken}{sep}'

    return abbr_re.sub(_repl, text)

def range2words(text:str, lang:str)->str:
    # numeric ranges 1990-2000, 10–20 or 5—7 are read with the language word (1990 to 2000, 10 bis 20…)
    # or a short pause when the language has none; a spaced hyphen (5 - 3) stays a minus for math2words
    range_word = language_number_words.get(lang, {}).get('range')
    range_re = re.compile(
        r'(?:(?<!' + number_glue_class + r')(?<![.,٫٬\-–—/])|' + number_glued_start + r')(' + number_token_pattern + r')([%٪％]?)'  # 15%-20% too
        r'(?:-|\s*[–—]\s*)'
        r'(' + number_token_pattern + r')(?!' + number_glue_class + r')(?![\-–—/])'
    )

    def _repl(m:re.Match)->str:
        if range_word:
            return f'{m.group(1)}{m.group(2)} {range_word} {m.group(3)}'
        return f'{m.group(1)}{m.group(2)}, {m.group(3)}'

    return range_re.sub(_repl, text)

def percent2words(text:str, lang:str)->str:
    # 5% / 5 % / %5 -> number and percent word in the language order (5 percent, 百分之 5, yüzde 5)
    number_words = language_number_words.get(lang, {})
    percent_word = number_words.get('percent')
    if not percent_word or not re.search(r'[%٪％]', text):
        return text
    percent_re = re.compile(
        r'(?:(?<!' + number_glue_class + r')|' + number_glued_start + r')(' + number_token_pattern + r')\s?[%٪％]'
        r'|[%٪％]\s?(' + number_token_pattern + r')(?!' + number_glue_class + r')'
    )

    def _repl(m:re.Match)->str:
        num = m.group(1) or m.group(2)
        return f'{percent_word} {num}' if number_words.get('percent_before') else f'{num} {percent_word}'

    return percent_re.sub(_repl, text)

def get_scale_words(lang_iso1:str)->dict:
    # scale words taken from num2words itself, i.e. {'million': 1000000, 'millions': 1000000, 'millionen': 1000000…}
    # a language with its own numbers may say them otherwise before a scale (jav loro, rong yuta), its base does not
    rules = language_num2words.get(lang_iso1, {})
    read, lang_iso1 = (num2words2, rules['base']) if 'numbers' in rules and 'base' in rules else (num2words, lang_iso1)
    scale_words = {}
    for power in (3, 6, 9, 12):
        for n in (1, 2, 5):
            try:
                words = read(n * 10 ** power, lang=lang_iso1).split()
                if len(words) > 1 and ' '.join(words[:-1]) == read(n, lang=lang_iso1):
                    scale_words[words[-1].lower()] = 10 ** power
            except Exception:
                continue
    return scale_words

def currency2words(text:str, lang:str, lang_iso1:str, is_num2words_compat:bool)->str:
    # $1,000 / 1.000 € / $5 million -> amount with the currency name in the language (one thousand dollars, mille euros…)
    # left untouched when num2words has no such currency for the language
    if not is_num2words_compat:
        return text
    for letters, symbol in language_currency_letters.get(lang, []):
        text = re.sub(letters, symbol, text)
    if not any(sym in text for sym in currency_symbols):
        return text
    new_lang_iso1 = lang_iso1.replace('zh', 'zh_CN')
    scale_words = get_scale_words(new_lang_iso1) | language_scale_words.get(lang, {})
    # a symbol in letters is a word of its own, a dot may follow it: Rp25.000, Rp. 25.000
    sym_pat = '(?:' + '|'.join(
        r'(?<!\p{L})' + s + r'(?!\p{L})' if s.isalpha() else re.escape(s) for s in sorted(currency_symbols, key=len, reverse=True)
    ) + ')'
    if scale_words:
        # $5 million, $5-million
        scale_pat = r'(?:(?:\s+|[-‑])(?i:(' + '|'.join(re.escape(w) for w in sorted(scale_words, key=len, reverse=True)) + r'))(?!\w))?'
    else:
        scale_pat = r'()'
    currency_re = re.compile(
        r'(' + sym_pat + r')(?:(?<=\p{L})\.)?\s?(' + number_token_pattern + r')(?!' + number_glue_class + r')' + scale_pat  # $1,000 or $5 million
        + r'|(?:(?<!' + number_glue_class + r')(?<![.,٫٬])|' + number_glued_start + r')(' + number_token_pattern + r')' + scale_pat
        + r'(?!\s' + sym_pat + r'(?:\d|(?<=\p{L})\.?\s?\d))\s?(' + sym_pat + r')'  # 1.000 € or 5 millions €, not 2019 $500
    )

    def _repl(m:re.Match)->str:
        if m.group(1):
            symbol, num_str, scale = m.group(1), m.group(2), m.group(3)
        else:
            symbol, num_str, scale = m.group(6), m.group(4), m.group(5)
        clean = parse_number(num_str, lang)
        if clean is None:
            return m.group(0)
        # ¥ is the yuan in chinese texts, the yen everywhere else
        code = 'CNY' if symbol == '¥' and lang == 'zho' else currency_symbols[symbol]
        value = round(float(clean) * scale_words.get(scale.lower(), 1) if scale else float(clean), 2)
        value = int(value) if value.is_integer() else value
        try:
            words = num2words(value, to='currency', currency=code, lang=new_lang_iso1)
        except Exception:
            return m.group(0)
        if not words:
            return m.group(0)
        # keep a space from a glued prefix, i.e. A$5
        return f' {words}' if m.start() > 0 and m.string[m.start() - 1].isalnum() else words

    return currency_re.sub(_repl, text)

def year2words(year_str:str, lang:str, lang_iso1:str, is_num2words_compat:bool)->str:
    try:
        year = int(year_str)
        first_two = int(year_str[:2])
        last_two = int(year_str[2:])
        lang_iso1 = ((lang_iso1 or 'en') if lang in language_math_phonemes.keys() else default_language_code).replace('zh', 'zh_CN')
        lang_iso1 = lang_iso1.replace('zh', 'zh_CN')
        if not year_str.isdigit() or len(year_str) != 4 or last_two < 10:
            if is_num2words_compat:
                return num2words(year, lang=lang_iso1)
            else:
                return ' '.join(language_math_phonemes[lang].get(ch, ch) for ch in year_str)
        if is_num2words_compat:
            lang_iso1 = lang_iso1.replace('zh', 'zh_CN')
            try:
                # locale year reading: nineteen eighty-four (eng), neunzehnhundertvierundachtzig (deu), nitten hundrede fireogfirs (dan)…
                return num2words(year, to='year', lang=lang_iso1)
            except Exception:
                return num2words(year, lang=lang_iso1)
        else:
            phoneme_map = language_math_phonemes.get(lang, language_math_phonemes[default_language_code])
            return ' '.join(phoneme_map.get(ch, ch) for ch in year_str)
    except Exception as e:
        error = f'year2words() error: {e}'
        print(error)
        # keep the original text, re.sub() callers cannot take a bool
        return year_str

def decade2words(text:str, lang:str, lang_iso1:str, is_num2words_compat:bool)->str:
    # a decade with the language suffix (1960s, 1960's, '60s / 1960er, 60er) is read as a year with its suffix spoken
    # (nineteen sixties, sixties / neunzehnhundertsechziger, sechziger). Left to the other conversions, \b\d{4}\b never
    # sees 1960s and the cardinal reading keeps the suffix glued: one thousand, nine hundred and sixtys
    decade = language_number_suffixes.get(lang)
    if not decade or not is_num2words_compat:
        return text
    new_lang_iso1 = (lang_iso1 or 'en').replace('zh', 'zh_CN')
    decade_re = re.compile(
        r'(?<!' + number_glue_class + r')(?<![.,])'
        r'(?:(1[1-9]\d0|20\d0)|[\'’‘]?([1-9]0))'
        r'(?:' + decade['suffix'] + r')'
        r'(?!' + number_glue_class + r')',
        re.IGNORECASE
    )

    def _repl(m:re.Match)->str:
        try:
            if m.group(1):
                words = num2words(int(m.group(1)), to='year', lang=new_lang_iso1)
            else:
                words = num2words(int(m.group(2)), lang=new_lang_iso1)
        except Exception:
            return m.group(0)
        return get_suffixed_words(words, decade['endings'])

    return decade_re.sub(_repl, text)

def ordinal2words(text:str, lang:str, lang_iso1:str, is_num2words_compat:bool)->str:
    # an ordinal with the language suffix (fra 1er, 2e, 1ᵉʳ, XIXe / spa 1.º, 1.ª, 2do, 3er / ita 1º, 1ª / por 1.º, 1.ª) read
    # with num2words to='ordinal' in the gender and number its suffix tells (language_ordinal_suffixes): premier, deuxième,
    # dix-neuvième / primero, primera, segundo, tercer / primo, prima / primeiro, primeira. Read as a cardinal it kept
    # its letters (un er, dos do, uno a) and a roman one stayed written. The mark is before the number in language_ordinal_prefixes
    ordinals, prefixes = language_ordinal_suffixes.get(lang), language_ordinal_prefixes.get(lang, [])
    if not (ordinals or prefixes) or not is_num2words_compat:
        return text
    new_lang_iso1 = (lang_iso1 or 'en').replace('zh', 'zh_CN')

    def _repl_prefix(m:re.Match, spoken:dict|None)->str:
        n = int(m.group(1))
        if spoken is not None:
            return spoken.get(n, m.group(0))
        try:
            return num2words(n, to='ordinal', lang=new_lang_iso1)
        except Exception:
            return m.group(0)

    for entry in prefixes:
        # not a decimal nor a range (kaping 2,5 / ka-1-3)
        prefix_re = re.compile(r'(?<![\p{L}\p{M}\d-])' + entry['prefix'] + r'(\d++)(?![.,:/\-–—]?\d)', re.IGNORECASE)
        text = prefix_re.sub(lambda m: _repl_prefix(m, entry.get('spoken')), text)
    if not ordinals:
        return text
    ordinal_re = re.compile(r'(?<!' + number_glue_class + r')(?<!\d[.,])(?:(\d+)|([IVXLCDM]+))(\.?[^\W\d_]++)(?!\d)')

    def _repl(m:re.Match)->str:
        if m.group(1):
            n, flags = int(m.group(1)), re.IGNORECASE if ordinals.get('ignore_case') else 0
        elif ordinals.get('roman') and is_roman_numeral(m.group(2)):
            # a short one with L C D M is a word (Me, Ce, De, Le), a caps suffix a word in caps (VIE)
            n, flags = roman_to_int(m.group(2)), 0
        else:
            return m.group(0)
        for entry in ordinals['suffixes']:
            only = entry.get('only')
            if (only is None or only == n) and re.fullmatch(entry['suffix'], m.group(3), flags):
                try:
                    ordinal = num2words(n, to='ordinal', lang=new_lang_iso1)
                except Exception:
                    return m.group(0)
                if entry.get('endings'):
                    ordinal = ' '.join(get_suffixed_words(word, entry['endings']) for word in ordinal.split())
                elif entry.get('apocope'):
                    ordinal = _apocopated(ordinal, m.string, m.end())
                return entry.get('spoken', '{ordinal}').format(ordinal=ordinal)
        return m.group(0)

    def _apocopated(ordinal:str, string:str, end:int)->str:
        # spa el 1.º piso, el 3° día -> el primer piso, el tercer día: a masculine singular ordinal before a word not in
        # "not_before" nor a month (el 1.º de mayo, el 1.º y el 2.º, el 1.º fue Juan, llegó 1.º.)
        apocope = ordinals.get('apocope')
        following = next_word_re.match(string, end) if apocope else None
        if following is None or following.group(1).lower() in apocope_not_before:
            return ordinal
        words = ordinal.split()
        words[-1] = get_suffixed_words(words[-1], apocope['endings'])
        return ' '.join(words)

    def _repl_degree(m:re.Match)->str:
        # ita 1° maggio, il 2° piano / spa 1° de mayo, el 2° piso / por 1° de maio, o 2° lugar: the degree sign typed for º,
        # an ordinal only before a month or after an article
        article, sep, n = m.group(1), m.group(2) or '', int(m.group(3))
        if article is None and not degree_month_re.match(m.string, m.end()):
            return m.group(0)
        try:
            ordinal = num2words(n, to='ordinal', lang=new_lang_iso1)
        except Exception:
            return m.group(0)
        endings = degree['articles'].get(article.lower().replace('’', "'")) if article else None
        if endings:
            ordinal = ' '.join(get_suffixed_words(word, endings) for word in ordinal.split())
        elif article:
            # a masculine article: el 1° piso -> el primer piso. With no article it is a date (1° de mayo), never cut
            ordinal = _apocopated(ordinal, m.string, m.end())
        return f"{article or ''}{sep}{ordinal}"

    degree = ordinals.get('degree') or {}
    next_word_re = re.compile(r'[ \u00A0]+([\p{L}\p{M}]+)')
    apocope_not_before = set(ordinals.get('apocope', {}).get('not_before', [])) | set(degree.get('months', []))
    text = ordinal_re.sub(_repl, text)
    if degree and '°' in text:
        articles = '|'.join(re.escape(a).replace("'", "['’]") for a in sorted(degree['articles'], key=len, reverse=True))
        degree_re = re.compile(
            r"(?:(?<![\p{L}\p{M}'’])(" + articles + r")(\s*))?"
            r'(?<![\d.,\-−+±])(\d+)°(?!\s?(?:[CFK]\b|celsius|fahrenheit|kelvin))',
            re.IGNORECASE
        )
        month_of = r'(?:' + re.escape(degree['of']) + r'\s+)?' if degree.get('of') else ''
        degree_month_re = re.compile(r'\s+' + month_of + r'(?:' + '|'.join(degree['months']) + r')\b', re.IGNORECASE)
        text = degree_re.sub(_repl_degree, text)
    return text

def get_suffixed_words(words:str, endings:dict)->str:
    # a number read with its glued suffix (see language_number_suffixes): sixty -> sixties, drei -> dreier
    for ending, spoken in endings.items():
        if words.endswith(ending):
            return words[:len(words) - len(ending)] + spoken
    return words

def clock2words(text:str, lang:str, lang_iso1:str, tts_engine:str, is_num2words_compat:bool)->str:

    def _n2w(n:int)->str:
        key = (n, lang, is_num2words_compat)
        if key in _n2w_cache:
            return _n2w_cache[key]
        if is_num2words_compat:
            word = num2words(n, lang=lang_iso1)
        else:
            word = math2words(str(n), lang, lang_iso1, tts_engine, is_num2words_compat)
        if not isinstance(word, str):
            word = str(word)
        _n2w_cache[key] = word
        return word

    def _repl_num(m:re.Match)->str:
        # Reject enumeration patterns like "(1.2)"
        start, end = m.start(), m.end()
        if (
            start > 0 and end < len(text)
            and text[start - 1] == '('
            and text[end] == ')'
        ):
            return m.group(0)
        # Parse hh[:mm[:ss]]
        try:
            h = int(m.group(1))
            mnt = int(m.group(2))
            sec = m.group(3)
            sec = int(sec) if sec is not None else None
        except Exception:
            return m.group(0)
        # basic validation; if out of range, keep original
        if not (0 <= h <= 23 and 0 <= mnt <= 59 and (sec is None or 0 <= sec <= 59)):
            return m.group(0)
        # If no language clock rules, just say numbers plainly
        if not lc:
            parts = [_n2w(h)]
            if mnt != 0:
                parts.append(_n2w(mnt))
            if sec is not None and sec > 0:
                parts.append(_n2w(sec))
            return ' '.join(parts)
        special_hours = lc.get('special_hours', {})
        # every template gets every field: its grammar picks the hour it names (Hungarian 2:15 = "negyed {next_hour}")
        fields = dict(hour=_n2w(h), next_hour=_n2w((h + 1) % 24), minute=_n2w(mnt), minute_to_hour=_n2w(60 - mnt))
        if mnt == 0 and (sec is None or sec == 0):
            if h in special_hours:
                phrase = special_hours[h]
            else:
                phrase = lc['oclock'].format(**fields)
        elif mnt == 15:
            phrase = lc['quarter_past'].format(**fields)
        elif mnt == 30:
            phrase = lc['half_past'].format(**fields)
        elif mnt == 45:
            phrase = lc['quarter_to'].format(**fields)
        elif mnt < 30:
            phrase = lc['past'].format(**fields) if mnt != 0 else lc['oclock'].format(**fields)
        else:
            phrase = lc['to'].format(**{**fields, 'minute': fields['minute_to_hour']})
        if sec is not None and sec > 0:
            second_phrase = lc['second'].format(second=_n2w(sec))
            phrase = lc['full'].format(phrase=phrase, second_phrase=second_phrase)
        return phrase

    time_rx = re.compile(
        r'\b([01]?\d|2[0-3]):([0-5]\d)(?::([0-5]\d))?\b'
    )
    lc = language_clock.get(lang) if 'language_clock' in globals() else None
    _n2w_cache = {}
    return time_rx.sub(_repl_num, text)

def math2words(text:str, lang:str, lang_iso1:str, tts_engine:str, is_num2words_compat:bool)->str:

    def _repl_ambiguous(match:re.Match)->str:
        # handles "num SYMBOL num" and "SYMBOL num"
        if match.group(2) and match.group(2) in ambiguous_replacements:
            return f'{match.group(1)} {ambiguous_replacements[match.group(2)]} {match.group(3)}'
        if match.group(3) and match.group(3) in ambiguous_replacements:
            return f'{ambiguous_replacements[match.group(3)]} {match.group(4)}'
        return match.group(0)

    def _ordinal_to_words(m:re.Match)->str:
        n = int(m.group(1))
        if is_num2words_compat:
            try:
                return num2words(n, to='ordinal', lang=(lang_iso1 or 'en'))
            except Exception:
                pass
        # If num2words isn't available/compatible, keep original token as-is.
        return m.group(0)

    # Matches any digits + optional space/NBSP + st/nd/rd/th, not glued into words.
    re_ordinal = re.compile(r'(?<!\w)(\d+)(?:\s|\u00A0)*(?:st|nd|rd|th)(?!\w)')
    text = re.sub(r'(\d)\)', r'\1 : ', text)
    # the language ordinal suffixes first: a french 2nd is "second", not the english rule's "deuxième"
    text = ordinal2words(text, lang, lang_iso1, is_num2words_compat)
    text = re_ordinal.sub(_ordinal_to_words, text)
    # an x between two numbers (4x4, 1920x1080, 3 x 3) is the × operator, spoken below with the language word
    text = number_by_number_re.sub(r'\1 × \2', text)
    # Symbol phonemes
    ambiguous_symbols = {"-", "/", "*", "x"}
    phonemes_list = language_math_phonemes.get(lang, language_math_phonemes[default_language_code])
    lang_script = language_mapping.get(lang, {}).get('script', '')
    replacements = {
        k: v for k, v in phonemes_list.items()
        if not k.isdigit() and k not in [',', '.']
        # letters of the language's own script (e.g. α, π, Ω for greek) are never math symbols
        and not (k.isalpha() and unicodedata.name(k, '').split(' ', 1)[0].lower() == lang_script)
    }
    normal_replacements  = {k: v for k, v in replacements.items() if k not in ambiguous_symbols}
    ambiguous_replacements = {k: v for k, v in replacements.items() if k in ambiguous_symbols}
    # Replace unambiguous symbols everywhere
    if normal_replacements:
        sign_keys = sorted((k for k in normal_replacements if not k.isalpha()), key=len, reverse=True)
        letter_keys = sorted((k for k in normal_replacements if k.isalpha()), key=len, reverse=True)
        sym_alts = []
        if sign_keys:
            sym_alts.append('|'.join(re.escape(k) for k in sign_keys))
        if letter_keys:
            # letter-like symbols (π, α, Ω, ℝ…) only when standalone, never inside a word
            sym_alts.append(r'(?<![\p{L}\p{M}])(?:' + '|'.join(re.escape(k) for k in letter_keys) + r')(?![\p{L}\p{M}])')
        sym_pat = r'(' + '|'.join(sym_alts) + r')'

        def _repl_symbol(m:re.Match)->str:
            # spaced only from a word or a number (20°. -> vingt degrés., 5+3 -> 5 plus 3): "vingt degrés ." paused before
            # the period in the edited sentence (sentence2words() has no normalize_text()), and spaces were doubled
            prev = m.string[m.start() - 1] if m.start() else ''
            nxt = m.string[m.end()] if m.end() < len(m.string) else ''
            before = '' if not prev or prev.isspace() or unicodedata.category(prev) in ('Ps', 'Pi') else ' '
            after = '' if (
                not nxt or nxt.isspace() or nxt in punctuation_split_hard_set or nxt in punctuation_split_soft_set
                or unicodedata.category(nxt) in ('Pe', 'Pf')
            ) else ' '
            return f'{before}{normal_replacements[m.group(1)]}{after}'

        text = re.sub(sym_pat, _repl_symbol, text)
    # Replace ambiguous symbols only in valid equation contexts
    if ambiguous_replacements:
        ambiguous_pattern = (
            r'(?<!\S)'                   # no non-space before
            r'(\d+)\s*([-/*x])\s*(\d+)'  # num SYMBOL num
            r'(?!\S)'                    # no non-space after
            r'|'                         # or
            r'(?<!\S)([-/*x])\s*(\d+)(?!\S)'  # SYMBOL num
        )
        text = re.sub(ambiguous_pattern, _repl_ambiguous, text)
    text = set_formatted_number(text, lang, lang_iso1, is_num2words_compat)
    return text

def is_roman_numeral(token:str)->bool:
    # a token read as a roman number even alone: I V X numerals (II, XIV, VIII) or long ones (XLII, MCMXC),
    # a short one with L C D M is an acronym or a word (DC, CD, MD, CV, MIX, DI)
    return bool(re.fullmatch(r'(?=.)M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})', token)) and (len(token) > 3 or not re.search(r'[LCDM]', token))

def roman_to_int(roman:str)->int|None:
    # uppercase roman number to int, None when it is not a valid one (IIII, VX, LCD)
    if not re.fullmatch(r'(?=.)M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})', roman):
        return None
    i = 0
    result = 0
    while i < len(roman):
        for symbol, value in roman_numbers_tuples:
            if roman.startswith(symbol, i):
                result += value
                i += len(symbol)
                break
    return result

@functools.lru_cache(maxsize=None)
def get_title_roman_patterns(lang:str|None=None)->dict:
    # a title's roman number in caps, next to a chapter word of the book's language (all languages when it has none)
    # or opening the title. a CJK chapter word needs no space (第Ⅳ章, 제IV장), all caps may drop accents (CAPITULO, ΚΕΦΑΛΑΙΟ, KISIM).
    # built once per language: roman2number() runs on every heading and paragraph

    def _alt(words:list[str])->str:
        return '|'.join(map(re.escape, sorted(words, key=len, reverse=True)))

    words = chapter_word_mapping.get(lang) or [w for ws in chapter_word_mapping.values() for w in ws]
    words = set(words) | {word_key(w).replace('ı', 'i') for w in words}
    glued = [w for w in words if re.search(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}]$', w)]
    spaced = [w for w in words if w not in glued]
    numeral = r'(?P<num>[IVXLCDM' + re.escape(''.join(roman_lookalikes)) + r']+)'
    # no word behind the numeral: the end of the title or a punctuation, not a contraction (Part I'm Back)
    no_word = r'(?=\s*(?:$|[^\w\s\'’]))'
    word_first = r'(?<![\p{L}\p{M}])(?i:' + _alt(spaced) + r')\s+)' + numeral + no_word
    # the dot and space after the numeral are taken (an ordinal replaces them), the chapter word is kept
    behind = []
    if spaced:
        behind.append(r'(?P<sep>\.\s*|\s+)(?=(?P<word>(?i:' + _alt(spaced) + r'))(?![\p{L}\p{M}]))')
    if glued:
        behind.append(r'(?P<gsep>\s*)(?=' + _alt(glued) + r')')
    word_after = numeral + r'(?:' + '|'.join(behind) + r')'
    edge = r'\p{Latin}\p{Cyrillic}\p{Greek}\p{Armenian}\p{Nd}\p{M}'
    title_start = r'(?P<pre>^[\s\-–—~*]*)'
    # a paragraph used as a title may open with a word setting the ordinal's ending (Das IV. Kapitel)
    ordinal_rules = language_ordinal_before.get(lang) or {}
    before = list(ordinal_rules.get('before', {}))
    title_start_before = r'(?P<pre>^[\s\-–—~*]*(?:(?i:' + _alt(before) + r')\s+)?)' if before else title_start
    # the same in digits, with the dot, the hyphen or the ending of an ordinal: 1. Kapitel, 1-тарау, 1-nji bap
    digit_after = r'(?P<num>\d{1,5})(?P<sep>' + (rf"{ordinal_rules['suffix']}\s+|" if 'suffix' in ordinal_rules else '')
    digit_after += r'\.\s*|\s*[\-\u2010\u2011]\s*)(?=(?P<word>(?i:' + _alt(spaced) + r'))(?![\p{L}\p{M}])'
    return dict(
        # Chapter IV, Глава XII, Part II: The Return, anywhere in a heading
        word_first=re.compile(r'(?P<pre>' + word_first),
        # CHAPTER IV. THE RETURN opening a paragraph used as a title
        word_first_start=re.compile(r'(?P<pre>^\s*' + word_first),
        # IV. fejezet, IV luku, XII. Bölüm, 第Ⅳ章, 제IV장: the chapter word behind, anywhere in a heading
        word_after=re.compile(r'(?P<pre>)(?<![' + edge + r'])' + word_after),
        word_after_start=re.compile(title_start_before + word_after),
        # 1. Kapitel, 1-тарау opening a heading, or being all of a paragraph used as a title (1. Teil der Arbeit is a list item)
        digit_after=re.compile(title_start_before + digit_after + r')') if spaced else None,
        digit_after_alone=re.compile(title_start_before + digit_after + r'\s*(?:$|[^\w\s]))') if spaced else None,
        # 1. Introduction, 12. The Return opening a heading
        digit_dot=re.compile(title_start + r'(?P<num>\d{1,5})\.\s+(?=[\p{L}\p{P}])'),
        # IV, XII. The Return, IV: Exile opening a heading: a numbering mark may follow, not a comma (I, Robot)
        bare_first=re.compile(title_start + numeral + r'(?=\s*(?:$|[.:\-–—]))'),
        # IV. standing alone in a paragraph used as a title, never prose (I, for one, agree)
        bare_alone=re.compile(title_start + numeral + r'(?=[\s.:\-–—~*]*$)'),
        # any numeral of a CJK text, not glued to latin letters or digits (ロッキーIV, Ⅳ 旅立ち)
        cjk_any=re.compile(r'(?P<pre>)(?<![' + edge + r'])' + numeral + r'(?![' + edge + r'])'),
    )

def get_title_romans(doc_bodies:list[str])->set:
    # roman numbers a book counts its titles with (I, II, III...): a title opening with a bare roman number is a number
    # only when the book has the one before or after it too, so a title word made of roman letters (DIX, MIX, DC)
    # or a lone I (a poem titled I) stays written. the same in every language: it only reads the book's own titles
    from html import unescape as html_unescape
    patterns = get_title_roman_patterns()
    lookalikes = str.maketrans(roman_lookalikes)
    found = set()
    for body in doc_bodies:
        headings = re.findall(r'<h[1-6]\b[^>]*>(.*?)</h[1-6]\s*>', body, flags=re.DOTALL | re.IGNORECASE)
        pieces = [(patterns['bare_first'], piece) for heading in headings for piece in re.split(r'<[^>]+>', heading)]
        pieces += [(patterns['bare_alone'], piece) for piece in re.split(r'<[^>]+>', body)]
        for pattern, piece in pieces:
            m = pattern.match(html_unescape(piece).strip())
            if m:
                roman = m.group('num').translate(lookalikes)
                if roman_to_int(roman) is not None:
                    found.add(roman)
    values = {roman_to_int(roman) for roman in found}
    return {roman for roman in found if roman_to_int(roman) - 1 in values or roman_to_int(roman) + 1 in values}

def roman2number(title:str, lang:str|None=None, lang_iso1:str|None=None, at_start:bool=False, title_romans:set|None=None)->str:
    # a title's roman number in caps is converted when a chapter word of the book's language is next to it: in front with
    # no word behind (Chapter IV, Part II: The Return) or behind (IV. fejezet, IV luku, 第Ⅳ章), or when it opens the title
    # and the book counts its titles with it (IV, XII. The Return). Louis XIV, Chapter IV The Return, I, Robot, DIX stay written.
    # before a chapter word, language_ordinal_before reads it as an ordinal: IV. Kapitel, 4. Kapitel -> viertes Kapitel.
    # the dot of a number opening a title is no end of sentence (1. Introduction -> 1, Introduction): NonTextFilter cut the
    # number off and dropped it as a lone digit, and all of a title with a single word behind (1. fejezet).
    # in a CJK text any latin capitals making a roman number are one, titles or not (ロッキーIV).
    # at_start: a paragraph used as a title must open with it (CHAPTER IV. THE RETURN) or be the numeral alone (IV.)

    def _inflect(word:str, endings:list)->str:
        for old, new in endings:
            if word.endswith(old):
                return word[:-len(old)] + new
        return word

    def _repl(m:re.Match)->str:
        value = roman_to_int(m.group('num').translate(lookalikes))
        if value is None:
            return m.group(0)
        return f"{m.group('pre')}{value}"

    def _repl_bare(m:re.Match)->str:
        if m.group('num').translate(lookalikes) not in (title_romans or ()):
            return m.group(0)
        return _repl(m)

    def _repl_after(m:re.Match)->str:
        num = m.group('num')
        value = int(num) if num.isdecimal() else roman_to_int(num.translate(lookalikes))
        if value is None:
            return m.group(0)
        # a language may have only spaced (Kapitel) or only CJK (章) chapter words, so some groups may not exist
        groups = m.groupdict()
        word = groups.get('word')
        if word and ordinal_rules is not None and lang_iso1:
            try:
                ordinal = ordinal_rules.get('spoken', {}).get(value) or num2words(value, lang=lang_iso1, to='ordinal')
                # a word right before the numeral sets the ending (das vierte, im vierten), else the chapter word's gender (viertes)
                prev = re.search(r'([\p{L}\p{M}]+)\s+$', m.string[:m.start('num')])
                endings = ordinal_rules.get('before', {}).get(prev.group(1).casefold()) if prev else None
                if endings is None:
                    endings = ordinal_rules.get('endings', {}).get(genders.get(word_key(word)), [])
                # the ordinal takes the numeral and its dot: IV. Kapitel -> viertes Kapitel
                return f"{m.group('pre')}{' '.join(_inflect(w, endings) for w in ordinal.split())} "
            except Exception:
                pass
        if word and not re.search(r'[\p{L}\p{N}]', m.string[:m.start('num')]):
            return f"{m.group('pre')}{value} "
        return f"{m.group('pre')}{value}{groups.get('sep') or groups.get('gsep') or ''}"

    def _repl_cjk(m:re.Match)->str:
        # unicode numerals always (Ⅳ), latin letters from 2 letters read as a number alone (IV, XII), not CD, CM, DC, X線, Vサイン
        num = m.group('num')
        if not re.search(r'[\u2160-\u216F]', num) and (len(num) < 2 or not is_roman_numeral(num.translate(lookalikes))):
            return m.group(0)
        return _repl(m)

    lookalikes = str.maketrans(roman_lookalikes)
    patterns = get_title_roman_patterns(lang)
    ordinal_rules = language_ordinal_before.get(lang)
    genders = {word_key(w): g for w, g in (ordinal_rules or {}).get('genders', {}).items()}
    if at_start:
        title = patterns['word_first_start'].sub(_repl, title, count=1)
        title = patterns['word_after_start'].sub(_repl_after, title, count=1)
        if patterns['digit_after_alone']:
            title = patterns['digit_after_alone'].sub(_repl_after, title)
        title = patterns['bare_alone'].sub(_repl_bare, title)
    else:
        title = patterns['word_first'].sub(_repl, title)
        title = patterns['word_after'].sub(_repl_after, title)
        if patterns['digit_after']:
            title = patterns['digit_after'].sub(_repl_after, title)
        title = patterns['bare_first'].sub(_repl_bare, title)
        title = patterns['digit_dot'].sub(r'\g<pre>\g<num>, ', title)
    if language_mapping.get(lang, {}).get('script') in ('chinese', 'japanese', 'hangul'):
        title = patterns['cjk_any'].sub(_repl_cjk, title)
    return title

def word_key(word:str)->str:
    # case and accent free form of a word: all caps often drop the accents (ETE/été, ΣΟΦΙΑ/Σοφία)
    return ''.join(c for c in unicodedata.normalize('NFD', word.casefold()) if not unicodedata.combining(c))

def title_key(title:str)->str:
    # word_key() of a title, its hyphens read as spaces (twenty-one, 1-тарау), the Turkish ı as i (KISIM/kısım) and ’ as '
    key = unicodedata.normalize('NFC', word_key(title)).replace('ı', 'i').replace('’', "'")
    return ' '.join(re.split(r'[\s\-\u2010\u2011]+', key)).strip()

def get_known_words(text:str)->set:
    # words the text writes with a lowercase letter (secret, Tower, McGuire): the same word in all caps is a real word, not an acronym
    return {word_key(w) for w in set(re.findall(r'[\p{L}\p{M}]+', text)) if not w.isupper()}

def get_abbreviations(text:str)->set:
    # the abbreviations a book writes, in lowercase and without their period, whatever its language: a short word with a period
    # nearly each time, the sentence going on after it (dhr. Jansen, kl. fem). It goes on before a lowercase letter, a digit
    # or a name, a capitalized word the book never writes in lowercase (Punkt: Kiss & Strunk 2006, Unsupervised Multilingual
    # Sentence Boundary Detection). None for a script without capital letters nor for a text not starting its sentences with one
    words = re.findall(r'(?<![\p{L}\p{M}\p{N}.])([\p{Lu}\p{Ll}][\p{Lu}\p{Ll}\p{M}]*+)(\.(?![\p{L}\p{M}\p{N}.…]))?(?:\s+(\d|[\p{Lu}\p{Ll}][\p{Lu}\p{Ll}\p{M}]*+))?', text, overlapped=True)
    lowercase_words = {word for word, _, _ in words if word.islower()}
    bare, dotted, goes_on, lowercase_after = Counter(), Counter(), Counter(), Counter()
    sentences = starts = 0
    for word, period, after in words:
        key = word.lower()
        if not period:
            bare[key] += 1
            continue
        dotted[key] += 1
        if after.isdigit():
            goes_on[key] += 1
        elif after:
            is_start = not after[0].islower() and after.lower() in lowercase_words
            sentences += 1
            starts += is_start
            goes_on[key] += not is_start
            lowercase_after[key] += after[0].islower()
    if starts < sentences * 0.5:
        return set()
    return {
        key for key, count in dotted.items()
        if 1 < len(key) <= 6 and (
            (count >= 3 and bare[key] <= count * 0.05 and goes_on[key] >= count * 0.75)
            or (not bare[key] and lowercase_after[key] == count)
        )
    }

# the tags starting a paragraph or a line, for get_sentence_words()
paragraph_tags_re = re.compile(r'</?(?:p|div|h[1-6]|li|d[dt]|blockquote|br)\b[^>]*>', re.IGNORECASE)
# a capitalized word after a dotted capital letter (U.S. Army) not itself a label (A. Yes), starting a sentence or a
# paragraph, or inside a sentence
capitalized_word_re = re.compile(
    r'(?:(?P<letter>(?<![\p{L}\p{M}\p{N}])(?<!(?:\p{Co}|[\p{L}\p{M}\p{N}]{2}[.!?:;…]["\'\p{Pf}]*)\s*)\p{Lu}\.)(?&space)|(?P<start>(?<=[\p{L}\p{M}]{3})[.!?…](?&space)|\p{Co})|(?<=[\p{L}\p{M}\p{N},;])(?&space))'
    r'[\s\p{Ps}\p{Pi}\p{Pf}"\']*(?!\p{Lu}\.)(?P<word>\p{Lu}[\p{Ll}\p{M}]*+)(?!\p{L})(?(DEFINE)(?P<space>(?=["\'\p{Pi}\p{Pf}]*\s)))'
)

# a letter the book writes as a word after another one, bare (Well A, antigen P), and a lowercase abbreviation before a
# lowercase word or a digit (bezw. in), for get_sentence_words()
bare_letter_re = re.compile(r'(?<![\p{L}\p{M}\p{N}])([\p{L}\p{M}]+[ \u00A0-]\p{Lu})(?![\p{L}\p{M}\p{N}.\'’*_—–-]|\s*[*—–…]|\s+\p{Lu})')
lowercase_abbr_re = re.compile(r'(?<![\p{L}\p{M}\p{N}.])(\p{Ll}[\p{L}\p{M}]+\.)\s+[\p{Ll}\p{N}]')

def get_sentence_words(text:str)->dict:
    # how sure a capitalized word is to start a sentence, for every word a book also writes in lowercase and whatever its
    # language, to tell "in the U.S. The war" from "the U.S. Army" or "Plan B. It" from "Ulysses S. Grant":
    # 3 a sure one: hardly ever capitalized inside a sentence, starting more sentences than it follows a dotted capital, and
    #   either one of the 100 words the book writes the most (the, he, in) or a rarer one mostly there to start them (however)
    # 2 seen starting one and nearly never capitalized elsewhere (every)
    # 1 nearly never capitalized inside one
    # 0 at least as often in lowercase, a name at times (club, food)
    # a word missing here is a name first (Grant, Hill). A capital letter the book writes as a title, dotted between a
    # lowercase word and a name (de M. Guizot, y D. Alonso), is there with its dot, as are the abbreviations seen before a
    # lowercase word (bezw.), and a letter written as a word is there after the one before it (well a, antigen p)
    letter, start, inside, pairs, ends = Counter(), Counter(), Counter(), Counter(), Counter()
    for m in capitalized_word_re.finditer(text):
        word = m.group('word').lower()
        if m.group('letter'):
            before = text[max(0, m.start() - 2):m.start()]
            letter[word] += 1
            pairs[(m.group('letter'), word, before[:1].islower() and before[1:].isspace())] += 1
        elif m.group('start') == '.':
            ends[(re.search(r'[\p{L}\p{M}]+$', text[max(0, m.start() - 16):m.start()]).group().lower(), word)] += 1
        elif m.group('start'):
            start[word] += 1
        else:
            inside[word] += 1
    text_words = re.findall(r'[\p{L}\p{M}]+', text)
    lowercase = Counter(w for w in text_words if w.islower())
    frequent = {w for w, _ in lowercase.most_common(100)}
    # a word nearly always dotted before a rarer capitalized one is an abbreviation and starts no sentence (Mrs. Hill)
    totals, dotted_words, dotted_names = Counter(w.lower() for w in text_words), Counter(), Counter()
    for (before, w), count in ends.items():
        dotted_words[before] += count
        dotted_names[before] += count if w not in frequent else 0
    for (before, w), count in ends.items():
        is_abbr = dotted_words[before] >= 3 and dotted_words[before] * 4 >= totals[before] * 3
        (inside if is_abbr and dotted_names[before] * 2 > dotted_words[before] else start)[w] += count
    words = {}
    for w, count in lowercase.items():
        starts, names = start[w], inside[w]
        others = names + letter[w]
        # once or twice after a letter proves nothing (Plan B. It), more is a name (M. Cousin)
        capitals = names if letter[w] < 3 else others
        is_starter = starts >= 2 and starts * 10 >= count and starts > others * 2
        if starts > letter[w] and (starts > names or count > names * 8) and (
            (count >= names * 5 and (w in frequent or is_starter)) or (count * 2 >= names and is_starter)
        ):
            words[w] = 3
        elif count >= capitals:
            is_common = count >= capitals * 20
            words[w] = 2 if count >= max(2, names * 20) and starts and starts >= letter[w] else int(is_common)
    titles = Counter()
    for (dotted, w, is_title), count in pairs.items():
        titles[dotted] += -count if words.get(w) == 3 else count if is_title and w not in words else 0
    words.update((dotted, 0) for dotted, count in titles.items() if count >= 3)
    words.update((abbr, 0) for abbr in lowercase_abbr_re.findall(text))
    words.update((re.sub(r'[\u00A0-]', ' ', bare).lower(), 0) for bare in bare_letter_re.findall(text))
    return words

def acronym2letters(text:str, lang:str, known_words:set|None=None)->str:
    # spell all caps acronyms letter by letter (CIA -> C I A) so the TTS does not read them as a word,
    # all caps words (SECRET, AGENCY, TOWER) stay untouched. an all caps token is an acronym when it is short
    # (CIA, OSS, US, IT) outside a caps passage, or when the text never writes it in lowercase and it is
    # unpronounceable (HTML, USSR). only cased scripts have acronyms to detect: latin, cyrillic, greek, armenian.

    def _units(cluster:str)->list[str]:
        # consonant cluster to sounds: digraphs (sch, ch, th, sz, cz...) and doubled letters are one sound
        units = []
        i = 0
        while i < len(cluster):
            for size in (3, 2):
                if cluster[i:i + size] in digraph_sonority:
                    units.append(cluster[i:i + size])
                    i += size
                    break
            else:
                j = i
                while j < len(cluster) and cluster[j] == cluster[i]:
                    j += 1
                units.append(cluster[i:j])
                i = j
        return units

    def _base(unit:str)->str:
        return unit if unit in digraph_sonority else unit[0]

    def _sonority(unit:str)->int:
        base = _base(unit)
        return digraph_sonority.get(base, letter_sonority.get(base, 2))

    def _onset_pair(a:str, b:str)->bool:
        # sonority rises toward the vowel (bl, tr, kn, ps), or s + stop/nasal (st, sp, sm), or prenasalized (mb, nd)
        a, b = _base(a), _base(b)
        sa, sb = _sonority(a), _sonority(b)
        return sb > sa or (a in ('s', 'z', 'sz') and (sb in (1, 3) or b in ('f', 'v'))) or (a in ('m', 'n') and b in ('b', 'd', 'g', 'j', 'z', 'dz'))

    def _onset_ok(units:list[str])->bool:
        if len(units) < 2:
            return True
        if len(units) == 2:
            return _onset_pair(units[0], units[1])
        if len(units) == 3 and _onset_pair(units[1], units[2]):
            return (units[0] in ('s', 'z', 'm', 'n') and _onset_pair(units[0], units[1])) or _sonority(units[0]) < _sonority(units[1])
        return False

    def _coda_ok(units:list[str])->bool:
        # sonority falls after the vowel (nd, rst, lk), a fricative may close it (ts, pf, ks), stop + t (pt, ct, dt), fricative + nasal (ism, rhythm).
        # a doubled consonant only right after the vowel (oss, herrn, not urss)
        for i in range(1, len(units)):
            a, b = units[i - 1], units[i]
            if len(b) > 1 and b not in digraph_sonority:
                return False
            sa, sb = _sonority(a), _sonority(b)
            if not (sb < sa or sb == 2 or (sb == sa and sa in (3, 4)) or (sa == 1 and b == 't') or (sa == 2 and sb == 3)):
                return False
        return True

    def _is_pronounceable(token:str)->bool:
        word = re.sub(r'[^a-z]', '', unidecode(token).lower())
        # McGUIRE, McLEAN: the prefix is said apart
        if len(word) > 4 and word.startswith('mc'):
            word = word[2:]
        # h after a vowel lengthens it (JOHN, STAHL, AHMED)
        word = re.sub(r'(?<=[aeiouy])h(?=[^aeiouy])', '', word)
        if not word:
            return True
        shape = ''.join('v' if c in 'aeiou' or (c == 'y' and (i + 1 == len(word) or word[i + 1] not in 'aeiou')) else 'c' for i, c in enumerate(word))
        if 'v' not in shape:
            return False
        first, last = shape.index('v'), shape.rindex('v')
        medials = [_units(word[first + m.start():first + m.end()]) for m in re.finditer(r'c+', shape[first:last + 1])]
        return (
            _onset_ok(_units(word[:first]))
            and _coda_ok(_units(word[last + 1:]))
            and all(any(_coda_ok(units[:k]) and _onset_ok(units[k:]) for k in range(len(units) + 1)) for units in medials)
        )

    def _is_caps_neighbour(gap:str, word:str)->bool:
        # an all caps word in the same phrase (TOP SECRET CIA FILES, ODD CRAFT), or glued by a hyphen (WI-FI, CD-ROM)
        if gap in ('-', '\u2010', '\u2011'):
            return word.isupper()
        if any(ch in punctuation_split_hard_set or ch in '\r\n' or 0xE000 <= ord(ch) <= 0xF8FF for ch in gap):
            return False
        return len(word) > 1 and word.isupper() and (word_key(word) in known_words or (len(word) > 3 and _is_pronounceable(word)))

    def _in_caps_context(start:int)->bool:
        idx = word_index[start]
        if idx > 0:
            p_start, p_end, p_word = word_spans[idx - 1]
            if _is_caps_neighbour(source[p_end:start], p_word):
                return True
        if idx + 1 < len(word_spans):
            n_start, n_end, n_word = word_spans[idx + 1]
            if _is_caps_neighbour(source[word_spans[idx][1]:n_start], n_word):
                return True
        return False

    def _repl(m:re.Match)->str:
        token, plural = m.group(1), m.group(2)
        # BAB 1, DEL 2, BOB 3: a chapter word is no acronym
        if not plural and word_key(token) in chapter_words:
            return m.group(0)
        # a short token in caps is an acronym even when it is also a word (US, IT, WHO), a long one is a word (SECRET)
        if len(token) > short_max and word_key(token) in known_words:
            return m.group(0)
        # NOOO, HMMM, GRRR stretch their last letter, СССР does not
        if len(token) > 3 and re.search(r'(.)\1\1$', token):
            return m.group(0)
        start, end = m.start(), m.end()
        near_digit = (start > 0 and source[start - 1].isdigit()) or (end < len(source) and source[end].isdigit())
        # roman numbers outside chapter words (Louis XIV, World War II) stay written, MI6 or CDs are not roman numbers
        if not plural and not near_digit and is_roman_numeral(token):
            return m.group(0)
        if _is_pronounceable(token) and (len(token) > short_max or caps_text or _in_caps_context(start)):
            return m.group(0)
        return ' '.join(token) + plural

    letters = r'\p{Latin}\p{Cyrillic}\p{Greek}\p{Armenian}'
    token_pattern = re.compile(r'(?<![' + letters + r'\p{M}])((?:(?=\p{Lu})[' + letters + r']){2,})(s?)(?![' + letters + r'\p{M}])')
    if not token_pattern.search(text):
        return text
    letter_sonority = {
        **dict.fromkeys('pbtdkgcq', 1),
        **dict.fromkeys('fvszhx', 2),
        **dict.fromkeys('mn', 3),
        **dict.fromkeys('lr', 4),
        **dict.fromkeys('wjy', 5),
    }
    digraph_sonority = {
        'tch': 2, 'sch': 2, 'ch': 2, 'sh': 2, 'th': 2, 'ph': 2, 'gh': 2, 'kh': 2, 'zh': 2,
        'sz': 2, 'zs': 2, 'cs': 2, 'rz': 2, 'cz': 1, 'dz': 1, 'ck': 1, 'gn': 3, 'wh': 5, 'wr': 4, 'rh': 4,
    }
    if known_words is None:
        known_words = get_known_words(text)
    chapter_words = {word_key(word) for words in chapter_word_mapping.get(lang, []) for word in words.split()}
    short_max = 2 if lang in acronym_as_word_languages else 3
    source = text
    word_spans = [(m.start(), m.end(), m.group()) for m in re.finditer(r'[' + letters + r'\p{M}]+', text)]
    word_index = {s: i for i, (s, e, w) in enumerate(word_spans)}
    # a text mostly in caps (telegram, all caps book or title): only unpronounceable tokens are spelled
    caps_text = False
    if language_mapping.get(lang, {}).get('script') in ('latin', 'cyrillic', 'greek', 'armenian'):
        cased = [w for s, e, w in word_spans if len(w) > 1 and (w.isupper() or w.islower() or w.istitle())]
        caps_text = len(cased) > 0 and sum(1 for w in cased if w.isupper()) * 2 > len(cased)
    return token_pattern.sub(_repl, text)

def is_latin(s:str)->bool:
    return all((u'a' <= ch.lower() <= 'z') or ch.isdigit() or not ch.isalpha() for ch in s)

def foreign2latin(text:str, base_lang:str)->str:

    def _script_of(word:str)->str:
        for ch in word:
            if ch.isalpha():
                name = unicodedata.name(ch, '')
                if 'CYRILLIC' in name:
                    return 'cyrillic'
                if 'LATIN' in name:
                    return 'latin'
                if 'ARABIC' in name:
                    return 'arabic'
                if 'HANGUL' in name:
                    return 'hangul'
                if 'HIRAGANA' in name or 'KATAKANA' in name:
                    return 'japanese'
                if 'CJK' in name or 'IDEOGRAPH' in name:
                    return 'chinese'
        return 'unknown'

    def _romanize(word:str)->str:
        scr = _script_of(word)
        if scr == 'latin':
            return word
        try:
            if scr == 'chinese':
                return ''.join(x[0] for x in pinyin(word, style=Style.NORMAL))
            if scr == 'japanese':
                k = pykakasi.kakasi()
                k.setMode('H', 'a')
                k.setMode('K', 'a')
                k.setMode('J', 'a')
                k.setMode('r', 'Hepburn')
                return k.getConverter().do(word)
            if scr == 'hangul':
                return unidecode(word)
            if scr == 'arabic':
                return unidecode(phonemize(word, language='ar', backend='espeak'))
            if scr == 'cyrillic':
                return unidecode(phonemize(word, language='ru', backend='espeak'))
            return unidecode(word)
        except Exception:
            return unidecode(word)

    def _repl(m:re.Match)->str:
        return _romanize(m.group())

    # words are romanized in place, what is between them (hyphens, apostrophes, slashes, spaces) stays as written.
    # rebuilding the spacing from split tokens glued a space after any sign (well-known -> well- known, and/or -> and/ or),
    # the spacing of real punctuation (, . ! ?) is normalized later by normalize_text(). SML tags are never romanized
    word_pattern = re.compile(r'\w+')
    out:list[str] = []
    last = 0
    for m in SML_TAG_PATTERN.finditer(text):
        out.append(word_pattern.sub(_repl, text[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(word_pattern.sub(_repl, text[last:]))
    return ''.join(out)

def normalize_sml_tags(text:str)->tuple[bool, str]:
    out = []
    stack = []
    last = 0
    for m in SML_TAG_PATTERN.finditer(text):
        start, end = m.span()
        out.append(text[last:start])
        tag = m.group("tag")
        close = bool(m.group("close"))
        value = m.group("value")
        info = TTS_SML.get(tag)
        if not info:
            out.append(m.group(0))
            last = end
            continue
        if info.get("paired"):
            if close:
                if not stack or stack[-1] != tag:
                    error = f'normalize_sml_tags() error: unmatched closing tag [/{tag}]'
                    return False, error
                stack.pop()
                out.append(f"[/{tag}]")
            else:
                stack.append(tag)
                if value is not None:
                    out.append(f"[{tag}:{value.strip()}]")
                else:
                    error = f'normalize_sml_tags() error: paired tag [{tag}] requires a value'
                    return False, error
        else:
            if close:
                error = f'normalize_sml_tags() error: non-paired tag [/{tag}] is invalid'
                return False, error
            # keep a duration ([pause:10], [pause:10s], [pause:1,5 sec], [pause:500ms]) normalized to seconds:
            # the engines' _convert_sml() reads it with float(). anything else falls back to the static tag,
            # as before, so a stray "[pause: xyz]" in an ebook never aborts the conversion.
            seconds = None
            if value is not None and value.strip():
                duration = re.fullmatch(r'\s*(\d+(?:[.,]\d+)?)\s*(ms|s|sec|secs|second|seconds)?\s*', value, flags=re.IGNORECASE)
                if duration:
                    seconds = float(duration.group(1).replace(',', '.'))
                    if (duration.group(2) or '').lower() == 'ms':
                        seconds /= 1000
            if seconds is not None and math.isfinite(seconds) and seconds > 0:
                out.append(f"[{tag}:{seconds:g}]")
            else:
                out.append(info['static'])
        last = end
    out.append(text[last:])
    if stack:
        error = f"normalize_sml_tags() error: unclosed tag(s): {', '.join(stack)}"
        return False, error
    return True, ''.join(out)

def escape_sml(text:str)->tuple[str, list[str]]:
    sml_blocks:list[str] = []

    def _replace(m:re.Match[str])->str:
        sml_blocks.append(m.group(0))
        return chr(_sml_escape_tag + len(sml_blocks) - 1)

    return SML_TAG_PATTERN.sub(_replace, text), sml_blocks

def restore_sml(text:str, sml_blocks:list[str])->str:
    # single C-level pass with a translate table instead of one full-string replace per escaped tag
    if not sml_blocks:
        return text
    return text.translate(str.maketrans({chr(_sml_escape_tag + i): block for i, block in enumerate(sml_blocks)}))

def sml_token(tag:str, value:str|None=None, close:bool=False)->str:
    if close:
        return f"[/{tag}]"
    if value is not None:
        return f"[{tag}:{value}]"
    return f"[{tag}]"

@functools.lru_cache(maxsize=None)
def _normalize_text_tables(lang:str)->tuple:
    # compile-once tables for normalize_text(): every pattern below depends only on static data
    # (and lang for the specialchar map), but rebuilding them per call meant paying
    # the compile cost once per chapter block of a book.
    # Remove emojis
    emoji_pattern = re.compile(f"[{''.join(emojis_list)}]+", flags=re.UNICODE)
    # a word and its period, for the abbreviations of the book (get_abbreviations())
    abbr_pattern = re.compile(r'(?<![\p{L}\p{M}\p{N}.])([\p{L}\p{M}]{2,6})\.(?![\p{L}\p{M}\p{N}.…])')
    # unicode roman numerals (Ⅳ, ⅻ) to letters the TTS can read, titles were converted to numbers before
    unicode_roman_pattern = re.compile(r'[\u2160-\u217F]+')
    # dotted letters like a., c.i.a., F.B.I., U.S.A, С.С.С.Р.: an acronym is always spelled, one letter per word
    # never the end of a word: don't. Bratt's. il l'a. İzmir'e. DON'T. (was: don'T, and no period). l'O.N.U. and d'A. Dumas are
    # nor the one after a hyphen or a slash ending a sentence: allons-y. vê-o. personn-e. 90 km/h. (was: allons-Y)
    acronym_pattern = re.compile(r'(?<![\p{L}\p{M}\p{N}])(?!(?<=[\p{L}\p{M}\p{N}][\'’])[a-zSTDM]\.(?![\p{L}\p{M}\p{N}]))(?!(?<=[\p{L}\p{M}][-‑/])[a-z]\.(?![\p{L}\p{M}\p{N}]|\s+[\p{Ll}\p{N}]))(?:(?:[a-zA-Z]|\p{Lu})\.)+(?:[a-zA-Z]|\p{Lu})?(?![\p{L}\p{M}\p{N}])(?:\.(?![\p{L}\p{N}]))?')
    # Replace multiple newlines ("\n\n", "\r\r", "\n\r", etc.) with a [pause] 1.4sec
    pause_pattern = re.compile(r'(?:\r\n|\r|\n){2,}')
    pause_repl = f" {sml_token('pause')} "
    # Replace single newlines ("\n" or "\r") with spaces
    newline_pattern = re.compile(r'\r\n|\r|\n')
    # Replace punctuations causing hallucinations
    switch_pattern = re.compile(f"[{''.join(map(re.escape, punctuation_switch.keys()))}]")
    # remove unwanted chars
    chars_remove_table = str.maketrans({ch: ' ' for ch in chars_remove})
    # replace double quotes by a comma if no punctuation precedes it
    quote_norm_pattern = re.compile(r'\s*"\s*')
    quote_comma_pattern = re.compile(r'(?<=[\p{L}\p{N}])"(?=[\p{L}\p{N}]|$)')
    # Replace multiple spaces with single space
    spaces_pattern = re.compile(r'\s+')
    # Replace ok by 'Okay'
    ok_pattern = re.compile(r'\bok\b', flags=re.IGNORECASE)
    # a soft punctuation against a hard one is dropped, the hard one ends the sentence: (with Bob). switched to "Bob,."
    # was read "Bob, .", (He left.) Then "left., Then". Combining marks are letters, never dropped
    hard_class = '[' + ''.join(map(re.escape, punctuation_split_hard_set)) + ']'
    soft_class = '[' + ''.join(map(re.escape, (c for c in punctuation_split_soft_set if not unicodedata.category(c).startswith('M')))) + ']'
    soft_hard_pattern = re.compile(r'(?:\s*' + soft_class + r')+\s*(?=' + hard_class + r')|(?<=' + hard_class + r')(?:\s*' + soft_class + r')+')
    # Reduce multiple consecutive punctuations hard/soft (non-capturing alternation keeps \2 correct)
    hard_pattern = re.compile(r'(\s*((?:' + '|'.join(map(re.escape, punctuation_split_hard_set)) + r'))\s*)+')
    soft_pattern = re.compile(r'(\s*((?:' + '|'.join(map(re.escape, punctuation_split_soft_set)) + r'))\s*)+')
    # Add a space between UTF-8 characters and numbers
    letterdigit_pattern = re.compile(r'(?<=[\p{L}])(?=\d)|(?<=\d)(?=[\p{L}])')
    # Replace special chars with words
    specialchars = specialchars_mapping.get(lang, specialchars_mapping.get(default_language_code, specialchars_mapping['eng']))
    specialchars_table = {ord(char): f" {word} " for char, word in specialchars.items()}
    # a one letter dotted word: an initial right before it (J. K. Rowling), the word after it (Plan B. It, "Plan B." It)
    initial_before_pattern = re.compile(r'(?<![\p{L}\p{M}\p{N}])(\p{L})\.[ \u00A0]+$')
    word_after_pattern = re.compile(r'["\'\p{Pi}\p{Pf}]*+\s*+[\p{Ps}\p{Pi}\p{Pf}"\']*+(\S)([\p{L}\p{M}]*)')
    # the one letter words a text writes in lowercase, alone (a man) or elided before a vowel (l'homme), and what follows one
    # starting a sentence: a word (A man), the rest of an elided one (L'homme, I'm) or a space (E' vero), never a dot
    # (A. Smith), a comma (t. I, p. 5) nor a capital (O'Brien)
    vowel_class = r'[^\P{Ll}bcdfgjklmnpqrstvwxz]'
    one_letter_pattern = re.compile(r'(?<![\p{L}\p{M}\p{N}\'’.-])\p{Ll}(?=\s+\p{L})|(?<![\p{L}\p{M}\p{N}])[bcdjlmnst][\'’](?=' + vowel_class + ')')
    one_letter_after_pattern = re.compile(r'\s+(?=["\'\p{Pi}\p{Pf}\p{L}\p{N}])|([\'’])(?:(\s)|(' + vowel_class + r')|\p{Ll})')
    # the word after the one starting a sentence, in lowercase: Every other year
    # the sentence going on in lowercase after its first word (Every other year), not a name (Food and Drug, Hill, a)
    lowercase_next_pattern = re.compile(r"(?:['’][\p{L}\p{M}]+)?\s+\p{Ll}[\p{L}\p{M}]*+(?!\s+\p{Lu})")
    # a name going on (E. Main Street, not Antigen P) or an abbreviation (B. Ed. in)
    name_next_pattern = re.compile(r"(?:['’][\p{L}\p{M}]+)?\s+\p{Lu}[\p{L}\p{M}.]|\.\s*[\p{Ll},;–—-]")
    # the word or number before a dotted letter, or against it (Jell-O., AT&T.)
    word_before_pattern = re.compile(r"([\p{L}\p{N}][\p{L}\p{M}]*)(?:([-‑&])|['’]|\s+[\p{Ps}\p{Pi}\"']*)$")
    # a quote opening a sentence (Nicky K. "Thank you), not a nickname (William F. "Buffalo Bill" Cody)
    quote_next_pattern = re.compile(r'\s+["„\p{Pi}]{1,2}[\'’]?(?=\p{Lu})(?![^"\p{Pi}\p{Pf}]{1,30}["\p{Pi}\p{Pf}]\s+\p{Lu})')
    # an author given with the surname first inside a paragraph, alone (. Provine, William B.) or in a list (Skegg K, Doll R.)
    author_before_pattern = re.compile(
        r"(?:(?:^|\p{Co}|(?:[;:&)\]•·*–—-]|(?<=[\p{L}\p{M}\p{N}]{2})\.)\s)\s*(\p{Lu}[\p{L}\p{M}'’-]+),\s+(\p{Lu}[\p{Ll}\p{M}]+\s+)?"
        r"|\p{Lu}[\p{L}\p{M}'’-]+\s+(?![IVX]+\b)\p{Lu}{1,3}\.?\s*,\s+(\p{Lu}[\p{L}\p{M}'’-]+)\s+)$"
    )
    # one more name after the first one of a list (Smith, J. Hill and B. Stone)
    name_list_pattern = re.compile(r',|\s+(?:&|\p{Ll}{1,3})\s+\p{Lu}\.')
    # the authors starting an entry of a bibliography, after a number at times, the surname first with a comma (Dyer, Frederick
    # H.; Fain, A. and Lukoschus, F. S.) or without one (Pevsner N, Hubbard E.), two of them for sure (not Group A, Group B)
    entry_start = r"(?:^|[\p{Co}\n])\s*(?:[–—•*·-]\s*|\[?(?:\p{N}+|\p{Ll}[\p{Ll}\p{M}\s'’-]{1,40})[.\])]\s+)?"
    surname = r"\p{Lu}[\p{L}\p{M}'’-]+"
    # de Witte, Von Bergen, El Sohl, not In December, James V. Carmichael
    particle = r'(?:[DdLl][aeiou]|[Dd]e[lnrs]|[Dd]os|[Vv][ao]n|[Tt]e[nr]|[AaEe]l|[Aa][fv]|[Zz]u|[Ii]bn|[Bb]in)'
    initials = r'\p{Lu}\.(?:[\s-]?\p{Lu}\.)*'
    comma_author = r'(?:' + particle + r'\s+){0,2}' + surname + r',\s+(?:\p{Lu}[\p{Ll}\p{M}-]+\s+){0,2}' + initials
    space_initials = r'\s+(?:' + initials + r'|(?![IVX]\b|[IVXLCDM]{2,}\b)\p{Lu}{1,3}\b)'
    author_separator = r'(?:\s*[,;/]\s*(?:(?:&|\p{Ll}{1,3})\s+)?|\s*&\s*|\s+\p{Ll}{1,3}\s+)'
    entry_authors_pattern = re.compile(
        entry_start + r'(?:(?P<commas>' + comma_author + author_separator + r')*(?P<comma>' + comma_author + r')'
        r'|(?P<spaces>' + surname + space_initials + author_separator + r')*' + surname + r'\s+' + initials + r')'
    )
    comma_entry_pattern = re.compile(entry_start + comma_author)
    space_entry_pattern = re.compile(entry_start + r'(?P<name>' + surname + r')' + space_initials + r'\s*[,;]\s*(?!(?P=name)\s)' + surname + space_initials)
    entry_before_pattern = re.compile(r'(?r)[\p{Co}\n]')
    # the title after them, not the rest of a name (Hedges, S. Blair, Angela; Davidson, H. R. Ellis (1964); Quinn, J. F. Jr.;
    # Eldridge, J. David et al.)
    entry_title_pattern = re.compile(
        r'\s+(?:(?P<quote>["\'\p{Pi}]+)(?=\p{Lu})|\p{Lu}(?=\s)|(?![IVXLCDM]+\b)' + surname
        + r'+(?!\s*(?:\((?!\p{Lu})|[.;)"\p{Pi}]|et\s+al\b|,(?!\s+\p{Ll}))))(?P<colon>\s*:)?'
    )
    # a letter of a list (A. Paris B. London), the ones after a stop alone: not heat sinks—I. Boiling
    label_pattern = re.compile(r'(?<![\p{L}\p{M}\p{N}.])(\p{L})\.\s')
    label_alone_pattern = re.compile(r'(?:^|\p{Co}|\n|[^\p{L}\p{M}\p{N},\s—–-]\s)\s*(\p{L})\.\s')
    return (emoji_pattern, abbr_pattern, unicode_roman_pattern, acronym_pattern, pause_pattern, pause_repl,
            newline_pattern, switch_pattern, chars_remove_table, quote_norm_pattern, quote_comma_pattern,
            spaces_pattern, ok_pattern, hard_pattern, soft_pattern, letterdigit_pattern, specialchars_table,
            soft_hard_pattern, initial_before_pattern, word_after_pattern, one_letter_pattern, one_letter_after_pattern,
            lowercase_next_pattern, name_next_pattern, word_before_pattern, quote_next_pattern, author_before_pattern,
            name_list_pattern, label_pattern, label_alone_pattern, entry_authors_pattern, comma_entry_pattern, space_entry_pattern,
            entry_before_pattern, entry_title_pattern)

def normalize_text(text:str, lang:str, lang_iso1:str, tts_engine:str, known_words:set|None=None, known_abbrs:set|None=None, sentence_words:dict|None=None)->str:

    (emoji_pattern, abbr_pattern, unicode_roman_pattern, acronym_pattern, pause_pattern, pause_repl,
     newline_pattern, switch_pattern, chars_remove_table, quote_norm_pattern, quote_comma_pattern,
     spaces_pattern, ok_pattern, hard_pattern, soft_pattern, letterdigit_pattern,
     specialchars_table, soft_hard_pattern, initial_before_pattern, word_after_pattern, one_letter_pattern,
     one_letter_after_pattern, lowercase_next_pattern, name_next_pattern, word_before_pattern, quote_next_pattern,
     author_before_pattern, name_list_pattern, label_pattern, label_alone_pattern, entry_authors_pattern, comma_entry_pattern,
     space_entry_pattern, entry_before_pattern, entry_title_pattern) = _normalize_text_tables(lang)
    lowercase_words:set|None = None
    one_letter_words:set|None = None

    def _abbr(match:re.Match)->str:
        # an abbreviation of the book without a spoken word loses its period, or it is read as the end of a sentence
        if match.group(1).lower() not in known_abbrs or _ends_sentence(match):
            return match.group()
        return match.group(1)

    def _ends_sentence(match:re.Match)->bool:
        # a one letter word ending a sentence (Plan B. It worked, vitamin C. The, 12 degrés E. Il) keeps its period, an
        # initial (J. Smith, John F. Kennedy, J. K. Rowling) does not: after it the end of the text, an escaped SML tag
        # or a capitalized common word, one the text also writes all lowercase (it, the, il), never a name (Smith). A one
        # letter word too (vitamin C. A man, plan B. I go), for dotted letters only: vol. I of. An acronym or initials in
        # capitals (U.S. Army, E. B. White) ask for more, a word starting sentences: lives in the U.S. The war. So does a
        # letter after a name (Ulysses S. Grant), and any other wants no name after it (D. Juan, E. Main Street). A quote
        # NonTextFilter leaves apart ends the sentence after one letter ("plan B. " Then), not after more ("P. T. " Barnum)
        source = match.string
        is_dotted = match.re is acronym_pattern
        before = initial_before_pattern.search(source[max(0, match.start() - 16):match.start()])
        letters = (before.group(1) if before else '') + match.group().replace('.', '')
        is_acronym = before is not None or is_dotted and len(letters) > 1
        is_initials = is_acronym and not (is_dotted and letters.islower())
        after = (abbr_word_after_re if is_acronym else word_after_pattern).match(source, match.end())
        if after is None:
            return True
        first, rest = after.group(1), after.group(2)
        if unicodedata.category(first) == 'Co':
            return True
        if not first.isupper():
            return False
        if (is_dotted or is_initials) and _is_entry_title(match.group(), source, match.start(), match.end()):
            # A history of, not A & B, "A in quotes
            return bool(rest) or not source[after.start(1) - 1].isspace() or _is_one_letter_word(first, source, after.end(), False)
        if not rest:
            return is_dotted and _is_one_letter_word(first, source, after.end(), is_initials)
        word = (first + rest).lower()
        if not rest.islower():
            # a roman number (N. VI) or a word in capitals
            return not is_initials and word in _get_lowercase_words(source)
        words = _get_sentence_words(source)
        level = words.get(word, -1)
        is_common = word in _get_lowercase_words(source)
        if not (is_dotted or is_initials):
            # an abbreviation, not before a name (Sen. John, bezw. Fehlen), or a word only looking like one (leitet. Groß)
            return is_common and (level > 0 or (match.group().islower() and match.group() not in words))
        if level == 3:
            return True
        if is_acronym and not is_initials:
            # 6 p.m. Tickets
            return is_common
        if is_common and quote_next_pattern.match(source, match.end()):
            return True
        if is_common and not is_initials:
            # the name before is complete: Provine, William B. Genetics; Allison, G. Journal; Skegg K, Doll R. Minor
            author = author_before_pattern.search(source, max(0, match.start() - 64), match.start())
            if author is not None and (author.group(3) or author.group(1).lower() not in words) and (
                level >= 0 or (author.group(1) and not author.group(2) and not name_list_pattern.match(source, after.end()))
            ):
                return True
        is_lowercase_next = lowercase_next_pattern.match(source, after.end()) is not None
        is_going_on = level == 2 and is_lowercase_next
        if is_initials or not (is_common or is_going_on):
            return is_going_on
        letter = match.group()
        before = word_before_pattern.search(source, max(0, match.start() - 32), match.start())
        is_word = _is_label(letter[0], source, match.start(), match.end(), letter.islower() or (before is None and letter not in words))
        if before is not None and before.group(1).isnumeric():
            # w 1997 r. Ojciec, 5770 K. Quyosh, not 124 E. Second Street
            is_word = is_word or letter.islower() or is_lowercase_next
        elif (before is not None and before.group(2)) or source[max(0, match.start() - 1):match.start()] == '°':
            # Jell-O. Stir, 180 °C. Line
            is_word = True
        elif before is not None and f'{before.group(1)} {letter[0]}'.lower() in words:
            # Well A. Neither, types B and C. Type A, not Leopolda I. Belgického
            is_word = is_word or level >= 0 or (letter not in words and before.group(1).islower())
        if is_word:
            return True
        if letter in words or level < 0:
            return is_going_on
        if before is not None and before.group(1)[0].isupper() and before.group(1).lower() not in words and letter != 'I.':
            # Ulysses S. Grant, not World War I. The
            return level > 0 and is_lowercase_next
        # a label (A. Yes) asks for less than a letter inside a sentence (on E. Main Street)
        return level > (0 if before is None else 1) or name_next_pattern.match(source, after.end()) is None

    def _is_entry_title(letter:str, source:str, start:int, end:int)->bool:
        # the title of a bibliography entry, right after its authors (Rotter, J. B. Social Learning). A word starting sentences
        # (However, the) is no surname without another entry close to it: not However, John F. Kennedy. One author without a
        # comma asks for one written the same way or for one on each side: Dall W. H. Descriptions, not John C. White
        title = entry_title_pattern.match(source, end)
        if title is None:
            return False
        before = entry_before_pattern.search(source, max(0, start - 1500), start)
        begin = before.start() if before is not None else 0
        authors = entry_authors_pattern.fullmatch(source, begin, end)
        if authors is None:
            return False
        is_comma = authors.group('comma') is not None
        if authors.group('commas') or (is_comma and title.group('quote')) or (authors.group('spaces') and re.search('[,;&]', source[begin:start])):
            return True
        words = _get_sentence_words(source)
        entries = [
            [p.search(source, i, j) is not None for i, j in ((max(0, begin - 1500), begin), (end, end + 1500))]
            for p in (comma_entry_pattern, space_entry_pattern)
        ]
        if is_comma:
            name, _, first_names = authors.group('comma').rpartition(',')
            if first_names.strip() == letter and letter in words:
                # Socially, M. Rouher
                return all(entries[0])
            name = name.split()[-1]
            return any(entries[0]) or (
                name.lower() not in words and re.search(r'(?:^|[\p{Co}\n.!?])\s*' + name + r',\s+\p{Ll}', source) is None
            )
        return any(entries[1]) or (all(entries[0]) and not title.group('colon'))

    def _is_label(letter:str, source:str, start:int, end:int, is_alone:bool)->bool:
        # next to the letter before it or after it in the alphabet, or to both when it follows a word or they are far
        pattern = label_alone_pattern if is_alone else label_pattern
        for reach, needed in ((300, 1), (3000, 2)) if is_alone else ((300, 2),):
            previous = pattern.findall(source, max(0, start - reach), start)[-1:]
            following = pattern.search(source, end, end + reach)
            following = [following.group(1)] if following is not None else []
            if (previous == [chr(ord(letter) - 1)]) + (following == [chr(ord(letter) + 1)]) >= needed:
                return True
        return False

    def _get_lowercase_words(source:str)->set:
        nonlocal lowercase_words
        if lowercase_words is None:
            lowercase_words = {w for w in re.findall(r'[\p{L}\p{M}]+', source) if w.islower()}
        return lowercase_words

    def _get_sentence_words(source:str)->dict:
        # the ones of the book, or of the text alone without them
        nonlocal sentence_words
        if sentence_words is None:
            sentence_words = get_sentence_words(source)
        return sentence_words

    def _is_one_letter_word(letter:str, source:str, end:int, is_initials:bool)->bool:
        # a capital letter starting a sentence as a word, not an initial (A. Smith) nor the one of a surname (N'Dour, Ó Riain)
        nonlocal one_letter_words
        after = one_letter_after_pattern.match(source, end)
        if after is None or letter == 'Ó':
            return False
        if letter in language_capital_words.get(lang, []) or after.group(2):
            return True
        if one_letter_words is None:
            one_letter_words = {w.replace('’', "'") for w in one_letter_pattern.findall(source)}
        if after.group(1):
            return after.group(3) is not None and f"{letter.lower()}'" in one_letter_words
        return _get_sentence_words(source).get(letter.lower()) == 3 if is_initials else letter.lower() in one_letter_words

    def _hard_run(match:re.Match)->str:
        # one hard punctuation for the run, ? ! … before the period: (wow!). -> wow! (the last one was kept: wow.)
        marks = [c for c in match.group() if not c.isspace()]
        return next((c for c in marks if c != '.'), marks[0]) + ' '

    def _dotted(match:re.Match)->str:
        letters = match.group().replace('.', '')
        # a single non latin initial (А. Пушкин) keeps its dot as before
        if len(letters) == 1 and not letters.isascii():
            return match.group()
        return ' '.join(letters.upper()) + ('.' if match.group().endswith('.') and _ends_sentence(match) else '')

    # Remove emojis
    text = emoji_pattern.sub('', text)
    if known_abbrs:
        text = abbr_pattern.sub(_abbr, text)
    # unicode roman numerals to letters the TTS can read
    text = unicode_roman_pattern.sub(lambda m: unicodedata.normalize('NFKC', m.group()), text)
    # dotted acronyms are always spelled
    text = acronym_pattern.sub(_dotted, text)
    # Replace ok by 'Okay' before the acronyms so OK is not spelled
    text = ok_pattern.sub('Okay', text)
    # spell all caps acronyms (CIA -> C I A), keep all caps words (SECRET, TOWER)
    text = acronym2letters(text, lang, known_words)
    # romanize foreign words
    if language_mapping[lang]['script'] == 'latin':
        text = foreign2latin(text, lang)
    # Replace multiple newlines with a [pause] 1.4sec, then single newlines with spaces
    text = pause_pattern.sub(pause_repl, text)
    text = newline_pattern.sub(' ', text)
    # Replace punctuations causing hallucinations
    text = switch_pattern.sub(lambda match: punctuation_switch.get(match.group(), match.group()), text)
    # remove unwanted chars
    text = text.translate(chars_remove_table)
    # replace double quotes by a comma if no punctuation precedes it
    text = quote_norm_pattern.sub('"', text)
    text = quote_comma_pattern.sub(', ', text)
    text = text.replace('"', '')
    # Replace multiple spaces with single space
    text = spaces_pattern.sub(' ', text)
    # the hard punctuation wins over a soft one against it (Bob,. -> Bob.), then reduce multiple consecutive ones
    text = soft_hard_pattern.sub('', text)
    text = hard_pattern.sub(_hard_run, text).strip()
    text = soft_pattern.sub(r'\2 ', text).strip()
    # Add a space between UTF-8 characters and numbers
    text = letterdigit_pattern.sub(' ', text)
    # Replace special chars with words
    text = text.translate(specialchars_table)
    text = ' '.join(text.split())
    return text

def block_hash(block: dict) -> str:
    return hashlib.sha1(
        '|'.join((
            (block.get('text') or '').strip(),
            block.get('voice') or '',
            block.get('tts_engine') or TTS_ENGINES['XTTS'],
            block.get('fine_tuned') or 'internal',
            json.dumps(block.get('sentences') or [], ensure_ascii=False),
        )).encode('utf-8')
    ).hexdigest()

def text_hash(text:str)->str:
    # text-only hash, whitespace-insensitive: used to align blocks between two parses of the source file.
    # block_hash() cannot be used here since a fresh parse has empty sentences and default voice/engine.
    return hashlib.sha1(' '.join((text or '').split()).encode('utf-8')).hexdigest()

def file_in_use(e:BaseException)->bool:
    # Windows' sharing violation (WinError 32) or lock violation (33): another program holds the file open
    return isinstance(e, PermissionError) and getattr(e, 'winerror', None) in (32, 33)

def remove_path(path:str, attempts:int=10, delay:float=0.5)->None:
    # a file or a folder tree, gone when this returns. On Windows a file another program holds open cannot be deleted
    # (WinError 32): an antivirus or Windows Search reading a sentence file e2a just wrote lets go within a second or
    # two, an audio player or Explorer's preview pane holds it until closed (crash report 37f7ed23c768f51c: a resumed
    # conversion resetting a block, 25.flac in use). Retried for about 5 s, a tree going on from where it stopped,
    # then the last error is raised for the caller to tell the user (file_in_use())
    for attempt in range(attempts):
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            elif os.path.lexists(path):
                os.unlink(path)
            return
        except PermissionError as e:
            if attempt == attempts - 1 or not file_in_use(e):
                raise
            time.sleep(delay)

def purge_block_audio(session:dict, block_id:str)->None:
    try:
        remove_path(os.path.join(session['chapters_dir'], f'{block_id}.{default_audio_proc_format}'))
        remove_path(os.path.join(session['sentences_dir'], block_id))
    except Exception as e:
        error = f'purge_block_audio() error: {e}'
        print(error)

def align_blocks(old_blocks:list, new_blocks:list, old_current:list, old_saved:list, ratio_min:float=0.6)->dict:
    # pure function: no session, no disk, no globals. unit testable with plain lists.
    # aligns a new parse of the source file against the previous parse so unchanged blocks
    # inherit their old id (and therefore keep their audio, which is keyed by id).
    # returns dict(merged_current, merged_saved, removed_ids, equal_ids, kept, changed, added).
    current_by_id = {b['id']: b for b in old_current if b.get('id')}
    saved_by_id = {b['id']: b for b in old_saved if b.get('id')}
    old_hashes = [text_hash(b.get('text', '')) for b in old_blocks]
    new_hashes = [text_hash(b.get('text', '')) for b in new_blocks]
    matcher = difflib.SequenceMatcher(None, old_hashes, new_hashes, autojunk=False)
    merged_current = []
    merged_saved = []
    matched_ids = set()
    equal_ids = set()
    n_kept = n_changed = n_added = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == 'equal':
            for k in range(j2 - j1):
                old_b = old_blocks[i1 + k]
                new_b = new_blocks[j1 + k]
                old_id = old_b['id']
                new_b['id'] = old_id
                matched_ids.add(old_id)
                equal_ids.add(old_id)
                cur_b = current_by_id.get(old_id)
                # the title comes from the source TOC, not from the user: the new parse wins (and fills blocks parsed before titles)
                block = copy.deepcopy(cur_b) if cur_b else copy.deepcopy(new_b)
                block['title'] = new_b.get('title')
                merged_current.append(block)
                sav_b = saved_by_id.get(old_id)
                if sav_b:
                    sav_block = copy.deepcopy(sav_b)
                    sav_block['title'] = new_b.get('title')
                    merged_saved.append(sav_block)
                n_kept += 1
        elif tag in ('replace', 'insert'):
            pairs = min(i2 - i1, j2 - j1) if tag == 'replace' else 0
            for k in range(j2 - j1):
                new_b = new_blocks[j1 + k]
                if k < pairs:
                    old_b = old_blocks[i1 + k]
                    ratio = difflib.SequenceMatcher(None, old_b.get('text', ''), new_b.get('text', ''), autojunk=False).ratio()
                    if ratio >= ratio_min:
                        # same block, edited: inherit id and per-block settings, force reconversion
                        old_id = old_b['id']
                        new_b['id'] = old_id
                        matched_ids.add(old_id)
                        cur_b = current_by_id.get(old_id)
                        block = copy.deepcopy(cur_b) if cur_b else copy.deepcopy(new_b)
                        block['id'] = old_id
                        block['text'] = new_b.get('text', '')
                        block['title'] = new_b.get('title')
                        block['sentences'] = []
                        merged_current.append(block)
                        sav_b = saved_by_id.get(old_id)
                        if sav_b:
                            sav_block = copy.deepcopy(sav_b)
                            sav_block['title'] = new_b.get('title')
                            merged_saved.append(sav_block)
                        n_changed += 1
                        continue
                merged_current.append(copy.deepcopy(new_b))
                n_added += 1
    removed_ids = [b['id'] for b in old_blocks if b.get('id') and b['id'] not in matched_ids]
    return dict(
        merged_current=merged_current,
        merged_saved=merged_saved,
        removed_ids=removed_ids,
        equal_ids=equal_ids,
        kept=n_kept,
        changed=n_changed,
        added=n_added,
    )

def remap_resume(old_current:list, merged_current:list, equal_ids:set, block_resume:int, sentence_resume:int)->tuple:
    # pure function: block_resume/sentence_resume are positional, so they must follow the block
    # they pointed at into the new order. if that block was edited or deleted, sentence_resume resets.
    if not old_current or not merged_current:
        return 0, 0
    new_index = {b['id']: i for i, b in enumerate(merged_current)}
    pos = min(block_resume, len(old_current) - 1)
    while pos >= 0:
        old_id = old_current[pos].get('id')
        if old_id in new_index:
            if pos == block_resume and old_id in equal_ids:
                return new_index[old_id], sentence_resume
            return new_index[old_id], 0
        pos -= 1
    return 0, 0

def realign_blocks(session_id:str, blocks_orig_old:dict)->bool:
    # thin i/o wrapper around align_blocks(): reads the session, purges the audio of deleted
    # blocks, remaps the resume pointer and persists. all decision logic lives in align_blocks().
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return False
        blocks_orig = session['blocks_orig']
        old_blocks = blocks_orig_old.get('blocks', [])
        new_blocks = blocks_orig.get('blocks', [])
        blocks_current = session['blocks_current']
        old_current = blocks_current.get('blocks', []) if blocks_current else []
        if not old_blocks or not new_blocks or not old_current:
            return False
        blocks_saved = session['blocks_saved']
        old_saved = blocks_saved.get('blocks', []) if blocks_saved else []
        result = align_blocks(old_blocks, new_blocks, old_current, old_saved)
        for removed_id in result['removed_ids']:
            purge_block_audio(session, removed_id)
        new_block_resume, new_sentence_resume = remap_resume(
            old_current, result['merged_current'], result['equal_ids'],
            blocks_current.get('block_resume', 0) or 0,
            blocks_current.get('sentence_resume', 0) or 0,
        )
        blocks_current['blocks'] = result['merged_current']
        blocks_current['block_resume'] = new_block_resume
        blocks_current['sentence_resume'] = new_sentence_resume
        session['blocks_current'] = blocks_current
        save_db_blocks(session_id)
        if blocks_saved:
            blocks_saved['blocks'] = result['merged_saved']
            session['blocks_saved'] = blocks_saved
            save_json_blocks(session_id, 'blocks_saved')
        session['blocks_orig'] = blocks_orig
        msg = legends['msg_source_changed'].format(kept=result['kept'], changed=result['changed'], added=result['added'], removed=len(result['removed_ids']))
        show_alert(session_id, {'type': 'info', 'msg': msg})
        return True
    except Exception as e:
        exception_alert(session_id, f'realign_blocks() error: {e}')
        return False

def generate_interludes(session_id:str)->None:
    generator = None
    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return
        # Music Interlude unchecked / no --enable_interlude: no thing to generate
        if not session.get('interlude_enabled', False):
            return
        interludes_dir = session.get('interludes_dir')
        if not interludes_dir:
            return
        from lib.classes.interlude_generator import InterludeGenerator
        os.makedirs(interludes_dir, exist_ok=True)
        blocks = session['blocks_current']['blocks']
        # same chapter selection and global positions as combine_audio_chapters(), so the interlude file names always match
        positions = [x for x, b in enumerate(blocks) if is_block_spoken(b)]
        if not positions:
            return
        progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
        # terminal bars always (Loading weights: terminal in headless mode only), progress_bar too in GUI mode
        generator = InterludeGenerator(
            session['device'],
            2 if session['output_channel'] == 'stereo' else 1,
            progress_bar if session['is_gui_process'] else None,
            session['script_mode'],
            session['interlude_model'],
            session_id
        )
        msg = f"Generating {len(positions) + 1} interludes via {interlude_music_models[generator.music_model]}..."
        show_alert(session_id, {'type': 'info', 'msg': msg})
        # book genre: detected once from the metadata and the opening pages, then kept in book_genre.json so every
        # run of this book uses the same one. Set "genre" there to one of the "available" values to force another
        genre_file = os.path.join(interludes_dir, 'book_genre.json')
        try:
            with open(genre_file, 'r', encoding='utf-8') as f:
                stored_genre = json.load(f).get('genre')
                if stored_genre in generator.genre_styles or stored_genre == 'neutral':
                    generator.genre = stored_genre
        except (OSError, ValueError):
            pass
        genre_saved = generator.genre is not None
        # genre excerpts: the metadata (title, subject, description) counts double; then the middle three fifths of the book,
        # since its first and last fifth hold the title page, copyright, contents, dedication, acknowledgements or appendices.
        # That middle is read as one continuous text so short chapters count too (poetry, picture books, books split into
        # many small parts): 8 windows of about 1200 characters, evenly spread and cut on whole words; a short book is
        # simply covered by consecutive windows
        # language guard: the classifier only understands the languages it was pretrained on. The chapter text is in the
        # translation's language when translation is on, the metadata always stays in the book's own language
        text_language = session['translate'] if session.get('translate_enabled') and session.get('translate') else session['language']
        text_iso1 = session.get('translate_iso1') if session.get('translate_enabled') and session.get('translate') else session.get('language_iso1')
        text_supported = text_iso1 in generator.classifier_languages
        meta_supported = session.get('language_iso1') in generator.classifier_languages
        if not text_supported:
            msg = legends['msg_interludes_unknown_lang'].format(lang=text_language, suffix='' if generator.genre or meta_supported else legends['msg_interludes_neutral_genre'])
            print(msg)
        metadata = session.get('metadata') or {}
        meta_text = ' '.join(re.sub(r'<[^>]+>', ' ', '. '.join(str(metadata.get(k)) for k in ('title', 'subject', 'description') if metadata.get(k))).split())
        book_text = [(meta_text, 2.0)] if meta_text and meta_supported else []
        middle = positions[len(positions) // 5:len(positions) - len(positions) // 5] or positions
        stream = ' '.join(' '.join(blocks[x]['text'].split()) for x in middle)
        span = 1200
        for i in range(8 if text_supported else 0):
            start = i * span if len(stream) <= span * 8 else max(0, int(len(stream) * (i + 0.5) / 8) - span // 2)
            if start >= len(stream):
                break
            excerpt = stream[start:start + span]
            if start > 0:
                excerpt = excerpt.split(' ', 1)[-1]
            if start + span < len(stream):
                excerpt = excerpt.rsplit(' ', 1)[0]
            if excerpt.strip():
                book_text.append((excerpt, 1.0))
        total_interludes = len(positions) + 1
        # Intro interlude: always before the first voice
        first_x = positions[0]
        intro_fname = f'intro-{first_x}.{default_audio_proc_format}'
        intro_fpath = os.path.join(interludes_dir, intro_fname)
        if not os.path.exists(intro_fpath):
            if session['cancellation_requested']:
                return
            text_next = blocks[first_x]['text'][:500]
            prompt = generator.generate_prompt(text_next, book_text, text_supported)
            if not genre_saved and generator.genre:
                with open(genre_file, 'w', encoding='utf-8') as f:
                    json.dump({
                        'genre': generator.genre,
                        'scores': generator.genre_scores,
                        'available': list(generator.genre_styles.keys()) + ['neutral']
                    }, f, ensure_ascii=False, indent=1)
                genre_saved = True
            duration = random.randint(*interlude_duration_range)
            generator.generate_interlude(
                prompt,
                intro_fpath,
                duration=duration,
                samplerate=default_audio_proc_samplerate,
                desc=f'Interlude 1/{total_interludes}',
                is_cancelled=lambda: session['cancellation_requested']
            )
        for n, x in enumerate(positions):
            if session['cancellation_requested']:
                return
            fname = f'{x}-{x + 1}.{default_audio_proc_format}'
            fpath = os.path.join(interludes_dir, fname)
            if not os.path.exists(fpath):
                text_prev = blocks[x]['text'][-500:]
                # the last chapter always gets one too: it closes the audiobook
                text_next = blocks[positions[n + 1]]['text'][:500] if n + 1 < len(positions) else ''
                prompt = generator.generate_prompt(f'{text_prev} {text_next}'.strip(), book_text, text_supported)
                if not genre_saved and generator.genre:
                    with open(genre_file, 'w', encoding='utf-8') as f:
                        json.dump({
                            'genre': generator.genre,
                            'scores': generator.genre_scores,
                            'available': list(generator.genre_styles.keys()) + ['neutral']
                        }, f, ensure_ascii=False, indent=1)
                    genre_saved = True
                duration = random.randint(*interlude_duration_range)
                generator.generate_interlude(
                    prompt,
                    fpath,
                    duration=duration,
                    samplerate=default_audio_proc_samplerate,
                    desc=f'Interlude {n + 2}/{total_interludes}',
                    is_cancelled=lambda: session['cancellation_requested']
                )
    except Exception as e:
        error = f'generate_interludes() error: {e}'
        exception_alert(session_id, error)
    finally:
        if generator is not None:
            # MusicGen and the classifier live in e2a's process, Magenta RealTime 3 in its worker: release them before the final merge
            generator.unload()
            generator = None
            gc.collect()
            if sys.platform == 'linux':
                try:
                    import ctypes
                    ctypes.CDLL('libc.so.6').malloc_trim(0)
                except Exception:
                    pass
            try:
                import torch
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
                    torch.cuda.ipc_collect()
            except Exception:
                pass

def convert_chapters2audio(session_id:str)->bool:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)

    def _reset_chapter_file(block_id:str)->None:
        remove_path(os.path.join(session['chapters_dir'], f'{block_id}.{default_audio_proc_format}'))
        remove_path(os.path.join(session['sentences_dir'], block_id))

    def _check_block_sentences(block_id:str, sentences:list)->set:
        block_dir = os.path.join(session['sentences_dir'], block_id)
        missing = set()
        for j in valid_idx:
            is_sml = bool(SML_TAG_PATTERN.fullmatch(sentences[j]))
            if (not is_sml) or (j == last_idx):
                sentence_file = os.path.join(block_dir, f'{j}.{default_audio_proc_format}')
                if not os.path.exists(sentence_file):
                    missing.add(j)
        return missing

    def _count_sentences(sentences:list)->int:
        return sum(1 for s in sentences if any(c.isalnum() for c in s.strip()))

    session = context.get_session(session_id)
    if not (session and session.get('id', False)):
        return False
    tts_manager = None
    conversion = False
    try:
        if session['cancellation_requested']:
            return False
        if progress_bar is not None:
            msg = legends['msg_preparing_conversion']
            progress_bar(0.0, desc=msg)
        print(f'*********** Session: {session_id} **************\n{session_info}')
        # each conversion tells again that the voice cloning on top of a built-in voice engine makes it longer
        session['vc_alert'] = False
        # the voices first, before the TTS engine loads: the session voice and the blocks' in the XTTS language
        # (translate_voice()), its XTTS gone from memory by then. convert_ebook() did the session voice, this one catches
        # the voices picked in the blocks editor since and the blocks of a resumed conversion still in english
        error = translate_session_voice(session_id)
        if error is None:
            error = translate_block_voices(session_id)
        if error is not None:
            show_alert(session_id, {'type': 'warning', 'msg': error})
            return False
        try:
            tts_manager = TTSManager(session)
        except Exception as e:
            # engine could not start (unsupported hardware, venv install, missing files...):
            # traceback to the console only, the reason goes up to finalize_audiobook() and
            # ends as one alert instead of an exception_alert() at every level
            traceback.print_exc()
            session['tts_init_error'] = re.sub(r'^(?:\w+\(\) error: )+', '', str(e))
            # disk full while loading the model, and TTSManager() could not make room by removing the unused models
            # (models_storage.models_reclaim()): an OSError ENOSPC anywhere in the chain, its text when it comes back from
            # a worker process, or for a worker that only reports its exit code, the models drive left nearly full
            if disk_full(e, models_dir):
                session['tts_init_error'] = legends['error_disk_full_models'].format(dir=models_dir)
            # out of memory while loading the model, in e2a or in a worker process (its error text comes back). On a Jetson
            # the GPU allocates from the RAM the CPU uses too (NvMap), so the advice is not the same
            elif out_of_memory(session['tts_init_error']):
                if session['device'] == devices['JETSON']['proc']:
                    legend = 'error_out_of_memory_jetson'
                elif session['device'] == devices['CPU']['proc']:
                    legend = 'error_out_of_memory_cpu'
                else:
                    legend = 'error_out_of_memory_gpu'
                session['tts_init_error'] = legends[legend].format(engine=session['tts_engine'], device=session['device'])
            else:
                # GPU fault while loading (illegal memory access...): this process can no longer use the GPU
                error = gpu_fault(e, session['device'])
                if error is not None:
                    session['tts_init_error'] = error
            return False
        blocks_current = session['blocks_current']
        blocks = blocks_current['blocks']
        # One TTS manager renders the whole book. A resumed book or the chapters
        # preview can still carry the previous engine and preset. Record the
        # actual settings before comparing hashes and saving the editor snapshot.
        settings = {'tts_engine': session['tts_engine'], 'fine_tuned': session['fine_tuned']}
        if any(item.get(key) != value for item in [blocks_current, *blocks] for key, value in settings.items()):
            blocks_current.update(settings)
            for block in blocks:
                block.update(settings)
            session['blocks_current'] = blocks_current
            save_db_blocks(session_id)
        block_resume = blocks_current['block_resume']
        sentence_resume = blocks_current['sentence_resume']
        blocks_saved = session['blocks_saved']
        prev_blocks_list = blocks_saved.get('blocks', [])
        prev_blocks = {b['id']: b for b in prev_blocks_list} if isinstance(prev_blocks_list, list) else prev_blocks_list
        if not any(b['keep'] and b['text'].strip() for b in blocks):
            show_alert(session_id, {'type': 'warning', 'msg': legends['msg_no_chapters_found']})
            return False
        total_sentences = sum(_count_sentences(b['sentences']) for b in blocks if b['keep'] and b['text'].strip())
        if total_sentences == 0:
            show_alert(session_id, {'type': 'warning', 'msg': legends['msg_no_sentences_found']})
            return False
        total_chapters = sum(1 for b in blocks if is_block_spoken(b))
        if not session['ebook']:
            return False
        ebook_name = Path(session['ebook']).name
        chapters_dir = session['chapters_dir']
        sentences_dir = session['sentences_dir']
        global_sent = 0
        ch_num = 0
        last_save_time = time.monotonic()
        baseline_initialized = False
        msg = legends['msg_conversion_totals'].format(name=session['filename_noext'], blocks=total_chapters, blocks_word=legends['word_block'] if total_chapters <= 1 else legends['word_blocks'], sentences=total_sentences, sentences_word=legends['word_sentence'] if total_sentences <= 1 else legends['word_sentences'])
        show_alert(session_id, {'type': 'info', 'msg': msg})
        with tqdm(total=total_sentences, desc='0.00%', bar_format='{desc}: {n_fmt}/{total_fmt} ', unit='step', initial=0) as t:
            for x, block in enumerate(blocks):
                if not is_block_spoken(block):
                    continue
                if session['cancellation_requested']:
                    return False
                ch_num += 1
                block_id = get_sanitized(str(block['id']))
                sentences = block['sentences']
                block_len = len(sentences)
                valid_idx = {i for i,s in enumerate(sentences) if any(c.isalnum() for c in s.strip())}
                last_idx = block_len - 1
                sent_start = global_sent
                current_hash = block_hash(block)
                block_ref = prev_blocks.get(block_id)
                hash_ref = block_hash(block_ref) if block_ref else None
                block_changed = block_ref is not None and hash_ref != current_hash
                missing_sentences = set()
                start_sentence = 0
                chapter_audio_file = os.path.join(chapters_dir, f'{block_id}.{default_audio_proc_format}')
                block_dir = os.path.join(sentences_dir, block_id)
                if x < block_resume and not block_changed:
                    if not os.path.exists(chapter_audio_file):
                        show_alert(session_id, {'type': 'warning', 'msg': legends['msg_block_audio_missing'].format(block=x)})
                        _reset_chapter_file(block_id)
                    else:
                        missing_sentences = _check_block_sentences(block_id, sentences)
                        if not missing_sentences:
                            print(f'Chapter {ch_num} (block {x}) — has all sentences')
                            cnt = len(valid_idx)
                            global_sent += cnt
                            t.update(cnt)
                            continue
                        show_alert(session_id, {'type': 'warning', 'msg': legends['msg_block_missing_files'].format(block=x, count=len(missing_sentences))})
                        _reset_chapter_file(block_id)
                elif block_changed and x <= block_resume:
                    show_alert(session_id, {'type': 'info', 'msg': legends['msg_chapter_changed'].format(chapter=ch_num, block=x)})
                    _reset_chapter_file(block_id)
                elif x == block_resume and not block_changed:
                    if sentence_resume == 0:
                        remove_path(block_dir)
                    start_sentence = sentence_resume
                show_alert(session_id, {'type': 'info', 'msg': legends['msg_chapter_containing'].format(chapter=ch_num, block=x, count=block_len)})
                os.makedirs(block_dir, exist_ok=True)
                blocks_current['block_resume'] = x
                blocks_current['sentence_resume'] = start_sentence
                session['blocks_current'] = blocks_current
                save_db_stamp(session_id)
                converted = False
                block_voice = block.get('voice') or session.get('voice')
                for j in range(block_len):
                    if session['cancellation_requested']:
                        msg = legends['msg_conversion_cancelled']
                        return False
                    sentence = sentences[j].strip()
                    if j in valid_idx:
                        if j >= start_sentence or j in missing_sentences:
                            if j == start_sentence and start_sentence > 0:
                                show_alert(session_id, {'type': 'info', 'msg': legends['msg_resuming_from'].format(sentence=global_sent)})
                            sentence_file = os.path.join(block_dir, f'{j}.{default_audio_proc_format}')
                            run, error = tts_manager.convert_sentence2audio(sentence_file, sentence, block_voice=block_voice)
                            if not run:
                                show_alert(session_id, {'type': 'warning', 'msg': error})
                                return False
                            converted = True
                            blocks_current['sentence_resume'] = j
                            now = time.monotonic()
                            if not baseline_initialized:
                                session['blocks_current'] = blocks_current
                                session['blocks_saved'] = copy.deepcopy(blocks_current)
                                save_json_blocks(session_id, 'blocks_saved')
                                baseline_initialized = True
                            elif now - last_save_time >= 5:
                                session['blocks_current'] = blocks_current
                                save_db_stamp(session_id)
                                last_save_time = now
                        global_sent += 1
                        total_progress = (t.n + 1) / total_sentences
                        print(f' : {sentence}')
                        t.set_description(f'{total_progress * 100:.2f}%')
                        t.update(1)
                        if session['is_gui_process']:
                            progress_bar(progress=total_progress, desc=f'{ebook_name} - {sentence}')
                sent_end = global_sent - 1
                show_alert(session_id, {'type': 'info', 'msg': legends['msg_end_of_chapter'].format(chapter=ch_num, block=x)})
                if converted or block_changed or missing_sentences:
                    show_alert(session_id, {'type': 'info', 'msg': legends['msg_combining_chapter'].format(chapter=ch_num, block=x, start=sent_start, end=sent_end)})
                    session['blocks_current'] = blocks_current
                    save_db_stamp(session_id)
                    last_save_time = time.monotonic()
                    if not combine_audio_sentences(session_id, chapter_audio_file, block_id, block_len):
                        show_alert(session_id, {'type': 'warning', 'msg': 'combine_audio_sentences() failed!'})
                        return False
            #blocks_current['block_resume'] = 0
            #blocks_current['sentence_resume'] = 0
            session['blocks_current'] = blocks_current
            save_db_stamp(session_id)
            session['blocks_saved'] = copy.deepcopy(blocks_current)
            save_json_blocks(session_id, 'blocks_saved')
            conversion = True
            return True
    except Exception as e:
        if file_in_use(e):
            # another program kept a file of this conversion open past remove_path()'s retries: the user's to close,
            # not a bug. The conversion resumes from here once it is
            session['status'] = status_tags['READY']
            error = legends['error_file_in_use'].format(file=e.filename)
            show_alert(session_id, {'type': 'error', 'msg': error})
            return False
        DependencyError(e)
        exception_alert(session_id, f'convert_chapters2audio() error: {e}')
        return False
    finally:
        # every exit that is not a completed conversion drops the engine and evicts
        # its models: there are ten early `return False` paths in here, so a finally
        # is the only way to cover them all.
        if not conversion:
            unload_tts_manager(tts_manager)

def combine_audio_sentences(session_id:str, file:str, block_id:str, sentence_count:int)->bool:
    try:
        session = context.get_session(session_id)
        if not session or not session.get('id', False):
            error = legends['error_session_expired']
            print(error)
            return False
        if sentence_count == 0:
            error = legends['error_no_sentences_to_combine'].format(block=block_id)
            print(error)
            return False
        # an edit session restored from a preset (or a tab reload after the ebook was switched) can reach here
        # with sentences_dir still None: reset_ebook_session() clears it, presets are saved without the ebook keys.
        # Without a sentences dir there is nothing to concat: fail as a plain message, not a TypeError in pathlib
        if not session.get('sentences_dir'):
            error = legends['error_edit_context_lost']
            print(error)
            return False
        block_dir = Path(session['sentences_dir']) / block_id
        ext = default_audio_proc_format
        selected_files = []
        missing = []
        for i in range(sentence_count):
            path = block_dir / f'{i}.{ext}'
            if path.is_file():
                selected_files.append(path)
            else:
                missing.append(i)
        if missing:
            error = legends['error_missing_sentence_files'].format(block=block_id, missing=missing)
            print(error)
            return False
        concat_dir = session['process_dir']
        concat_list = os.path.join(concat_dir, 'concat_list_sentences.txt')
        with open(concat_list, 'w') as f:
            for path in selected_files:
                if session['cancellation_requested']:
                    return False
                f.write(f"file '{path.as_posix()}'\n")
        result = assemble_audio_chunks(concat_list, file, session['is_gui_process'])
        if not result:
            error = 'combine_audio_sentences() FFmpeg concat failed.'
            print(error)
            return False
        msg = legends['msg_combined_block_saved'].format(file=file)
        print(msg)
        return True
    except Exception as e:
        DependencyError(e)
        return False

def existing_part_indices(session:dict, chapter_positions:list[int])->list[list[int]]:
    # The editor changes sentence durations, but the existing VTT chapter markers
    # identify the blocks in each part independently of the dashboard's split limit.
    directory = Path(session['audiobooks_dir'])
    stem = Path(session['final_name']).stem
    pattern = re.compile(rf'{re.escape(stem)}_part(\d+)\.{re.escape(session["output_format"])}')
    parts = sorted((int(m[1]), path) for path in directory.iterdir() if (m := pattern.fullmatch(path.name)))
    indices = []
    offset = 0
    for number, (part, path) in enumerate(parts, 1):
        vtt = path.with_suffix('.vtt')
        if part != number or not vtt.is_file():
            return []
        text = vtt.read_text(encoding='utf-8-sig', errors='replace')
        positions = [int(idx) for idx in re.findall(r'(?m)^chapter (\d+)\s*\n[^\n]*-->', text)]
        end = offset + len(positions)
        if not positions or positions != chapter_positions[offset:end]:
            return []
        indices.append(list(range(offset, end)))
        offset = end
    return indices if offset == len(chapter_positions) else []

def combine_audio_chapters(session_id:str, preserve_parts:bool=False)->list[str]|None:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    
    def _on_progress(p:float, desc:str)->None:
        if is_gui_process:
            progress_bar(p / 100.0, desc=desc)

    def _generate_ffmpeg_metadata(part_chapters:list[tuple[str,str]], output_metadata_path:str, default_audio_proc_format:str, part_num:int=None, interlude_durations:dict=None, chapter_global_indices:list=None, initial_offset_ms:int=0)->str|bool:
        try:
            out_fmt = session['output_format']
            is_mp4_like = out_fmt in ['mp4', 'm4a', 'm4b', 'mov']
            is_vorbis = out_fmt in ['ogg', 'webm']
            is_mp3 = out_fmt == 'mp3'
            def tag(key):
                return key.upper() if is_vorbis else key
            ffmpeg_metadata = ';FFMETADATA1\n'
            if session['metadata'].get('title'):
                ffmpeg_metadata += f"{tag('title')}={session['metadata']['title']}\n"
            if session['metadata'].get('creator'):
                ffmpeg_metadata += f"{tag('artist')}={session['metadata']['creator']}\n"
            if session['metadata'].get('language'):
                ffmpeg_metadata += f"{tag('language')}={session['metadata']['language']}\n"
            if session['metadata'].get('description'):
                ffmpeg_metadata += f"{tag('description')}={session['metadata']['description']}\n"
            if session['metadata'].get('publisher') and (is_mp4_like or is_mp3):
                ffmpeg_metadata += f"{tag('publisher')}={session['metadata']['publisher']}\n"
            # "date" for every format: it becomes TDRC in mp3 (a "year" key ends up in TXXX:year) and the date tag
            # Audiobookshelf and most players read in mp4/m4b. No year in the book: no tag, rather than the current one
            year = get_publication_year(session['metadata'].get('date'))
            if year:
                ffmpeg_metadata += f"{tag('date')}={year}\n"
            if session['metadata'].get('identifiers') and isinstance(session['metadata']['identifiers'], dict):
                if is_mp3 or is_mp4_like:
                    isbn = session['metadata']['identifiers'].get('isbn')
                    if isbn:
                        ffmpeg_metadata += f"{tag('isbn')}={isbn}\n"
                    asin = session['metadata']['identifiers'].get('mobi-asin')
                    if asin:
                        ffmpeg_metadata += f"{tag('asin')}={asin}\n"
            # series / series-part: the tag names Audiobookshelf and most audiobook players read
            if session['metadata'].get('series'):
                ffmpeg_metadata += f"{tag('series')}={session['metadata']['series']}\n"
                if session['metadata'].get('series_index'):
                    ffmpeg_metadata += f"{tag('series-part')}={session['metadata']['series_index']}\n"
            if interlude_durations is None:
                interlude_durations = {}
            if chapter_global_indices is None:
                chapter_global_indices = list(range(len(part_chapters)))
            start_time = initial_offset_ms
            cumulative_offset = 0
            total = len(part_chapters)
            progress_desc = f'Metadata Part {part_num}' if part_num is not None else 'Metadata'
            bar = None if is_gui_process else tqdm(total=total, desc=progress_desc, unit='ch', file=sys.stdout, dynamic_ncols=True, leave=True)
            for i, (filename, chapter_title) in enumerate(part_chapters):
                if session['cancellation_requested']:
                    if bar:
                        bar.close()
                    return False
                filepath = os.path.join(session['chapters_dir'], filename)
                duration_ms = int(get_audio_duration(filepath) * 1000)
                if duration_ms <= 0:
                    error = legends['error_audio_duration'].format(file=filepath)
                    print(error)
                    return False
                global_idx = chapter_global_indices[i]
                adjusted_start = start_time + cumulative_offset
                adjusted_end = adjusted_start + duration_ms
                clean_title = re.sub(r'(^#)|[=\\]|(-$)', lambda m: '\\' + (m.group(1) or m.group(0)), sanitize_meta_chapter_title(chapter_title))
                ffmpeg_metadata += '[CHAPTER]\nTIMEBASE=1/1000\n'
                ffmpeg_metadata += f'START={int(adjusted_start)}\nEND={int(adjusted_end)}\n'
                ffmpeg_metadata += f"{tag('title')}={clean_title}\n"
                start_time += duration_ms
                if global_idx in interlude_durations:
                    cumulative_offset += int(interlude_durations[global_idx] * 1000)
                    
                if is_gui_process:
                    _on_progress((((i + 1) / total) * 100.0), progress_desc)
                else:
                    bar.update(1)
            if bar:
                bar.close()
            with open(output_metadata_path, 'w', encoding='utf-8') as f:
                f.write(ffmpeg_metadata)
            return output_metadata_path
        except Exception as e:
            error = f'_generate_ffmpeg_metadata() Error: {e}'
            print(error)
            return False

    def _export_audio(combined_audio:str, metadata_file:str, final_file:str, block_indices:set=None, part_num:int=None, interlude_durations:dict=None, chapter_global_indices:list=None, initial_offset_ms:int=0)->bool:
        try:
            if session['cancellation_requested']:
                return False
            ffprobe_cmd = [
                shutil.which('ffprobe'), '-v', 'error', '-threads', '0', '-select_streams', 'a:0',
                '-show_entries', 'stream=codec_name,sample_rate,sample_fmt',
                '-of', 'default=nokey=1:noprint_wrappers=1', combined_audio
            ]
            probe = subprocess.run(ffprobe_cmd, capture_output=True, text=True, errors='replace')
            if probe.returncode != 0:
                error = f'ffprobe failed for {combined_audio}: {probe.stderr.strip()}'
                print(error)
                return False
            codec_info = probe.stdout.strip().splitlines()
            input_codec = codec_info[0] if len(codec_info) > 0 else None
            input_rate = codec_info[1] if len(codec_info) > 1 else None
            cmd = [shutil.which('ffmpeg'), '-hide_banner', '-nostats', '-hwaccel', 'auto', '-i', combined_audio]
            target_codec, target_rate = None, None
            if session['output_format'] == 'wav':
                target_codec = 'pcm_s16le'
                target_rate = '44100'
                cmd += ['-map', '0:a', '-ar', target_rate, '-sample_fmt', 's16']
            elif session['output_format'] == 'aac':
                target_codec = 'aac'
                target_rate = '44100'
                cmd += ['-c:a', 'aac', '-b:a', '192k', '-ar', target_rate, '-movflags', '+faststart']
            elif session['output_format'] == 'flac':
                target_codec = 'flac'
                target_rate = '44100'
                cmd += ['-c:a', 'flac', '-compression_level', '5', '-ar', target_rate]
            else:
                cmd += ['-f', 'ffmetadata', '-i', metadata_file, '-map', '0:a']
                if session['output_format'] in ['m4a', 'm4b', 'mp4', 'mov']:
                    target_codec = 'aac'
                    target_rate = '44100'
                    cmd += ['-c:a', 'aac', '-b:a', '192k', '-ar', target_rate, '-movflags', '+faststart+use_metadata_tags']
                elif session['output_format'] == 'mp3':
                    target_codec = 'mp3'
                    target_rate = '44100'
                    cmd += ['-c:a', 'libmp3lame', '-b:a', '192k', '-ar', target_rate]
                elif session['output_format'] == 'webm':
                    target_codec = 'opus'
                    target_rate = '48000'
                    cmd += ['-c:a', 'libopus', '-b:a', '192k', '-ar', target_rate]
                elif session['output_format'] == 'ogg':
                    target_codec = 'opus'
                    target_rate = '48000'
                    cmd += ['-c:a', 'libopus', '-compression_level', '0', '-b:a', '192k', '-ar', target_rate]
                cmd += ['-map_metadata', '1']
            if session['output_channel'] == 'stereo':
                cmd += ['-ac', '2']
            else:
                cmd += ['-ac', '1']
            if input_codec == target_codec and input_rate == target_rate:
                cmd = [
                    shutil.which('ffmpeg'), '-hide_banner', '-nostats', '-hwaccel', 'auto', '-thread_queue_size', '1024', '-i', combined_audio,
                    '-threads', '0', '-f', 'ffmetadata', '-i', metadata_file,
                    '-map', '0:a', '-map_metadata', '1', '-c', 'copy',
                    '-progress', 'pipe:2',
                    '-y', final_file
                ]
            else:
                cmd += [
                    '-filter_threads', '0',
                    '-filter_complex_threads', '0',
                    '-af', 'dynaudnorm=f=150:g=15,afftdn=nf=-70',
                    '-threads', '0',
                    '-progress', 'pipe:2',
                    '-y', final_file
                ]
            progress_desc = f'Export Part {part_num}' if part_num is not None else 'Export'
            proc_pipe = SubprocessPipe(cmd, is_gui_process=is_gui_process, total_duration=get_audio_duration(combined_audio), msg=legends['msg_export'], on_progress=lambda p: _on_progress(p, progress_desc))
            if not proc_pipe.result:
                error = legends['error_ffmpeg_export_failed'].format(file=final_file)
                print(error)
                return False
            if not (os.path.exists(final_file) and os.path.getsize(final_file) > 0):
                error = legends['error_file_corrupted'].format(name=Path(final_file).name)
                print(error)
                return False
            # a path only: a session kept from before get_cover() returned None holds True for no cover, which open()
            # took for file descriptor 1
            if isinstance(session['cover'], str) and os.path.exists(session['cover']):
                cover_path = session['cover']
                msg = legends['msg_adding_cover'].format(path=cover_path)
                print(msg)
                if session['output_format'] == 'webm':
                    msg = legends['msg_cover_skipped_webm']
                    print(msg)
                else:
                    with open(cover_path, 'rb') as f:
                        cover_data = f.read()
                    mime = 'image/png' if Path(cover_path).suffix.lower() == '.png' else 'image/jpeg'
                    width, height, depth = 0, 0, 24
                    try:
                        from PIL import Image
                        with Image.open(cover_path) as img:
                            width, height = img.size
                            depth = len(img.getbands()) * 8
                    except Exception:
                        pass
                    audio = None
                    if session['output_format'] == 'mp3':
                        from mutagen.mp3 import MP3
                        from mutagen.id3 import ID3, APIC, error as id3_error
                        audio = MP3(final_file, ID3=ID3)
                        try:
                            audio.add_tags()
                        except id3_error:
                            pass
                        audio.tags.delall('APIC')
                        audio.tags.add(APIC(encoding=3, mime=mime, type=3, desc='Cover', data=cover_data))
                    elif session['output_format'] in ['mp4', 'm4a', 'm4b', 'mov']:
                        from mutagen.mp4 import MP4, MP4Cover
                        img_fmt = MP4Cover.FORMAT_PNG if mime == 'image/png' else MP4Cover.FORMAT_JPEG
                        audio = MP4(final_file)
                        audio['covr'] = [MP4Cover(cover_data, imageformat=img_fmt)]
                    elif session['output_format'] in ['flac', 'ogg']:
                        from mutagen.flac import Picture
                        pic = Picture()
                        pic.type = 3
                        pic.mime = mime
                        pic.desc = 'Cover'
                        pic.width, pic.height, pic.depth = width, height, depth
                        pic.data = cover_data
                        if session['output_format'] == 'flac':
                            from mutagen.flac import FLAC
                            audio = FLAC(final_file)
                            audio.clear_pictures()
                            audio.add_picture(pic)
                        else:
                            from mutagen.oggopus import OggOpus
                            audio = OggOpus(final_file)
                            audio['metadata_block_picture'] = [base64.b64encode(pic.write()).decode('ascii')]
                    elif session['output_format'] == 'wav':
                        from mutagen.wave import WAVE
                        from mutagen.id3 import APIC
                        audio = WAVE(final_file)
                        if audio.tags is None:
                            audio.add_tags()
                        audio.tags.delall('APIC')
                        audio.tags.add(APIC(encoding=3, mime=mime, type=3, desc='Cover', data=cover_data))
                    elif session['output_format'] == 'aac':
                        from mutagen.id3 import ID3, APIC, ID3v1SaveOptions, ID3NoHeaderError
                        try:
                            tags = ID3(final_file)
                        except ID3NoHeaderError:
                            tags = ID3()
                        tags.delall('APIC')
                        tags.add(APIC(encoding=3, mime=mime, type=3, desc='Cover', data=cover_data))
                        tags.save(final_file, v1=ID3v1SaveOptions.REMOVE, v2_version=3)
                    if audio is not None:
                        audio.save()
            vtt_offsets = {}
            if chapter_global_indices:
                cumulative_ms = initial_offset_ms
                for idx in chapter_global_indices:
                    vtt_offsets[idx] = cumulative_ms / 1000.0
                    if interlude_durations and idx in interlude_durations:
                        cumulative_ms += int(interlude_durations[idx] * 1000)
            final_vtt = os.path.join(session['audiobooks_dir'], f'{Path(final_file).stem}.vtt')
            vtt_built, error = build_vtt_file(session, vtt_path=final_vtt, block_indices=block_indices, offsets=vtt_offsets)
            if not vtt_built:
                error = f'build_vtt_file() error: {error}'
                print(error)
                return False
            return True
        except Exception as e:
            error = legends['error_export_failed'].format(e=e)
            print(error)
            return False

    try:
        session = context.get_session(session_id)
        if not (session and session.get('id', False)):
            return None
        is_gui_process = session['is_gui_process']
        chapter_files = []
        chapter_titles = []
        chapter_positions = []
        for x, block in enumerate(session['blocks_current']['blocks']):
            if not (block['keep'] and block['text'].strip()):
                continue
            if not block.get('sentences'):
                error = legends['error_block_no_sentences'].format(block=x, id=block['id'])
                print(error)
                return None
            if not is_block_spoken(block):
                continue
            block_id = get_sanitized(str(block['id']))
            fname = f'{block_id}.{default_audio_proc_format}'
            fpath = os.path.join(session['chapters_dir'], fname)
            if not os.path.exists(fpath):
                error = legends['error_missing_chapter_audio'].format(block=x, id=block_id, path=fpath)
                print(error)
                return None
            chapter_files.append(fname)
            # the TOC title when the ebook has one for this block, else its first sentence (blocks parsed before TOC titles have none)
            chapter_titles.append(block.get('title') or block['sentences'][0])
            chapter_positions.append(x)
        if len(chapter_files) == 0:
            print('No block files exist!')
            return None
        chunks_size = 892
        total_duration = 0.0
        durations = []
        for i in range(0, len(chapter_files), chunks_size):
            filepaths = [
                os.path.join(session['chapters_dir'], f)
                for f in chapter_files[i:i + chunks_size]
            ]
            durations_dict = get_audiolist_duration(filepaths)
            for path in filepaths:
                dur = durations_dict.get(path, 0.0)
                durations.append(dur)
                total_duration += dur
        if len(durations) != len(chapter_files):
            error = legends['error_duration_mismatch'].format(durations=len(durations), files=len(chapter_files))
            print(error)
            return None
        # always the chapters' own interludes: the audiobook editor rebuild (⇄) runs this on a session that may still carry another book's interludes_dir.
        # Music Interlude unchecked / no --enable_interlude: none are mixed in, even if some were generated by an earlier run
        interludes_dir = os.path.join(session['chapters_dir'], 'interludes') if session.get('interlude_enabled', False) else None
        interlude_durations = {}
        exported_files = []
        concat_dir = session['process_dir']
        ffmpeg = shutil.which('ffmpeg')
        ffprobe = shutil.which('ffprobe')
        # parts: split by duration when output_split is on, otherwise a single part with every chapter
        part_chapter_indices = []
        if preserve_parts and session.get('output_split'):
            part_chapter_indices = existing_part_indices(session, chapter_positions)
        if not part_chapter_indices and session.get('output_split'):
            cur_indices = []
            cur_duration = 0
            max_part_duration = int(session['output_split_hours']) * 3600
            for idx, dur in enumerate(durations):
                if session['cancellation_requested']:
                    return None
                if cur_indices and (cur_duration + dur > max_part_duration):
                    part_chapter_indices.append(cur_indices)
                    cur_indices = []
                    cur_duration = 0
                cur_indices.append(idx)
                cur_duration += dur
            if cur_indices:
                part_chapter_indices.append(cur_indices)
        elif not part_chapter_indices:
            part_chapter_indices.append(list(range(len(chapter_files))))
        pad_width = len(str(len(part_chapter_indices)))
        is_multi_part = len(part_chapter_indices) > 1
        for part_idx, indices in enumerate(part_chapter_indices):
            part_num = part_idx + 1 if is_multi_part else None
            part_suffix = f'_part{part_idx + 1:0{pad_width}d}' if is_multi_part else ''
            merged_audio = Path(session['process_dir']) / f"{get_sanitized(session['metadata']['title'])}{part_suffix}.{default_audio_proc_format}"
            # two tracks mixed into one file in the output's channel layout: voice = chapters + silent gaps, music = faded interludes at their offsets.
            # each interlude fades in 5-10 s before the chapter's last sentence ends and fades out 4-6 s into the next chapter;
            # the part's last chapter gets the same fade in, then the interlude plays out and fades out at the very end.
            # the voice ducks the music through a sidechain compressor in the final merge
            mix_dir = os.path.join(concat_dir, f'interludes_mix{part_suffix}')
            shutil.rmtree(mix_dir, ignore_errors=True)
            os.makedirs(mix_dir, exist_ok=True)
            if not ffprobe:
                error = legends['error_ffmpeg_not_found']
                print(error)
                return None
            probe = subprocess.run([ffprobe, '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name,sample_rate,channels,sample_fmt,bits_per_raw_sample', '-of', 'default=noprint_wrappers=1', os.path.join(session['chapters_dir'], chapter_files[indices[0]])], capture_output=True, text=True, errors='replace')
            # key=value lines, as _export_audio() reads them: there is no syntax to break. Windows ffprobe (>= 7.1, its
            # stream_groups section) printed this query as JSON broken right after the stream object, and json.loads()
            # ended the conversion at its last step (crash report b654342ec5e8a047). A field left out, N/A or unreadable
            # keeps its default
            stream = {key.strip(): value.strip() for key, _, value in (line.partition('=') for line in probe.stdout.splitlines()) if value.strip() not in ('', 'N/A')}
            voice_rate = int(stream['sample_rate']) if stream.get('sample_rate', '').isdigit() else default_audio_proc_samplerate
            channels = stream.get('channels', '1')
            voice_layout = 'stereo' if channels.isdigit() and int(channels) > 1 else 'mono'
            out_layout = 'stereo' if session['output_channel'] == 'stereo' else 'mono'
            # silent gaps go through the same concat demuxer/decoder as the chapters, so they must share codec and bit depth exactly
            voice_codec = {'opus': 'libopus', 'vorbis': 'libvorbis'}.get(stream.get('codec_name', 'flac'), stream.get('codec_name', 'flac'))      
            sample_fmt = str(stream.get('sample_fmt') or 's16').rstrip('p') or 's16'
            voice_codec_args = ['-c:a', voice_codec, '-ar', str(voice_rate)]
            if voice_codec == 'flac' or voice_codec.startswith('pcm_'):
                voice_codec_args += ['-sample_fmt', sample_fmt]
                bits = str(stream.get('bits_per_raw_sample') or '')
                if bits.isdigit():
                    voice_codec_args += ['-bits_per_raw_sample', bits]
            # Respect the selected internal processing format: flac, wav or ogg.
            music_mix_ext = default_audio_proc_format
            music_codec = {'wav': 'pcm_s16le', 'ogg': 'libvorbis'}.get(
                default_audio_proc_format,
                default_audio_proc_format
            )
            music_mix_codec_args = ['-c:a', music_codec, '-ar', str(voice_rate)]
            if music_codec == 'flac' or music_codec.startswith('pcm_'):
                music_mix_codec_args += ['-sample_fmt', 's16']
            intro_path = None
            intro_delay_samples = 0
            intro_samples = 0
            first_global_idx = chapter_positions[indices[0]] if indices else None
            if interludes_dir and part_idx == 0 and indices:
                candidate_intro = Path(interludes_dir) / f'intro-{first_global_idx}.{default_audio_proc_format}'
                if candidate_intro.exists():
                    intro_path = candidate_intro
            voice_list = os.path.join(mix_dir, 'voice.txt')
            music_list = os.path.join(mix_dir, 'music.txt')
            voice_pos = 0
            music_pos = 0
            part_cues = []
            with open(voice_list, 'w') as fv, open(music_list, 'w') as fm:
                if intro_path is not None:
                    intro_len = get_audio_duration(str(intro_path))
                    if intro_len and intro_len > 0:
                        rnd_intro = random.Random(first_global_idx + 1000003)
                        intro_fade_in = rnd_intro.uniform(*interlude_fade_in_range)
                        intro_fade_out = rnd_intro.uniform(*interlude_fade_out_range)
                        intro_fade_in = max(0.1, min(intro_fade_in, intro_len))
                        intro_fade_out = max(0.1, min(intro_fade_out, max(0.1, intro_len - intro_fade_in)))
                        intro_samples = round(intro_len * voice_rate)
                        # Voice enters when the intro starts fading out.
                        intro_delay_samples = max(0, intro_samples - round(intro_fade_out * voice_rate))
                        # The voice track timeline starts after this delay.
                        voice_pos = intro_delay_samples
                        intro_music_path = Path(mix_dir) / f'intro_music.{music_mix_ext}'
                        intro_af = (
                            f'aresample={voice_rate},'
                            f'aformat=channel_layouts={out_layout},'
                            f'afade=t=in:st=0:d={intro_fade_in:.3f},'
                            f'afade=t=out:st={intro_len - intro_fade_out:.3f}:d={intro_fade_out:.3f},'
                            f'atrim=end_sample={intro_samples},'
                            f'apad=whole_len={intro_samples}'
                        )
                        subprocess.run(
                            [
                                ffmpeg, '-hide_banner', '-v', 'error',
                                '-i', str(intro_path),
                                '-af', intro_af,
                                *music_mix_codec_args,
                                '-y', str(intro_music_path)
                            ],
                            check=True
                        )
                        fm.write(f"file '{intro_music_path.as_posix()}'\n")
                        music_pos = intro_samples
                        # Optional subtitle cue for the intro.
                        if voice_rate > 0 and (intro_delay_samples / voice_rate) >= 0.5:
                            intro_cue_text = 'Intro'
                            try:
                                with open(Path(intro_path).with_suffix('.json'), 'r', encoding='utf-8') as f_intro:
                                    intro_cue_data = json.load(f_intro)
                                    intro_cue_text = str(intro_cue_data.get('prompt') or intro_cue_text)
                                    if intro_cue_data.get('label'):
                                        details = ' — '.join(
                                            str(intro_cue_data[k])
                                            for k in ('emotion', 'percussion', 'instruments')
                                            if intro_cue_data.get(k)
                                        ) or re.sub(r',\s*instrumental\s*$', '', intro_cue_text)
                                        intro_cue_text = f"{intro_cue_data['label']} — {details}" if details else str(intro_cue_data['label'])
                                    intro_cue_text = ' '.join(intro_cue_text.split())
                            except (OSError, ValueError):
                                pass
                            part_cues.append((0.0, intro_delay_samples / voice_rate, first_global_idx, f'♪ {intro_cue_text}'))
                for n, idx in enumerate(indices):
                    if session['cancellation_requested']:
                        return None
                    chapter_path = Path(session['chapters_dir']) / chapter_files[idx]
                    fv.write(f"file '{chapter_path.as_posix()}'\n")
                    chapter_start = voice_pos
                    voice_pos += round(durations[idx] * voice_rate)
                    global_idx = chapter_positions[idx]
                    interlude_path = Path(interludes_dir) / f'{global_idx}-{global_idx + 1}.{default_audio_proc_format}' if interludes_dir else None
                    if interlude_path is None or not interlude_path.exists():
                        continue
                    interlude_len = get_audio_duration(str(interlude_path))
                    if not interlude_len or interlude_len <= 0:
                        continue
                    # seeded per chapter so a re-run gives the same timeline
                    rnd = random.Random(global_idx)
                    fade_in = rnd.uniform(*interlude_fade_in_range)
                    fade_out = rnd.uniform(*interlude_fade_out_range)
                    # end of the last sentence = chapter end minus its trailing silence
                    window = min(20.0, durations[idx])
                    detect = subprocess.run([ffmpeg, '-hide_banner', '-nostats', '-sseof', f'-{window:.3f}', '-i', str(chapter_path), '-af', 'silencedetect=noise=-50dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True, errors='replace')
                    silence_starts = [float(v) for v in re.findall(r'silence_start: (-?[\d.]+)', detect.stderr)]
                    silence_ends = [float(v) for v in re.findall(r'silence_end: (-?[\d.]+)', detect.stderr)]
                    trailing = 0.0
                    if silence_starts and (len(silence_ends) < len(silence_starts) or silence_ends[-1] >= window - 0.05):
                        trailing = max(0.0, window - silence_starts[-1])
                    speech_end = max(0.0, durations[idx] - trailing)
                    fade_in = max(0.1, min(fade_in, speech_end))
                    fade_out = max(0.1, min(fade_out, interlude_len - fade_in))
                    interlude_samples = round(interlude_len * voice_rate)
                    is_last = n == len(indices) - 1
                    if is_last:
                        gap_samples = 0
                        music_start = chapter_start + round((speech_end - fade_in) * voice_rate)
                    else:
                        gap_samples = max(0, round((interlude_len - fade_in - fade_out - trailing) * voice_rate))
                        music_start = voice_pos + gap_samples + round(fade_out * voice_rate) - interlude_samples
                    floor = max(music_pos, chapter_start)
                    if music_start < floor:
                        # very short chapter: delay the next chapter so interludes never overlap each other
                        if not is_last:
                            gap_samples += floor - music_start
                        music_start = floor
                    chapter_end = voice_pos
                    if gap_samples > 0:
                        gap_path = os.path.join(mix_dir, f'gap_{n}.{default_audio_proc_format}')
                        subprocess.run([ffmpeg, '-hide_banner', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r={voice_rate}:cl={voice_layout}', '-af', f'atrim=end_sample={gap_samples}', *voice_codec_args, '-y', gap_path], check=True)
                        fv.write(f"file '{Path(gap_path).as_posix()}'\n")
                        voice_pos += gap_samples
                        interlude_durations[global_idx] = gap_samples / voice_rate
                    pad_samples = music_start - music_pos
                    if pad_samples > 0:
                        pad_path = os.path.join(mix_dir, f'pad_{n}.{music_mix_ext}')
                        subprocess.run(
                            [
                                ffmpeg, '-hide_banner', '-v', 'error',
                                '-f', 'lavfi',
                                '-i', f'anullsrc=r={voice_rate}:cl={out_layout}',
                                '-af', f'atrim=end_sample={pad_samples}',
                                *music_mix_codec_args,
                                '-y', pad_path
                            ],
                            check=True
                        )
                        fm.write(f"file '{Path(pad_path).as_posix()}'\n")
                    music_path = os.path.join(mix_dir, f'music_{n}.{music_mix_ext}')
                    music_af = (
                        f'aresample={voice_rate},'
                        f'aformat=channel_layouts={out_layout},'
                        f'afade=t=in:st=0:d={fade_in:.3f},'
                        f'afade=t=out:st={interlude_len - fade_out:.3f}:d={fade_out:.3f},'
                        f'atrim=end_sample={interlude_samples},'
                        f'apad=whole_len={interlude_samples}'
                    )
                    subprocess.run(
                        [
                            ffmpeg, '-hide_banner', '-v', 'error',
                            '-i', str(interlude_path),
                            '-af', music_af,
                            *music_mix_codec_args,
                            '-y', music_path
                        ],
                        check=True
                    )
                    fm.write(f"file '{Path(music_path).as_posix()}'\n")
                    music_pos = music_start + interlude_samples
                    # subtitle cue over the music-only stretch: chapter end -> next chapter start, or -> the end for the part's last one
                    cue_end = music_pos if is_last else voice_pos
                    if cue_end - chapter_end >= voice_rate // 2:
                        cue_text = 'Interlude'
                        try:
                            with open(interlude_path.with_suffix('.json'), 'r', encoding='utf-8') as f:
                                cue_data = json.load(f)
                                # chosen automatically: "mood · genre — emotion — percussion — instruments" (older sidecars without them
                                # the prompt minus its trailing "instrumental"); typed in the editor: the prompt itself
                                cue_text = str(cue_data.get('prompt') or cue_text)
                                if cue_data.get('label'):
                                    details = ' — '.join(str(cue_data[k]) for k in ('emotion', 'percussion', 'instruments') if cue_data.get(k)) or re.sub(r',\s*instrumental\s*$', '', cue_text)
                                    cue_text = f"{cue_data['label']} — {details}" if details else str(cue_data['label'])
                                cue_text = ' '.join(cue_text.split())
                        except (OSError, ValueError):
                            pass
                        part_cues.append((chapter_end / voice_rate, cue_end / voice_rate, global_idx, f'♪ {cue_text}'))
            # explicit pan keeps the voice level (a plain mono->stereo upmix drops it by 3 dB)
            voice_to_out = (
                'anull'
                if voice_layout == out_layout
                else 'pan=stereo|c0=c0|c1=c0'
                if out_layout == 'stereo'
                else 'pan=mono|c0=0.5*c0+0.5*c1'
            )
            target_samples = max(voice_pos, music_pos)
            voice_filters = []
            # Delay the voice track by the intro length so the first voice enters when the intro starts fading out.
            if intro_delay_samples > 0 and voice_rate > 0:
                intro_delay_ms = int(round(intro_delay_samples * 1000 / voice_rate))
                if voice_layout == 'mono':
                    delay_expr = str(intro_delay_ms)
                else:
                    delay_expr = f'{intro_delay_ms}|{intro_delay_ms}'
                voice_filters.append(f'adelay={delay_expr}')
            voice_filters.append(voice_to_out)
            if music_pos > 0 and target_samples > 0:
                voice_filters.append(f'apad=whole_len={target_samples}')
            voice_chain = '[0:a]' + ','.join(voice_filters)
            music_chain = f'[1:a]aformat=sample_rates={voice_rate}:channel_layouts={out_layout}'
            if music_pos > 0 and target_samples > 0:
                music_chain += f',apad=whole_len={target_samples}'
            cmd = [ffmpeg, '-hide_banner', '-nostats', '-safe', '0', '-f', 'concat', '-i', voice_list]
            if music_pos > 0:
                # voice ducking: a sidechain compressor driven by the voice lowers the music while the voice is heard and lets it fade
                # back in fast once the voice stops. mix caps the ducking at interlude_duck_db: out = music * (gain * mix + 1 - mix)
                duck_mix = 1 - 10 ** (interlude_duck_db / 20)
                cmd += [
                    '-safe', '0', '-f', 'concat', '-i', music_list,
                    '-filter_complex',
                    f'{voice_chain},asplit=2[v][sc];{music_chain}[m];'
                    f'[m][sc]sidechaincompress=threshold={interlude_duck_threshold}:ratio={interlude_duck_ratio}:attack={interlude_duck_attack}:release={interlude_duck_release}:mix={duck_mix:.4f}[md];'
                    f'[v][md]amix=inputs=2:duration=longest:normalize=0[out]'
                ]
            else:
                cmd += [
                    '-filter_complex',
                    f'{voice_chain}[out]'
                ]
            # default_audio_proc_format is a container name: only 'flac' is also an encoder name, 'wav'/'ogg' need theirs
            out_codec = {'wav': 'pcm_s16le', 'ogg': 'libvorbis'}.get(default_audio_proc_format, default_audio_proc_format)
            cmd += ['-map', '[out]', '-c:a', out_codec]
            if out_codec == 'flac':
                cmd += ['-sample_fmt', 's16']
            cmd += [
                '-map_metadata', '-1',
                '-threads', '0',
                '-progress', 'pipe:2',
                '-y', str(merged_audio)
            ]
            progress_desc = f'Assemble Part {part_num}' if part_num is not None else 'Assemble'
            total_duration = ((target_samples / float(voice_rate)) + 1.0) if voice_rate else 0.0
            proc_pipe = SubprocessPipe(
                cmd=cmd,
                is_gui_process=is_gui_process,
                total_duration=total_duration,
                msg=legends['msg_assemble'],
                on_progress=lambda p: _on_progress(p, progress_desc)
            )
            if not (proc_pipe.result and os.path.exists(merged_audio)):
                error = f'combine_audio_chapters() final merge failed for {merged_audio}'
                print(error)
                return None
            shutil.rmtree(mix_dir, ignore_errors=True)
            initial_offset_ms = int(round(intro_delay_samples * 1000 / voice_rate)) if (part_idx == 0 and voice_rate > 0) else 0
            metadata_file = Path(session['process_dir']) / f'metadata{part_suffix}.txt'
            part_chapters = [(chapter_files[i], chapter_titles[i]) for i in indices]
            part_global_indices = [chapter_positions[i] for i in indices]
            _generate_ffmpeg_metadata(
                part_chapters,
                str(metadata_file),
                default_audio_proc_format,
                part_num=part_num,
                interlude_durations=interlude_durations,
                chapter_global_indices=part_global_indices,
                initial_offset_ms=initial_offset_ms
            )
            final_file = os.path.join(
                session['audiobooks_dir'],
                f"{Path(session['final_name']).stem}{part_suffix}.{session['output_format']}"
                if is_multi_part else session['final_name']
            )
            block_indices = {chapter_positions[i] for i in indices} if is_multi_part else None
            if _export_audio(
                merged_audio,
                str(metadata_file),
                final_file,
                block_indices=block_indices,
                part_num=part_num,
                interlude_durations=interlude_durations,
                chapter_global_indices=part_global_indices,
                initial_offset_ms=initial_offset_ms
            ):
                exported_files.append(final_file)
                final_vtt = os.path.join(session['audiobooks_dir'], f'{Path(final_file).stem}.vtt')
                if part_cues and os.path.exists(final_vtt):
                    # interludes become subtitle cues too, with the WebVTT cue id "interlude <block index>": the player shows
                    # their prompt and the audiobook editor opens them like a sentence. Each one is kept between the sentence
                    # cues, never across one, since the player finds the current cue with a binary search
                    with open(final_vtt, 'r', encoding='utf-8') as f:
                        vtt_cues = [c.strip('\n') for c in f.read().split('\n\n') if '-->' in c]
                    spans = []
                    for c in vtt_cues:
                        start_ts, end_ts = [t.strip().split(' ')[0] for t in next(l for l in c.split('\n') if '-->' in l).split('-->')]
                        spans.append((sum(float(v) * 60 ** k for k, v in enumerate(reversed(start_ts.split(':')))), sum(float(v) * 60 ** k for k, v in enumerate(reversed(end_ts.split(':'))))))
                    entries = list(zip(spans, vtt_cues))
                    for cue_start, cue_end, global_idx, cue_text in part_cues:
                        cue_start = max([cue_start] + [e for s, e in spans if s <= cue_start])
                        cue_end = min([cue_end] + [s for s, e in spans if s >= cue_start])
                        if cue_end - cue_start >= 0.5:
                            entries.append(((cue_start, cue_end), f'interlude {global_idx}\n{format_timestamp(cue_start)} --> {format_timestamp(cue_end)}\n{cue_text}'))
                    entries.sort(key=lambda e: e[0][0])
                    with open(final_vtt, 'w', encoding='utf-8') as f:
                        f.write('WEBVTT\n\n' + '\n\n'.join(c for _, c in entries) + '\n')
        return exported_files if exported_files else None
    except Exception as e:
        DependencyError(e)
        return None

def assemble_audio_chunks(txt_file:str, out_file:str, is_gui_process:bool)->bool:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)

    def _on_progress(p:float)->None:
        if is_gui_process:
            progress_bar(p / 100.0, desc='Assemble')

    try:
        total_duration = 0.0
        filepaths = []
        try:
            with open(txt_file, 'r') as f:
                for line in f:
                    if line.strip().startswith('file'):
                        file_path = (
                            line.strip()
                            .split('file ')[1]
                            .strip()
                            .strip("'")
                            .strip('"')
                        )
                        if os.path.exists(file_path):
                            filepaths.append(file_path)
            durations = get_audiolist_duration(filepaths)
            total_duration = sum(durations.values())
        except Exception as e:
            error = f'assemble_audio_chunks() open file {txt_file} Error: {e}'
            print(error)
            return False
        ffmpeg = shutil.which('ffmpeg')
        if not ffmpeg:
            error = legends['error_ffmpeg_not_found']
            print(error)
            return False
        cmd = [
            ffmpeg,
            '-hide_banner',
            '-nostats',
            '-safe', '0',
            '-f', 'concat',
            '-i', txt_file,
            # default_audio_proc_format is a container name: only 'flac' is also an encoder name, 'wav'/'ogg' need theirs
            '-c:a', {'wav': 'pcm_s16le', 'ogg': 'libvorbis'}.get(default_audio_proc_format, default_audio_proc_format),
            '-map_metadata', '-1',
            '-threads', '0',
            '-progress', 'pipe:2',
            '-y', out_file
        ]
        proc_pipe = SubprocessPipe(
            cmd=cmd,
            is_gui_process=is_gui_process,
            total_duration=total_duration,
            msg=legends['msg_assemble'],
            on_progress=_on_progress
        )
        if proc_pipe.result and os.path.exists(out_file):
            msg = legends['msg_completed'].format(file=out_file)
            print(msg)
            return True
        else:
            error = legends['error_failed_proc_pipe'].format(file=out_file)
            print(error)
            return False
    except subprocess.CalledProcessError as e:
        DependencyError(e)
        return False
    except Exception as e:
        error = f'assemble_audio_chunks() Error: Failed to process {txt_file} → {out_file}: {e}'
        print(error)
        return False

def ellipsize_utf8_bytes(s:str, max_bytes:int, ellipsis:str='…')->str:
    s = '' if s is None else str(s)
    if max_bytes <= 0:
        return ''
    raw = s.encode('utf-8')
    e = ellipsis.encode('utf-8')
    if len(raw) <= max_bytes:
        return s
    if len(e) >= max_bytes:
        # return as many bytes of the ellipsis as fit
        return e[:max_bytes].decode('utf-8', errors='ignore')
    budget = max_bytes - len(e)
    out = bytearray()
    for ch in s:
        b = ch.encode('utf-8')
        if len(out) + len(b) > budget:
            break
        out.extend(b)
    return out.decode('utf-8') + ellipsis

def get_publication_year(date:str|None)->str|None:
    # dc:date is ISO 8601 and may be a year alone, a date or a date and time ("2023", "2023-04-18T04:00:00+00:00").
    # Calibre, which every input goes through, writes 0101-01-01 when the date is unknown
    m = re.match(r'\s*(\d{4})(?!\d)', str(date or ''))
    if not m:
        return None
    year = int(m.group(1))
    if year < 1000 or year > datetime.now().year + 1:
        return None
    return m.group(1)

def sanitize_meta_chapter_title(title:str, max_bytes:int=140)->str:
    # avoid None and embedded NULs which some muxers accidentally keep
    title = (title or '').replace('\x00', '')
    title = title.replace(sml_token('pause'), '')
    return ellipsize_utf8_bytes(title, max_bytes=max_bytes, ellipsis='…')

def strip_invalid_filename_characters(filename:str, max_bytes:int=200)->str:
    # Replicates gradio upload filename sanitization for headless mode.
    try:
        from gradio_client.utils import strip_invalid_filename_characters as gr_strip
        return gr_strip(filename, max_bytes)
    except ImportError:
        pass
    use_blocklist = True
    try:
        import gradio_client
        parts = gradio_client.__version__.split(".")
        use_blocklist = (int(parts[0]), int(parts[1])) > (1, 13)
    except Exception:
        pass
    name, ext = os.path.splitext(filename)
    if use_blocklist:
        # gradio_client > 1.13: remove only dangerous chars
        name = re.sub(r'[<>:"/\\|?*\x00-\x1f\x7f`$!{}]', "", name)
    else:
        # gradio_client 1.13.x: keep only alnum + "._-, "
        name = "".join(char for char in name if char.isalnum() or char in "._-, ")
    filename = name + ext
    while len(filename.encode()) > max_bytes and name:
        name = name[:-1]
        filename = name + ext
    return filename

def delete_proc_audio_files(dir:str, files:list)->None:
    base = Path(dir)
    for file in base.rglob(f'[0-9]*.{default_audio_proc_format}'):
        if file.stem.isdigit() and file in files:
            file.unlink()

def delete_folder(folder_path:str)->None:
    for name in os.listdir(folder_path):
        path = os.path.join(folder_path, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
        else:
            shutil.rmtree(path)

def delete_unused_tmp_dirs(session_id:str, output_dir:str, days:int)->None:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        dir_array = [
            tmp_dir,
            output_dir,
            os.path.join(models_dir, '__sessions'),
            os.path.join(voices_dir, '__sessions')
        ]
        current_user_dirs = {
            f'proc-{session_id}',
            f'web-{session_id}',
            f'cli-{session_id}',
            f'voice-{session_id}',
            f'model-{session_id}'
        }
        current_time = time.time()
        threshold_time = current_time - (days * 24 * 60 * 60)  # Convert days to seconds
        for dir_path in dir_array:
            if os.path.exists(dir_path) and os.path.isdir(dir_path):
                for dir in os.listdir(dir_path):
                    if dir in current_user_dirs:        
                        full_dir_path = os.path.join(dir_path, dir)
                        if os.path.isdir(full_dir_path):
                            try:
                                dir_mtime = os.path.getmtime(full_dir_path)
                                dir_ctime = os.path.getctime(full_dir_path)
                                if dir_mtime < threshold_time and dir_ctime < threshold_time:
                                    shutil.rmtree(full_dir_path, ignore_errors=True)
                                    msg = legends['msg_deleted_expired_session'].format(path=full_dir_path)
                                    print(msg)
                            except Exception as e:
                                error = legends['error_deleting'].format(path=full_dir_path, e=e)
                                print(error)
        # this session's voice scratch a crashed or killed VoiceExtractor run left behind, in its voices (every
        # language) and in its custom models (ref.wav extraction): an expired dir above went whole
        delete_stale_voice_scratch(os.path.join(voices_dir, '__sessions', f'voice-{session_id}'))
        delete_stale_voice_scratch(os.path.join(models_dir, '__sessions', f'model-{session_id}'))

def cuda_arch_error()->str|None:
    # the installed CUDA torch has kernels for this GPU: its own SASS (sm_XY runs on the same major, minor XY or above)
    # or PTX (compute_XY, compiled on the fly for XY and above). cu128+ builds stop at Turing (7.5), so an older GPU
    # with a recent driver (or a cu130 Docker image) failed at the first op with "no kernel image is available"
    try:
        import torch
        if getattr(torch.version, 'hip', None) or not torch.cuda.is_available():
            return None
        major, minor = torch.cuda.get_device_capability(0)
        arch_list = torch.cuda.get_arch_list()
        if not arch_list or cuda_archs_cover(arch_list, major * 10 + minor):
            return None
        return legends['error_cuda_arch_unsupported'].format(gpu=torch.cuda.get_device_name(0), cc=f'{major}.{minor}', torch=torch.__version__, archs=', '.join(arch_list))
    except Exception:
        return None

def get_platform_package_prefixes()->tuple:
    # the native server package names of this OS and architecture (zonos2 / zonos3 "packages"), as the engines pick them
    arm = platform.machine().lower() in (archs['AARCH64'], archs['ARM64'])
    if sys.platform == systems['LINUX']:
        return ('linux-aarch64', 'jetson') if arm else ('linux-x64',)
    if sys.platform == systems['WINDOWS']:
        return ('windows-x64',)
    if sys.platform == systems['MACOS']:
        return ('macos-arm64',) if arm else ('macos-x86_64',)
    return ()

def get_compatible_tts_engines(language:str)->list[str]:
    # the engines speaking language that this machine can run: one with native server packages (zonos2, zonos3) needs
    # one of them on for this OS and architecture, else it is not offered
    prefixes = get_platform_package_prefixes()
    return [
        engine
        for engine, cfg in default_engine_settings.items()
        if language in cfg.get('languages', {})
        and (not cfg.get('packages') or any(name.startswith(prefixes) and package.get('enabled', True) for name, package in cfg['packages'].items()))
    ]

def get_compatible_devices(tts_engine:str)->list[tuple]:
    # the devices the engine runs on that this machine has, in the devices order, as (label, proc) dropdown choices
    # .get(): a session may carry an engine name no longer in default_engine_settings (a renamed or removed engine
    # restored from a persisted Gradio state after an update): without "devices" here it would raise KeyError and
    # crash _update_gr_device_list() instead of offering an empty device list
    engine_devices = default_engine_settings.get(tts_engine, {}).get('devices', [])
    return [
        (name, device['proc'])
        for name, device in devices.items()
        if device['found'] and device['proc'] in engine_devices
    ]

def get_best_device(tts_engine:str)->str:
    # the device gradio falls back on when the selected one is not offered for tts_engine: its first GPU found on this
    # machine (devices order: the native backends before Vulkan), else default_device
    gpus = [device for _, device in get_compatible_devices(tts_engine) if device != devices['CPU']['proc']]
    return gpus[0] if gpus else default_device

def translate_blocks(session_id:str, raw_blocks:list)->tuple:
    # raw_blocks: (text, toc title) pairs from get_blocks(), both translated. A title that fails to translate is dropped
    # (None): the chapter then falls back on its first sentence, already in the target language, not a source language title
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    try:
        session = context.get_session(session_id)
        if not session or not session.get('id', False):
            return raw_blocks, 'Session expired'
        if not session.get('translate_enabled') or not session.get('translate'):
            return raw_blocks, None
        source_iso1 = session.get('language_iso1')
        target_iso1 = session.get('translate_iso1')
        if not source_iso1 or not target_iso1:
            msg = legends['msg_translation_iso1_missing'].format(src=source_iso1, dst=target_iso1)
            return raw_blocks, msg
        if source_iso1 == target_iso1:
            return raw_blocks, None
        total = len(raw_blocks)
        msg = legends['msg_translating_blocks'].format(count=total, src=source_iso1, dst=target_iso1)
        show_alert(session_id, {"type": "warning", "msg": msg})
        translator = ArgosTranslator(neural_machine='argostranslate')
        error, ok = translator.start(source_iso1, target_iso1)
        if not ok:
            return raw_blocks, error
        if progress_bar is not None:
            progress_bar(0.0, desc=msg)
        out = []
        tag_keys = '|'.join(map(re.escape, TTS_SML.keys()))
        sml_patterns = re.compile(
            rf'''
            \[
                \s*
                (?P<close>/)?
                \s*
                (?P<tag>{tag_keys})
                (?:\s*:\s*(?P<value>[^\]]*))?
                \s*
            \]
            ''',
            re.VERBOSE
        )
        titles_translated:dict = {}
        with tqdm(total=total, desc='translate', unit='block') as t:
            for idx, (text, title) in enumerate(raw_blocks):
                if session['cancellation_requested']:
                    return raw_blocks, 'Conversion cancelled'
                if not text or not text.strip():
                    out.append((text, title))
                else:
                    translated, ok = translator.translate(text, sml_patterns)
                    if not ok:
                        error = legends['error_translation_failed'].format(idx=idx, text=translated)
                        return raw_blocks, error
                    if title and title not in titles_translated:
                        translated_title, ok = translator.translate(title, None)
                        titles_translated[title] = (' '.join(translated_title.split()) or None) if ok else None
                    out.append((translated, titles_translated.get(title) if title else None))
                t.update(1)
                if progress_bar is not None:
                    progress_bar((t.n) / total, desc=f'Translating block {t.n}/{total} {source_iso1} -> {target_iso1}')
        msg = legends['msg_translation_done']
        print(msg)
        if progress_bar is not None:
            progress_bar(1.0, desc=msg)
        return out, None
    except Exception as e:
        error = f'translate_blocks() error: {e}'
        return raw_blocks, error

def convert_ebook(args:dict)->tuple:
    try:
        global context
        error = None
        session_id = None
        info_session = None
        if not args.get('id'):
            error = legends['error_session_id_missing']
            return error, False
        session_id = str(args['id'])
        session = context.get_session(session_id)
        if not session or (session and not session.get('id', False)):
            error = legends['error_session_expired_or_missing']
            return error, False
        if args['language'] is not None:
            try:
                if len(args['language']) in (2, 3):
                    lang_dict = Lang(args['language'])
                    if lang_dict:
                        args['language'] = lang_dict.pt3
                        args['language_iso1'] = lang_dict.pt1
                else:
                    args['language_iso1'] = None
            except Exception as e:
                pass
            if args['language'] not in language_mapping.keys() or args['language'] == language_separator:
                error = legends['error_language_not_supported']
                return error, False
            translate_to = args.get('translate') if args.get('translate') != args.get('language') else False
            translate_enabled = bool(args.get('translate_enabled')) and bool(translate_to)
            if translate_enabled:
                try:
                    if len(translate_to) in (2, 3):
                        ld_t = Lang(translate_to)
                        if ld_t:
                            translate_to = ld_t.pt3
                except Exception:
                    pass
                if translate_to not in language_mapping.keys():
                    error = legends['error_translate_target_unsupported'].format(lang=translate_to)
                    return error, False
                try:
                    target_iso1 = Lang(translate_to).pt1
                except Exception:
                    target_iso1 = None
                if not target_iso1:
                    error = legends['error_translate_target_no_iso1'].format(lang=translate_to)
                    return error, False
                args['translate_enabled'] = True
                args['translate'] = translate_to
                args['translate_iso1'] = target_iso1
                final_language = str(args['translate'])
            else:
                args['translate_enabled'] = False
                args['translate'] = None
                args['translate_iso1'] = None
                final_language = str(args['language'])
            session['ebook_mode'] = args['ebook_mode']
            if session['ebook_mode'] == ebook_modes['DIRECTORY'] and isinstance(session.get('ebook_list'), list):
                session['ebook_list'] = sorted(session['ebook_list'], key=natural_sort_key)
            if session['ebook_mode'] == ebook_modes['TEXT']:
                if not args['ebook_textarea']:
                    error = legends['error_ebook_textarea_empty']
                    return error, False
                text = args['ebook_textarea']
                text_name = get_sanitized(text[:64])
                text_name_hash = hashlib.md5(f'{text_name}_{session_id}'.encode()).hexdigest()
                text_filename = SML_TAG_PATTERN.sub('', text_name)
                text_filename = get_sanitized(text_filename)
                text_filename = f'{text_filename[:48]}_{session_id}.txt'
                text_filepath = os.path.join(tempfile.gettempdir(), text_filename)
                with open(text_filepath, 'w', encoding='utf-8') as f:
                    f.write(text)
                session['ebook_textarea'] = args['ebook_textarea']
                session['ebook_textarea_src'] = text_filepath
                ebook_file = strip_invalid_filename_characters(text_filename)
                ebook_name = Path(text_filename).stem
            else:
                if not args.get('ebook_src'):
                    error = legends['error_file_source_empty']
                    return error, False
                elif not os.path.splitext(args['ebook_src'])[1]:
                    error = legends['error_needs_extension'].format(src=args['ebook_src'])
                    return error, False
                elif not os.path.exists(args['ebook_src']):
                    error = legends['error_file_or_dir_missing']
                    return error, False
                session['ebook_src'] = str(args['ebook_src'])
                ebook_file = strip_invalid_filename_characters(Path(session['ebook_src']).name)
                ebook_name = get_sanitized(Path(session['ebook_src']).stem)
            ebook_name = strip_invalid_filename_characters(ebook_name)
            if session['ebook_mode'] != ebook_modes['TEXT']:
                if session.get('ebook_loaded') != session['ebook_src']:
                    session['blocks_orig'] = {}
                    session['blocks_current'] = {}
                    session['blocks_saved'] = {}
                    session['ebook_loaded'] = session['ebook_src']
            print(f"Processing eBook file: {ebook_file}")
            session['custom_model_dir'] = os.path.join(models_dir, '__sessions',f"model-{session_id}")
            session['script_mode'] = str(args['script_mode']) if args.get('script_mode') is not None else NATIVE
            session['is_gui_process'] = bool(args['is_gui_process'])
            session['blocks_preview'] = bool(args['blocks_preview']) if args.get('blocks_preview') else False
            session['interlude_enabled'] = bool(args.get('interlude_enabled', False))
            session['interlude_model'] = args.get('interlude_model') if args.get('interlude_model') in interlude_music_models else default_interlude_model
            session['device'] = str(args['device'])
            session['language'] = str(args['language'])
            session['language_iso1'] = args.get('language_iso1') or ''
            session['translate_enabled'] = bool(args.get('translate_enabled', False))
            session['translate'] = args.get('translate')
            session['translate_iso1'] = args.get('translate_iso1')
            # str(None) would leave 'None' as the session's engine, and every presets load after it fails
            if args.get('tts_engine') not in default_engine_settings:
                error = legends['error_invalid_tts_engine'].format(engine=args.get('tts_engine'))
                return error, False
            session['tts_engine'] = str(args['tts_engine'])
            session['custom_model'] =  args['custom_model']
            session['fine_tuned'] = str(args['fine_tuned'])
            session['voice'] = args.get('voice', None)
            if session['voice'] is None:
                # no voice given (headless without --voice): the engine's default one, set before the resume prompt
                # compares it with the last conversion's and before the first step speaks it in the XTTS language
                session['voice'] = engine_default_voice(session_id)
            if not session['is_gui_process']:
                # headless: the GUI's voice list warning, before the ebook is extracted
                alert_vc_cpu(session_id, session, session['voice'])
            session['xtts_temperature'] = float(args['xtts_temperature']) if args.get('xtts_temperature') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['temperature']
            session['xtts_codec_temperature'] = float(args['xtts_codec_temperature']) if args.get('xtts_codec_temperature') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['codec_temperature']
            session['xtts_length_penalty'] = float(args['xtts_length_penalty']) if args.get('xtts_length_penalty') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['length_penalty']
            session['xtts_num_beams'] = int(args['xtts_num_beams']) if args.get('xtts_num_beams') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['num_beams']
            session['xtts_repetition_penalty'] = float(args['xtts_repetition_penalty']) if args.get('xtts_repetition_penalty') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['repetition_penalty']
            session['xtts_cvvp_weight'] = float(args['xtts_cvvp_weight']) if args.get('xtts_cvvp_weight') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['cvvp_weight']
            session['xtts_top_k'] = int(args['xtts_top_k']) if args.get('xtts_top_k') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['top_k']
            session['xtts_top_p'] = float(args['xtts_top_p']) if args.get('xtts_top_p') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['top_p']
            session['xtts_speed'] = float(args['xtts_speed']) if args.get('xtts_speed') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['speed']
            session['xtts_gpt_cond_len'] = int(args['xtts_gpt_cond_len']) if args.get('xtts_gpt_cond_len') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['gpt_cond_len']
            session['xtts_gpt_batch_size'] = int(args['xtts_gpt_batch_size']) if args.get('xtts_gpt_batch_size') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['gpt_batch_size']
            session['xtts_enable_text_splitting'] = args['xtts_enable_text_splitting'] if args.get('xtts_enable_text_splitting') not in (None, '') else default_engine_settings[TTS_ENGINES['XTTS']]['enable_text_splitting']
            session['bark_text_temp'] =  float(args['bark_text_temp'])
            session['bark_waveform_temp'] =  float(args['bark_waveform_temp'])
            for zonos_key, zonos_cast in (('zonos_emotion_enabled', bool), ('zonos_emotion_happy', float), ('zonos_emotion_sad', float), ('zonos_emotion_angry', float), ('zonos_emotion_surprised', float), ('zonos_emotion_valence', float), ('zonos_emotion_arousal', float), ('zonos_emotion_strength', float), ('zonos_emotion_cfg_scale', float), ('zonos_speaking_rate', float)):
                if args.get(zonos_key) is not None:
                    session[zonos_key] = zonos_cast(args[zonos_key])
            for gptsovits_key, gptsovits_cast in (('gptsovits_speed', float), ('gptsovits_top_k', int), ('gptsovits_top_p', float), ('gptsovits_temperature', float), ('gptsovits_repetition_penalty', float)):
                if args.get(gptsovits_key) is not None:
                    session[gptsovits_key] = gptsovits_cast(args[gptsovits_key])
            for orpheus_key, orpheus_cast in (('orpheus_temperature', float), ('orpheus_top_p', float), ('orpheus_repetition_penalty', float)):
                if args.get(orpheus_key) is not None:
                    session[orpheus_key] = orpheus_cast(args[orpheus_key])
            for sparktts_key, sparktts_cast in (('sparktts_temperature', float), ('sparktts_top_k', int), ('sparktts_top_p', float)):
                if args.get(sparktts_key) is not None:
                    session[sparktts_key] = sparktts_cast(args[sparktts_key])
            for chattts_key, chattts_cast in (('chattts_temperature', float), ('chattts_top_k', int), ('chattts_top_p', float), ('chattts_repetition_penalty', float)):
                if args.get(chattts_key) is not None:
                    session[chattts_key] = chattts_cast(args[chattts_key])
            for csm_key, csm_cast in (('csm_temperature', float), ('csm_top_k', int)):
                if args.get(csm_key) is not None:
                    session[csm_key] = csm_cast(args[csm_key])
            session['output_format'] = str(args['output_format'])
            session['output_channel'] = str(args['output_channel'])
            session['output_split'] = bool(args['output_split'])
            session['output_split_hours'] = args['output_split_hours']if args['output_split_hours'] is not None else default_output_split_hours
            session['model_cache'] = f"{session['tts_engine']}-{session['fine_tuned']}"
            session['session_dir'] = os.path.join(tmp_dir, f'proc-{session_id}')
            session['status'] = status_tags['EDIT'] if session['blocks_preview'] else status_tags['CONVERTING'] 
            lang_prfx = (f'_{final_language}' if session.get('translate_enabled') else '')
            session['process_dir'] = os.path.join(session['session_dir'], hashlib.md5((ebook_name + lang_prfx).encode()).hexdigest())
            session['chapters_dir'] = os.path.join(session['process_dir'], 'chapters')
            session['sentences_dir'] = os.path.join(session['chapters_dir'], 'sentences')
            session['interludes_dir'] = os.path.join(session['chapters_dir'], 'interludes')
            cleanup_models_cache()
            if session['is_gui_process']:
                session['final_name'] = ebook_name + lang_prfx + '.' + session['output_format']
            else:
                session['system'] = DEVICE_SYSTEM
                session['audiobooks_dir'] = os.path.abspath(args['output_dir']) if args.get('output_dir') is not None else os.path.join(audiobooks_cli_dir, f'cli-{session_id}')
                session['final_name'] = os.path.join(session['audiobooks_dir'], ebook_name + lang_prfx + '.' + session['output_format'])
                session['voice_dir'] = os.path.join(voices_dir, '__sessions', f'voice-{session_id}', final_language)
                session['abs_url'] = str(args.get('abs_url', ''))
                session['abs_api_token'] = str(args.get('abs_api_token', ''))
                session['abs_library'] = str(args.get('abs_library', ''))
                os.makedirs(session['voice_dir'], exist_ok=True)
                audio_pre_final_file = os.path.join(session['process_dir'], ebook_name + '.' + default_audio_proc_format)
                audio_pre_final_exist = os.path.exists(audio_pre_final_file)
                audio_sentences_exist = any(Path(session['sentences_dir']).rglob(f'*.{default_audio_proc_format}'))
                if audio_pre_final_exist or audio_sentences_exist:
                    msg = legends['msg_conversion_exists'].format(name=ebook_name)
                    # audio exists, so the previous global voice matters: warn before the prompt,
                    # since [r]esume with a different global voice reconverts the affected blocks.
                    voice_note = build_voice_change_note(session['process_dir'], session.get('voice'), html=False)
                    if voice_note:
                        msg += voice_note
                    print(msg)
                    while True:
                        choice = input("[s]kip / [r]esume / [d]elete and convert again: ").strip().lower()
                        if choice in ('s', 'r', 'd'):
                            break
                        print("Please enter 's', 'r' or 'd'.")
                    if choice == 'r':
                        if audio_pre_final_exist:
                            os.unlink(audio_pre_final_file)
                        if os.path.exists(session['final_name']):
                            os.unlink(session['final_name'])
                    elif choice == 'd':
                        delete_folder(session['process_dir'])
                    elif choice == 's':
                        msg = legends['msg_conversion_skipped']
                        return msg, True
                if error is None:
                    delete_unused_tmp_dirs(session_id, audiobooks_cli_dir, tmp_expire)
                    if session['custom_model'] is not None:
                        if not os.path.exists(session['custom_model_dir']):
                            os.makedirs(session['custom_model_dir'], exist_ok=True)
                        custom_src_path = Path(session['custom_model'])
                        custom_src_name = custom_src_path.stem
                        if not os.path.exists(os.path.join(session['custom_model_dir'], custom_src_name)):
                            try:
                                if analyze_uploaded_file(session['custom_model'], default_engine_settings[session['tts_engine']]['files'], default_engine_settings[session['tts_engine']].get('files_sharded')):
                                    model = extract_custom_model(session_id)
                                    if model is not None:
                                        session['custom_model'] = model
                                    else:
                                        error = legends['error_model_extract_failed'].format(model=model)
                                else:
                                    error = legends['error_custom_model_invalid'].format(name=os.path.basename(f))
                            except ModuleNotFoundError as e:
                                error = legends['error_no_presets_module'].format(engine=session['tts_engine'], e=e)
            if error is None:
                if prepare_dirs(session_id):
                    session['ebook'] = os.path.join(session['process_dir'], ebook_file)
                    shutil.copy((session['ebook_textarea_src'] if session['ebook_mode'] == ebook_modes['TEXT'] else session['ebook_src']), session['ebook'])
                    session['filename_noext'] = os.path.splitext(os.path.basename(session['ebook']))[0]
                    msg_extra = ''
                    # the conversion runs on the device the user selected or not at all: when the installed Torch, the
                    # system or the TTS engine cannot run on it, it stops here with an error instead of switching to
                    # CPU (or another GPU) behind the user's back. The engine's own devices first (default_engine_settings
                    # "devices", the same list gradio's device dropdown offers), then the machine
                    device_error = None
                    engine_devices = default_engine_settings.get(session['tts_engine'], {}).get('devices', [])
                    if session['device'] not in engine_devices:
                        device_error = legends['error_device_engine'].format(engine=session['tts_engine'], device=session['device'].upper(), devices=', '.join(d.upper() for d in engine_devices))
                    # a GPU fault earlier in this process (illegal memory access...) lost its GPU context: nothing loads
                    # on that GPU before a restart, it would fail again with the same opaque error
                    elif gpu_fault_alert(session['device']) is not None:
                        device_error = gpu_fault_alert(session['device'])
                    elif session['device'] == devices['CUDA']['proc']:
                        if not devices['CUDA']['found']:
                            device_error = legends['error_device_not_supported'].format(device='CUDA', wiki=default_gpu_wiki)
                        else:
                            device_error = cuda_arch_error()
                    elif session['device'] == devices['JETSON']['proc']:
                        if not devices['JETSON']['found']:
                            device_error = legends['error_device_not_supported'].format(device='JETSON CUDA', wiki=default_gpu_wiki)
                    elif session['device'] == devices['MPS']['proc']:
                        if not devices['MPS']['found']:
                            device_error = legends['error_device_not_supported'].format(device='MPS', wiki=default_gpu_wiki)
                    elif session['device'] == devices['ROCM']['proc']:
                        if not devices['ROCM']['found']:
                            device_error = legends['error_device_not_supported'].format(device='ROCM', wiki=default_gpu_wiki)
                    elif session['device'] == devices['XPU']['proc']:
                        # the GPU probe at startup turned XPU off (native install and
                        # xpu image alike): torch is an XPU one, the GPU is what it
                        # cannot run on. Else ask torch directly: a GPU gone since
                        # then would crash inside TTSManager() instead of a clear
                        # error here.
                        xpu_error = None
                        if os.environ.get(gpu_unusable_flags[devices['XPU']['proc']]) == '1':
                            xpu_error = 'XPU not available: Torch found no Intel GPU it can run on, the reason is in the startup log!'
                        elif not devices['XPU']['found']:
                            xpu_error = 'XPU not supported by the Torch installed!'
                        else:
                            try:
                                import torch
                                if not (hasattr(torch, 'xpu') and torch.xpu.is_available()):
                                    xpu_error = 'XPU not available: no Intel GPU visible to Torch!'
                            except Exception as e:
                                xpu_error = f'XPU not available: runtime probe failed ({e!r})'
                        if xpu_error is not None:
                            device_error = legends['error_device_unavailable'].format(error=xpu_error, wiki=default_gpu_wiki)
                    elif session['device'] == devices['VULKAN']['proc']:
                        # the engines running on Vulkan (native GPU builds) still need the system Vulkan loader, e2a
                        # installs no system library. macOS has none: its packages run Metal (arm64) or bring MoltenVK
                        # (x86_64), so no loader check there
                        if sys.platform == systems['MACOS']:
                            devices['VULKAN']['found'] = True
                        else:
                            import ctypes
                            try:
                                ctypes.CDLL(vulkan_loader)
                                devices['VULKAN']['found'] = True
                            except OSError:
                                devices['VULKAN']['found'] = False
                                device_error = legends['error_device_not_supported_vulkan'].format(wiki=default_gpu_wiki)
                    if device_error is None:
                        if session['device'] == devices['CPU']['proc']:
                            os.environ['OMP_NUM_THREADS'] = '4'
                        vram_dict = VRAMDetector().detect_vram(session['device'], session['script_mode'])
                        print(f'vram_dict: {vram_dict}')
                        total_vram_gb = vram_dict.get('total_vram_gb', 0)
                        detected_free_vram_gb = vram_dict.get('free_vram_gb', 0)
                        session['free_vram_gb'] = detected_free_vram_gb
                        # free_vram_gb is free system RAM on CPU: compared with the engine's RAM need there, not its VRAM one
                        device_vram_required = default_engine_settings[session['tts_engine']]['rating']['RAM'] if session['device'] == devices['CPU']['proc'] else default_engine_settings[session['tts_engine']]['rating']['VRAM']
                        if session['free_vram_gb'] == 0:
                            msg_extra += f"<br/>Memory capacity not detected! restrict to {session['free_vram_gb']}GB max"
                        else:
                            msg_extra += f"<br/>Free Memory available: {session['free_vram_gb']}GB"
                            if session['free_vram_gb'] < device_vram_required:
                                msg_extra += f"<br/>Free Memory {session['free_vram_gb']}GB is lower than VRAM/RAM {device_vram_required}GB required!<br/>It will probably crash the conversion!"
                                # why it is low when the detector knows (Windows commit limit reached with RAM shown free)
                                if vram_dict.get('note'):
                                    msg_extra += f"<br/>{vram_dict['note']}"
                            if session['free_vram_gb'] > 4.0:
                                if session['tts_engine'] == TTS_ENGINES['BARK']:
                                    os.environ['SUNO_USE_SMALL_MODELS'] = 'FALSE'
                        if session['tts_engine'] == TTS_ENGINES['BARK']:
                            if session['free_vram_gb'] < 12.0:
                                os.environ['SUNO_OFFLOAD_CPU'] = 'TRUE'
                                os.environ['SUNO_USE_SMALL_MODELS'] = "TRUE"
                                msg_extra += f'<br/>Switching BARK to SMALL models'
                            else:
                                os.environ['SUNO_OFFLOAD_CPU'] = 'FALSE'
                                os.environ['SUNO_USE_SMALL_MODELS'] = 'FALSE'
                        msg_extra = f"Using {session['device'].upper()}" + msg_extra
                        # venv engines (gptsovits, ...) mirror python_env's torch into their own venv: stop
                        # here with an alert when it is too old or comes from a custom wheel URL
                        # (e.g. Windows ROCm, or a torch below the engine's torch_min), not later in TTSManager()
                        torch_min = default_engine_settings[session['tts_engine']].get('torch_min')
                        if torch_min:
                            import torch
                            torch_base, _, torch_tag = torch.__version__.partition('+')
                            torch_version = tuple(int(x) for x in re.findall(r'\d+', torch_base)[:3])
                            # AMD's split ROCm wheels (+rocm10.2.0) come from an index on Windows too (torch_matrix 'index')
                            amd_index_tags = {tag.replace('win-', '') for tag, entry in torch_matrix.items() if entry.get('index')}
                            torch_index_ok = torch_tag in ('', 'cpu', 'xpu') or bool(re.fullmatch(r'cu\d+', torch_tag)) or (bool(re.fullmatch(r'rocm[\d.]+', torch_tag)) and sys.platform == systems['LINUX']) or bool(re.fullmatch(r'jetson\d+', torch_tag)) or torch_tag in amd_index_tags
                            if torch_version < tuple(int(x) for x in torch_min.split('.')) or not torch_index_ok:
                                device_error = legends['error_venv_torch_unsupported'].format(engine=session['tts_engine'], min=torch_min, version=torch.__version__)
                    if device_error is not None:
                        error = device_error
                    elif float(total_vram_gb) >= float(device_vram_required):
                        show_alert(session_id, {"type": "info", "msg": msg_extra})
                        # the voice first, before the ebook: in the XTTS language, then (CLI) cleaned into the session
                        error = prepare_session_voice(session_id, args.get('voice') is not None)
                        if error is not None:
                            return error, False
                        session['epub_path'] = os.path.join(session['process_dir'], f"__{session['filename_noext']}.epub")
                        session['blocks_orig_json'] = os.path.join(session['process_dir'], f"{file_prefixes['clone']}{session['filename_noext']}.json")
                        session['blocks_saved_json']   = os.path.join(session['process_dir'], f"{file_prefixes['saved']}{session['filename_noext']}.json")
                        session['blocks_current_db']   = os.path.join(session['process_dir'], f"{file_prefixes['current']}{session['filename_noext']}.db")
                        ok_checksum, error = compare_checksums(session_id)
                        blocks_orig_old = {}
                        if not ok_checksum or not os.path.exists(session['epub_path']):
                            result_epub = convert2epub(session_id)
                            if result_epub:
                                if os.path.exists(session['epub_path']):
                                    if os.path.exists(session['blocks_orig_json']):
                                        # keep the previous parse as baseline to realign block ids after the new parse
                                        blocks_orig_old = load_json_blocks(session['blocks_orig_json'])
                                        os.unlink(session['blocks_orig_json'])
                                    if not blocks_orig_old.get('blocks'):
                                        # no baseline to realign against: hard reset as before
                                        blocks_orig_old = {}
                                        if os.path.exists(session['blocks_saved_json']):
                                            os.unlink(session['blocks_saved_json'])
                                        db = session['blocks_current_db']
                                        for f in (db, db + '-wal', db + '-shm'):
                                            if os.path.exists(f):
                                                os.unlink(f)
                                    msg = legends['msg_process_folder_note'].format(dir=session['process_dir'])
                                    print(msg)
                                else:
                                    error = f"convert2epub() {session['epub_path']} does not exists! check write permissions."
                            else:
                                error = 'convert2epub() error: could not convert to epub file!'
                        if error is None:
                            missing_orig_json = True
                            is_changed = False
                            blocks_orig = {}
                            if os.path.exists(session['blocks_orig_json']):
                                missing_orig_json = False
                                blocks_orig = load_json_blocks(session['blocks_orig_json'])
                                if blocks_orig:
                                    blocks = blocks_orig.get('blocks', [])
                                    new_blocks = []
                                    for block in blocks:
                                        if any(c.isalnum() for c in block.get('text','')):
                                            if not block.get('id'):
                                                block['id'] = str(uuid.uuid4())
                                                is_changed = True
                                            new_blocks.append(block)
                                    blocks_orig['blocks'] = new_blocks
                                    session['blocks_orig'] = blocks_orig
                                if is_changed:
                                    save_json_blocks(session_id, 'blocks_orig')
                            # load previous work unconditionally: it must survive a source file change
                            # so realign_blocks() has something to migrate. the positional id backfill
                            # is only valid within one parse, never across a re-parse (realign's job).
                            if os.path.exists(session['blocks_saved_json']):
                                blocks_saved = load_json_blocks(session['blocks_saved_json'])
                                if blocks_saved:
                                    session['blocks_saved'] = blocks_saved
                                    if is_changed and not missing_orig_json:
                                        blocks = blocks_saved.get('blocks', [])
                                        for i, block in enumerate(blocks):
                                            if i < len(blocks_orig['blocks']):
                                                block['id'] = blocks_orig['blocks'][i]['id']
                                        blocks_saved['blocks'] = blocks
                                        session['blocks_saved'] = blocks_saved
                                        save_json_blocks(session_id, 'blocks_saved')
                            if os.path.exists(session['blocks_current_db']):
                                blocks_current = load_db_blocks(session['blocks_current_db'])
                                if blocks_current:
                                    session['blocks_current'] = blocks_current
                                    if is_changed and not missing_orig_json:
                                        blocks = blocks_current.get('blocks', [])
                                        for i, block in enumerate(blocks):
                                            if i < len(blocks_orig['blocks']):
                                                block['id'] = blocks_orig['blocks'][i]['id']
                                        blocks_current['blocks'] = blocks
                                        session['blocks_current'] = blocks_current
                                        save_db_blocks(session_id)
                            epubBook = epub.read_epub(session['epub_path'], {'ignore_ncx': True})
                            if epubBook:
                                metadata = dict(session['metadata'])
                                for key, value in metadata.items():
                                    data = epubBook.get_metadata('DC', key)
                                    if data:
                                        for value, attributes in data:
                                            metadata[key] = value
                                metadata['series'], metadata['series_index'] = get_epub_series(epubBook)
                                metadata['language'] = final_language
                                metadata['title'] = metadata['title'] or Path(session['ebook']).stem.replace('_', ' ')
                                metadata['creator'] = False if not metadata['creator'] or metadata['creator'] == 'Unknown' else metadata['creator']
                                session['metadata'] = metadata
                                try:
                                    if len(session['metadata']['language']) == 2:
                                        lang_dict = Lang(final_language)
                                        if lang_dict:
                                            session['metadata']['language'] = lang_dict.pt3
                                except Exception as e:
                                    pass
                                if not session.get('translate_enabled'):
                                    if session['metadata']['language'] != session['language']:
                                        error = legends['error_language_differs_epub'].format(selected=session['language'], other=session['metadata']['language'])
                                        show_alert(session_id, {'type': 'warning', 'msg': error})
                                is_lang_in_tts_engine = (
                                    session.get('tts_engine') in default_engine_settings and
                                    final_language in default_engine_settings[session['tts_engine']].get('languages', {})
                                )
                                if is_lang_in_tts_engine:
                                    session['cover'] = get_cover(epubBook, session_id)
                                    # None: no cover, the audiobook goes without
                                    if session['cover'] is not False:
                                        if missing_orig_json:
                                            raw_blocks = get_blocks(session_id, epubBook)
                                            if raw_blocks and session.get('translate_enabled'):
                                                raw_blocks, error = translate_blocks(session_id, list(raw_blocks))
                                                if error is not None:
                                                    return error, False
                                            if raw_blocks:
                                                session['blocks_orig'] = {
                                                    "page": 0,
                                                    "block_resume": 0,
                                                    "sentence_resume": 0,
                                                    "voice": session['voice'],
                                                    "tts_engine": session['tts_engine'],
                                                    "fine_tuned": session['fine_tuned'],
                                                    "blocks": [
                                                        {
                                                            "id": str(uuid.uuid4()),
                                                            "expand": False,
                                                            "keep": True,
                                                            "text": t,
                                                            "title": toc_title,
                                                            "voice": session['voice'],
                                                            "tts_engine": session['tts_engine'],
                                                            "fine_tuned": session['fine_tuned'],
                                                            "sentences": [],
                                                        }
                                                        for t, toc_title in raw_blocks if t
                                                    ],
                                                }
                                            if session.get('blocks_orig', {}):
                                                if blocks_orig_old:
                                                    if not realign_blocks(session_id, blocks_orig_old):
                                                        # realign failed or nothing to migrate: restart from scratch.
                                                        # loud on purpose: a silent fallback here looks like a random
                                                        # full reconversion and is the whole bug class this guards.
                                                        msg = 'realign_blocks() could not migrate the previous work: restarting the conversion from scratch.'
                                                        print(msg)
                                                        show_alert(session_id, {'type': 'warning', 'msg': msg})
                                                        session['blocks_saved'] = {}
                                                        session['blocks_current'] = {}
                                                        if os.path.exists(session['blocks_saved_json']):
                                                            os.unlink(session['blocks_saved_json'])
                                                save_json_blocks(session_id, 'blocks_orig')
                                        if not session.get('blocks_current', {}):
                                            session['blocks_current'] = copy.deepcopy(session['blocks_orig'])
                                            save_db_blocks(session_id)
                                        if session.get('blocks_orig', {}) and session.get('blocks_current', {}):
                                            sync_globals_to_blocks(session_id)
                                            if session['blocks_preview']:
                                                msg = legends['msg_chapters_preview_select']
                                                print(msg)
                                                return '', True
                                            else:
                                                progress_status, passed = finalize_audiobook(session_id)
                                                return progress_status, passed
                                        else:
                                            error = f"get_blocks() or save_json_blocks() failed! {session['blocks_orig']}"
                                    else:
                                        error = 'get_cover() failed!'
                                else:
                                    error = legends['error_language_not_supported_engine'].format(lang=final_language, engine=session['tts_engine'])
                            else:
                                error = 'epubBook.read_epub failed!'
                    else:
                        error = legends['error_not_enough_memory'].format(vram=total_vram_gb, engine=session['tts_engine'], required=device_vram_required)
                else:
                    deleted_dirs = get_deleted_host_dirs()
                    error = legends['error_dirs_deleted_docker'].format(dirs='\n'.join(deleted_dirs)) if deleted_dirs else legends['error_temp_dir_not_removed'].format(dir=session['process_dir'])
        if session['cancellation_requested']:
            error = legends['msg_conversion_cancelled']
        return error, False
    except Exception as e:
        error = f'convert_ebook() Exception: {e}\n{traceback.format_exc()}'
        return error, False

def finalize_audiobook(session_id:str)->tuple:
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    try:
        session = context.get_session(session_id)
        is_preview = session.get('blocks_preview', False) if session else False
        result = lambda msg, ok: (gr.update(value=msg), gr.update(value=ok)) if is_preview else (msg, ok)

        def _fail(error):
            session['status'] = status_tags['END']
            return result(error, False)

        if not session or not session.get('id', False):
            msg = legends['error_session_expired']
            return result(msg, False)
        if session['status'] not in [status_tags['EDIT'], status_tags['CONVERTING']]:
            msg = legends['msg_no_blocks_selected']
            return result(msg, False)
        if not session.get('blocks_current', {}):
            error = 'finalize_audiobook() failed! blocks_current empty!'
            return _fail(error)
        session['status'] = status_tags['CONVERTING']
        msg = legends['msg_preparing_ebook_conversion'].format(name=os.path.basename(session['ebook']))
        print(msg)
        if session['is_gui_process']:
            progress_bar(0, desc=msg)
        blocks_current = session['blocks_current']
        blocks = blocks_current['blocks']
        for idx, block in enumerate(blocks):
            if session['cancellation_requested']:
                # a closed tab: SessionTracker.end_task() ends the session once the task holding it is done
                msg = legends['msg_frontend_disconnected'] if session['status'] == status_tags['DISCONNECTED'] else legends['msg_conversion_cancelled']
                return _fail(msg)
            if not block['keep'] or not block['text'].strip():
                block['sentences'] = []
                continue
            if is_block_spoken(block):
                print(f'Block {idx} — sentences already split, skipping')
                continue
            sentences_list = get_sentences(session_id, block['text'])
            if sentences_list is None:
                error = legends['msg_no_sentences_found']
                return _fail(error)
            # [''] = split with nothing to speak, [] = not split yet: combine_audio_chapters() and the audiobook editor refuse the latter
            block['sentences'] = sentences_list or ['']
            if not is_block_spoken(block):
                print(f'Block {idx} — nothing to speak, skipping')
        blocks_current['blocks'] = blocks
        session['blocks_current'] = blocks_current
        conversion = convert_chapters2audio(session_id)
        if not conversion:
            error = 'convert_chapters2audio() failed!'
            session = context.get_session(session_id)
            if session and session.get('id', False):
                if session['cancellation_requested']:
                    error = legends['msg_conversion_cancelled']
                elif session.get('tts_init_error'):
                    error = session['tts_init_error']
                    session['tts_init_error'] = None
                else:
                    # a GPU fault during the conversion: what to do instead of the generic failure
                    error = gpu_fault_alert(session['device']) or error
            return _fail(error)
        generate_interludes(session_id)
        show_alert(session_id, {'type': 'info', 'msg': legends['msg_combining_all']})
        exported_files = combine_audio_chapters(session_id)
        if exported_files is None:
            return _fail('combine_audio_chapters() error: exported_files not created!')
        session['audiobook'] = exported_files[-1]
        if not session['is_gui_process'] and session['abs_url'] and session['abs_api_token'] and session['abs_library']:
            from lib.classes.audiobookshelf import fetch_libraries, upload_to_abs, get_abs_book_info
            try:
                abs_libs = fetch_libraries(session['abs_url'], session['abs_api_token'])
                if abs_libs:
                    abs_library_id = next((v for name, v in abs_libs if name == session['abs_library']), '')
                    if abs_library_id:
                        # the file just made: its tags, else the metadata it was made from. Every part of a split book,
                        # only the last one was sent
                        a_title, a_author, a_series, a_series_index = get_abs_book_info(session['audiobook'], dict(session.get('metadata') or {}))
                        ok, msg = upload_to_abs(exported_files, a_title, a_author, session['abs_url'],  session['abs_api_token'], abs_library_id, series=a_series, series_index=a_series_index)
                        if ok:
                            msg = legends['msg_abs_upload'].format(msg=msg)
                            print(msg)
                        else:
                            error = legends['error_abs_upload_failed'].format(msg=msg)
                            print(error)
                    else:
                        error = legends['error_abs_library_not_found']
                        print(error)
                else:
                    error = legends['error_abs_search_failed']
                    print(error)
            except Exception as e:
                error = legends['error_abs_upload'].format(e=e)
                print(error)
        filename = os.path.basename(session['ebook'])
        count_ebook = 0
        if session['ebook_mode'] == ebook_modes['DIRECTORY']:
            if isinstance(session['ebook_list'], list):
                if session['ebook_src'] in session['ebook_list']:
                    ebook_list = session['ebook_list']
                    ebook_list.remove(session['ebook_src'])
                    session['ebook_list'] = ebook_list
                count_ebook = len(session['ebook_list'])
        if count_ebook > 0:
            reset_ebook_session(session_id, force=True, filter_keys=False)
            show_alert(session_id, {'type': 'success', 'msg': legends['msg_converted_remaining'].format(name=filename, count=count_ebook)})
        else:
            if session['ebook_mode'] == ebook_modes['DIRECTORY']:
                session['ebook_list'] = None
                session['voice_map'] = {}
                session['ebook_selected'] = None
            elif session['ebook_mode'] == ebook_modes['SINGLE']:
                session['ebook_src'] = None
            elif session['ebook_mode'] == ebook_modes['TEXT']:
                try:
                    os.remove(session['ebook_textarea_src'])
                except FileNotFoundError:
                    pass
                except OSError:
                    pass
            session['status'] = status_tags['END']
            reset_ebook_session(session_id, force=True, filter_keys=False)
            show_alert(session_id, {'type': 'success', 'msg': legends['msg_converted'].format(name=filename)})
            print(f'*********** Session: {session_id} **************\n{session_info}')
        return result(filename, True)
    except Exception as e:
        session['status'] = status_tags['END']
        reset_ebook_session(session_id, force=True, filter_keys=False)
        DependencyError(e)
        error = f'finalize_audiobook(): {e}'
        exception_alert(session_id, error)
        return result(error, False)

def on_unload(req:gr.Request)->None:
    socket_hash = req.session_hash
    if any(socket_hash in session for session in context.sessions.values()):
        session_id = context.find_id_by_hash(socket_hash)
        if session_id:
            session = context.get_session(session_id)
            if not session:
                # ended meanwhile by another thread
                return
            # a running task (conversion, blocks preview, edit...) is cancelled, not ended under it: the tracker ends the
            # session when that task is done. A CONVERTING status no task holds is a stale one, ended now like any other
            if context_tracker.disconnect(session_id, socket_hash):
                session['cancellation_requested'] = True
                session['status'] = status_tags['DISCONNECTED']
                session['socket_hash'] = socket_hash
            else:
                context_tracker.end_session(session_id, socket_hash)

def restore_session_from_data(data:dict, session:DictProxy, force:bool, filter_keys:bool)->None:
    try:
        for key, value in data.items():
            if key in session:
                if filter_keys and key in save_session_keys_except:
                    continue
                if isinstance(value, dict) and value and isinstance(session[key], dict):
                    nested = session[key]
                    restore_session_from_data(value, nested, force, filter_keys)
                    session[key] = nested
                else:
                    if not force:
                        if value is None and session[key] is not None:
                            continue
                    session[key] = value
    except Exception as e:
        DependencyError(e)
        error = f'restore_session_from_data(): {e}'
        exception_alert(session['id'], error)

def reset_ebook_session(session_id:str, force:bool, filter_keys:bool)->None:
    session = context.get_session(session_id)
    data = {
        "ebook": None,
        "ebook_textarea_src": None,
        "process_dir": None,
        "chapters_dir": None,
        "sentences_dir": None,
        "epub_path": None,
        "final_name": None,
        "filename_noext": None,
        "cover": None,
        "blocks_orig": {},
        "blocks_saved": {},
        "blocks_current": {},
        "blocks_orig_json": None,
        "blocks_saved_json": None,
        "blocks_current_db": None,
        "audiobook_overridden": None,
        "audiobook_edit_target": None,
        "audiobook_edit_block_id": None,
        "audiobook_edit_sentence_idx": None,
        "audiobook_edit_interlude": None,
        "audiobook_edit_preview": None,
        "audiobook_edit_preview_text": None,
        "audiobook_edit_pending": False,
        "metadata": {
            "title": None, 
            "creator": None,
            "contributor": None,
            "language": None,
            "identifier": None,
            "publisher": None,
            "date": None,
            "description": None,
            "subject": None,
            "rights": None,
            "format": None,
            "type": None,
            "coverage": None,
            "relation": None,
            "Source": None,
            "Modified": None,
            "series": None,
            "series_index": None,
        }
    }
    restore_session_from_data(data, session, force, filter_keys=filter_keys)

def unload_tts_manager(tts_manager:Any)->None:
    try:
        engine_ref = None
        if tts_manager is not None:
            engine = getattr(tts_manager, 'engine', None)
            keys = [getattr(engine, attr, None) for attr in ('tts_key', 'tts_zs_key')]
            if engine is not None:
                try:
                    import weakref
                    engine_ref = weakref.ref(engine)
                except Exception:
                    pass
                # worker engines (zonos, gptsovits, ...): the model lives in a persistent worker
                # process, so dropping the reference frees nothing — stop the worker.
                worker = getattr(engine, 'engine', None)
                if isinstance(worker, SubprocessPipe):
                    worker.stop()
                worker = None
            tts_manager.engine = None
            engine = None
            for key in keys:
                if key:
                    cached = loaded_tts.pop(key, None)
                    if isinstance(cached, SubprocessPipe):
                        cached.stop()
                    cached = None
        gc.collect()
        try:
            import torch
        except Exception:
            torch = None
        if torch is not None:
            try:
                if torch.cuda.is_initialized():
                    torch.cuda.synchronize()
                    torch.cuda.empty_cache()
                    torch.cuda.ipc_collect()
            except Exception:
                pass
            try:
                if hasattr(torch, 'xpu') and torch.xpu.is_initialized():
                    torch.xpu.synchronize()
                    torch.xpu.empty_cache()
            except Exception:
                pass
            try:
                if hasattr(torch, 'mps') and torch.backends.mps.is_available():
                    torch.mps.synchronize()
                    torch.mps.empty_cache()
            except Exception:
                pass
        if sys.platform == 'linux':
            # gc frees the python objects but glibc keeps the pages in its arena:
            # on jetson unified memory those unreturned pages starve CUDA itself
            # (NvMap ENOMEM), so hand them back to the OS.
            try:
                import ctypes
                ctypes.CDLL('libc.so.6').malloc_trim(0)
            except Exception:
                pass
        if engine_ref is not None and engine_ref() is not None:
            print('unload_tts_manager(): engine still referenced after unload, its models were not freed')
    except Exception as e:
        error = f'unload_tts_manager() error: {e}'
        print(error)

voice_translation_lock = threading.Lock()

def translate_voice(session_id:str, voice:str|None)->tuple:
    # an eng voice (XTTS built-in speakers, library voices) listed for an XTTS language is spoken in it by XTTS, the first
    # thing a conversion does, before the ebook and the TTS engine: voices/<lang> keeps it, the conversion reads with it
    # and the voice list offers it after, so the user can listen to it in that language. Once per voice and language,
    # then reused. Any other voice is read as it is. Returns (the voice to read with, error)
    session = context.get_session(session_id)
    if not (session and session.get('id', False)) or not isinstance(voice, str) or not os.path.isfile(voice):
        return voice, None
    xtts = TTS_ENGINES['XTTS']
    language = session['translate'] if session.get('translate_enabled') and session.get('translate') else session['language']
    if language == 'eng' or language not in default_engine_settings[xtts].get('languages', {}):
        return voice, None
    try:
        rel = Path(os.path.abspath(voice)).relative_to(voices_dir)
    except ValueError:
        return voice, None
    # voices/__bark, voices/__piper (an engine's own speakers), voices/__sessions (the user's voices, in their language)
    if len(rel.parts) < 2 or rel.parts[0].startswith('__') or rel.parts[0] == language:
        return voice, None
    key = f'{xtts}-internal'
    # one XTTS at a time: sessions converting together with the same voice, the second one then finds it converted
    with voice_translation_lock:
        was_loaded = key in loaded_tts
        converter = None
        try:
            converter = XttsVoiceConverter(session)
            converted = converter.convert(voice)
            if converted:
                return converted, None
            error = legends['error_voice_translation'].format(voice=Path(voice).stem, language=language_mapping.get(language, {}).get('name', language))
            return None, error
        except Exception as e:
            error = f'translate_voice() error: {e}'
            return None, error
        finally:
            # an XTTS loaded here is left on CPU: freed, the TTS engine (XTTS too) loads its own on its device
            if not was_loaded:
                loaded_tts.pop(key, None)
            if converter is not None:
                converter.cleanup_memory()
            converter = None

def engine_default_voice(session_id:str)->str|None:
    # the voice TTSUtils._set_voice() reads when none is given: the preset's. None for an engine speaking with its own
    # speakers (tts_engines_with_inner_speaker) and for a custom model (its own voice file)
    session = context.get_session(session_id)
    if not (session and session.get('id', False)):
        return None
    if session.get('custom_model') is not None or session.get('tts_engine') in tts_engines_with_inner_speaker:
        return None
    try:
        return load_engine_presets(session['tts_engine']).get(session.get('fine_tuned'), {}).get('voice')
    except Exception:
        return None

def prepare_session_voice(session_id:str, is_voice_given:bool)->str|None:
    # the first thing a conversion does, once the device can run it: the voice spoken in the XTTS language, then on the
    # command line cleaned into the session voices (VoiceExtractor). In this order: voices/__sessions/voice-<id>/<lang>
    # names the language, a voice copied there in english was then read as that language's and never converted
    session = context.get_session(session_id)
    error = translate_session_voice(session_id)
    if error is not None:
        return error
    # only a voice given on the command line: the engine's default one (no --voice) is a voice library file, never cleaned
    if not session['is_gui_process'] and is_voice_given and session.get('voice'):
        voice_name = os.path.splitext(os.path.basename(session['voice']))[0].replace('&', 'And')
        voice_name = get_sanitized(voice_name)
        final_voice_file = os.path.join(session['voice_dir'], f'{voice_name}.wav')
        if not os.path.exists(final_voice_file):
            extractor = VoiceExtractor(session, session['voice'], voice_name)
            voice_status, msg = extractor.extract_voice()
            if voice_status:
                session['voice'] = final_voice_file
            else:
                error = f'VoiceExtractor.extract_voice() failed! {msg}'
                return error
    return None

def translate_block_voices(session_id:str)->str|None:
    # the blocks' voices and their global voice (sync_globals_to_blocks() anchor) in the XTTS language (translate_voice())
    session = context.get_session(session_id)
    if not (session and session.get('id', False)):
        return None
    blocks_current = session.get('blocks_current') or {}
    blocks = blocks_current.get('blocks') or []
    voice_cache = {}
    is_voice_changed = False
    for holder in [blocks_current, *blocks]:
        if 'voice' not in holder:
            continue
        old_voice = holder['voice']
        if old_voice not in voice_cache:
            new_voice, error = translate_voice(session_id, old_voice)
            if error is not None:
                return error
            voice_cache[old_voice] = new_voice
        if voice_cache[old_voice] != old_voice:
            holder['voice'] = voice_cache[old_voice]
            is_voice_changed = True
    if is_voice_changed:
        blocks_current['blocks'] = blocks
        session['blocks_current'] = blocks_current
        save_db_blocks(session_id)
    return None

def translate_session_voice(session_id:str)->str|None:
    # the session voice in the XTTS language (translate_voice()), and the ebooks of a directory read with it
    session = context.get_session(session_id)
    if not (session and session.get('id', False)):
        return None
    voice = session.get('voice')
    translated, error = translate_voice(session_id, voice)
    if error is not None:
        return error
    if translated != voice:
        session['voice'] = translated
        voice_map = dict(session.get('voice_map') or {})
        if voice in voice_map.values():
            session['voice_map'] = {ebook: (translated if ebook_voice == voice else ebook_voice) for ebook, ebook_voice in voice_map.items()}
    return None

def cleanup_models_cache(session_id:str|None=None)->None:
    # frees the models no session uses. session_id: this one is done with its own (TTS engine, voice conversion, stanza), they
    # go too unless another session has the same
    try:
        active_models = {
            cache
            for key, session in context.sessions.items() if key != session_id
            for cache in (session.get('model_cache'), session.get('model_zs_cache'), session.get('stanza_cache'))
            if cache is not None
        }
        for key in list(loaded_tts.keys()):
            if key not in active_models:
                cached = loaded_tts.pop(key, None)
                if isinstance(cached, SubprocessPipe):
                    # persistent worker: its model and VRAM belong to the child process
                    cached.stop()
                cached = None
        gc.collect()
        if sys.platform == 'linux':
            # return freed pages to the OS: on jetson unified memory glibc's
            # retained arena counts against the same pool CUDA allocates from.
            try:
                import ctypes
                ctypes.CDLL('libc.so.6').malloc_trim(0)
            except Exception:
                pass
        # gc drops the python refs, but the caching allocator keeps the freed blocks
        # reserved: without this the next conversion sees allocated ~14MB against
        # reserved ~4GB, and vram_dict reports driver-free so it looks fully used.
        try:
            import torch
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
                torch.cuda.ipc_collect()
        except Exception:
            pass
    except Exception as e:
        error = f"cleanup_models_cache() error: {e}"
        print(error)

def alert_text(msg:str)->str:
    # terminal form of an alert written for the GUI (headless mode, logs): <br/> as new lines, <a href="url">text</a>
    # as "text (url)"
    return re.sub(r'<a\s+href="([^"]*)"[^>]*>(.*?)</a>', r'\2 (\1)', msg).replace('<br/>', '\n')

def show_alert(session_id:str|None, state:dict|None)->None:
    if state is not None:
        if state.get('msg'):
            print(alert_text(state['msg']))
            if session_id is not None:
                session = context.get_session(session_id)
                if session.get('is_gui_process'):
                    if isinstance(state, dict):
                        if state['type'] is not None:
                            if state['type'] == 'error':
                                raise gr.Error(state['msg'])
                            elif state['type'] == 'warning':
                                gr.Warning(state['msg'])
                            elif state['type'] == 'info':
                                gr.Info(state['msg'])
                            elif state['type'] == 'success':
                                gr.Success(state['msg'])

def alert_vc_cpu(session_id:str, session:DictProxy, voice:str|None)->None:
    # a voice other than Internal on CPU, for an engine that converts it (tts_engines_with_vc): kNN-VC runs on every
    # sentence and the cloned voice loses quality. Told when the voice or the device changes in the GUI, at the start of a
    # headless conversion, and again by TTSUtils._alert_vc() at the first converted sentence. As the engines decide: not
    # for their own speakers, a custom model's voice file (headless: the model still its zip, named as its folder will
    # be), nor KittenTTS 2 (clones it itself)
    engine = session.get('tts_engine')
    if voice is None or session.get('device') != devices['CPU']['proc'] or engine not in tts_engines_with_vc:
        return
    custom_model = session.get('custom_model')
    if custom_model is None and Path(voice).stem in default_engine_settings[engine].get('voices', {}):
        return
    if custom_model is not None and Path(voice).stem in (os.path.basename(custom_model), Path(custom_model).stem):
        return
    if engine == TTS_ENGINES['KITTEN_TTS']:
        language = session['translate'] if session.get('translate_enabled') and session.get('translate') else session.get('language')
        checkpoint = load_engine_presets(engine).get(session.get('fine_tuned'), {}).get('checkpoints', {}).get(language)
        if checkpoint is None or checkpoint['family'] == 'kitten2':
            return
    msg = legends['msg_vc_knnvc_degraded'].format(engine=engine, vc_model=default_vc_model_cpu.rsplit('/', 1)[-1], internal=legends['gr_voice_list_default'])
    show_alert(session_id, {'type': 'warning', 'msg': msg})

def exception_alert(session_id:str|None, error:str|None)->None:
    if error is not None:
        print(alert_text(error))
        bug_reporter.report(alert_text(error), context.get_session(session_id) if session_id is not None and context is not None else None)
        if session_id is not None:
            session = context.get_session(session_id)
            if session and session.get('id', False):
                session['status'] = status_tags['READY']
                if session['is_gui_process']:
                    raise gr.Error(error)

def is_ipv6_literal(host:str)->bool:
    try:
        return isinstance(ipaddress.ip_address(host.strip('[]')), ipaddress.IPv6Address)
    except ValueError:
        return False

def proxy_env_error()->str|None:
    # validate the *_proxy env vars before anything imports httpx/gradio. gradio's processing_utils builds an
    # httpx.Client at import time, whose default mounts parse every proxy pattern: a bracketed ipv6 literal
    # without port ('http://[::1]') parses there as port ':1]' and raised an uncaught InvalidURL that killed
    # app.py at import. Wrap bare ipv6 hosts in brackets, reject what stays invalid with a clear message
    candidates = {f'{s}_{d}': v for s in ('http', 'https', 'all') for d in ('proxy', 'PROXY')
                  for v in [os.environ.get(f'{s}_{d}', '')] if v}
    for name, value in candidates.items():
        cleaned = sanitize_proxy_url(value)
        scheme, sep, rest = cleaned.partition('://')
        _, _, hostport = rest.rpartition('@')
        hostport = hostport.split('/')[0].split('?')[0].split('#')[0]
        if not sep or scheme not in ('http', 'https', 'socks5', 'socks5h') or not hostport_valid(hostport):
            return legends['error_invalid_proxy'].format(scheme=name, value=value)
        if cleaned != value:
            os.environ[name] = cleaned
    return None

def sanitize_proxy_url(value:str)->str:
    value = value.strip()
    if '://' not in value:
        value = f'http://{value}'
    scheme, sep, rest = value.partition('://')
    if not sep:
        return value
    creds, _, hostport = rest.rpartition('@')
    prefix = f'{scheme}://{creds + "@" if creds else ""}'
    tail = ''
    for delim in ('/', '?', '#'):
        i = hostport.find(delim)
        if i != -1:
            tail = hostport[i:] + tail
            hostport = hostport[:i]
    rebuild = lambda hp: f'{prefix}{hp}{tail}'
    if hostport.startswith('['):
        return rebuild(hostport)  # already bracketed
    host, colon, port = hostport.rpartition(':')
    if colon and port.isdigit():
        return rebuild(f'[{host}]:{port}') if is_ipv6_literal(host) else rebuild(hostport)
    if is_ipv6_literal(hostport):
        return rebuild(f'[{hostport}]')
    return rebuild(hostport)

def hostport_valid(hostport:str)->bool:
    # httpx URLPattern/normalize_port form: host[:port], an ipv6 literal wrapped in brackets
    if not hostport:
        return False
    if hostport.startswith('['):
        host, sep, rest = hostport[1:].partition(']')
        if not sep or not re.fullmatch(r'[0-9A-Fa-f:.%]+', host):
            return False
        return rest == '' or (rest.startswith(':') and rest[1:].isdigit() and 0 < int(rest[1:]) <= 65535)
    host, colon, port = hostport.rpartition(':')
    if colon:
        if ':' in host or not port.isdigit() or not 0 < int(port) <= 65535:
            return False
    elif ':' in hostport:
        return False
    return bool(host)

def get_all_ip_addresses()->list:
    ip_addresses = []
    for interface, addresses in psutil.net_if_addrs().items():
        for address in addresses:
            if address.family in [socket.AF_INET, socket.AF_INET6]:
                ip_addresses.append(address.address)
    return ip_addresses

def get_os_proxy_bypass()->list:
    # the OS proxy bypass list (Windows ProxyOverride, macOS exceptions) in no_proxy form: urllib applies it only while no
    # *_proxy env var is set, httpx never. 192.168.* / 169.254/16 -> ipv4 cidr (requests honors it, httpx skips it),
    # *.corp.com -> .corp.com. <local> (dotless hosts) has no no_proxy form; an ipv6 network makes every httpx client raise
    entries = []
    try:
        if sys.platform == 'win32':
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Internet Settings') as key:
                entries = str(winreg.QueryValueEx(key, 'ProxyOverride')[0]).split(';')
        elif sys.platform == 'darwin':
            from _scproxy import _get_proxy_settings
            entries = list(_get_proxy_settings().get('exceptions', []))
    except (OSError, ImportError):
        return []
    hosts = []
    for entry in [entry.strip() for entry in entries if entry.strip()]:
        if entry.startswith('*.') and '*' not in entry[2:]:
            hosts.append(entry[1:])
        elif ':' not in entry and (entry.endswith('.*') or '/' in entry):
            prefix, _, bits = entry.removesuffix('.*').partition('/')
            octets = prefix.split('.')
            try:
                hosts.append(str(ipaddress.IPv4Network(f"{'.'.join(octets + ['0'] * (4 - len(octets)))}/{bits or 8 * len(octets)}", strict=False)))
            except ValueError:
                pass
        elif '*' not in entry and '<' not in entry and '/' not in entry:
            hosts.append(entry)
    return hosts

def set_no_proxy(hosts:list)->None:
    # any *_proxy env var makes urllib/requests/httpx stop reading the OS proxy (Windows registry, macOS settings): a
    # system proxy (Clash, v2rayN...) was dropped for HF downloads and pip once no_proxy got set. Carry it, and its
    # bypass list, over to the env first. Merge, a user no_proxy (internal hosts) was overwritten.
    # Every host in httpx form (no_proxy_host): a Windows ProxyOverride [::1] made each later httpx client raise
    no_proxy = [host for host in [no_proxy_host(entry) for entry in os.environ.get('no_proxy', os.environ.get('NO_PROXY', '')).split(',')] if host]
    if not any(scheme in urllib.request.getproxies_environment() for scheme in ['http', 'https', 'all']):
        os_proxies = urllib.request.getproxies()
        for scheme in ['http', 'https']:
            if os_proxies.get(scheme):
                os.environ[f'{scheme}_proxy'] = os.environ[f'{scheme.upper()}_PROXY'] = os_proxies[scheme]
        if os_proxies.get('http') or os_proxies.get('https'):
            hosts = [*get_os_proxy_bypass(), *hosts]
    for host in [no_proxy_host(entry) for entry in hosts]:
        if host and host not in no_proxy:
            no_proxy.append(host)
    os.environ['no_proxy'] = os.environ['NO_PROXY'] = ','.join(no_proxy)
