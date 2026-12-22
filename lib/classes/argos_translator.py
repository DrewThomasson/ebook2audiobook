import os, time, threading, regex as re

from typing import Any

from lib.conf import models_dir

# importing argostranslate.settings creates its data folder, XDG_DATA_HOME/argos-translate else ~/.local/share/argos-translate:
# models/argos-translate here, beside its packages (ARGOS_PACKAGES_DIR) and config (XDG_CONFIG_HOME), not the user profile,
# which a security program or a broken ACL may refuse (PermissionError [WinError 5] at the start of e2a). For this import
# only: on Linux and macOS uv keeps its pythons in XDG_DATA_HOME, the engine venvs would install them again in models/
xdg_data_home = os.environ.get('XDG_DATA_HOME')
os.environ['XDG_DATA_HOME'] = models_dir
try:
    import argostranslate.package, argostranslate.translate, argostranslate.settings
finally:
    if xdg_data_home is None:
        os.environ.pop('XDG_DATA_HOME', None)
    else:
        os.environ['XDG_DATA_HOME'] = xdg_data_home
# the package index lives beside the packages in models/argos-translate (argos defaults to ~/.local/share), so a copied
# or offline models folder still lists its pairs; offline, update_package_index() only logs and keeps this file
argostranslate.settings.local_package_index = argostranslate.settings.package_data_dir.parent / 'index.json'

from iso639 import Lang
from lib.classes.models_storage import models_retry, models_used
from lib.conf_lang import language_mapping
from lib.lang import legends

# NOTE: argostranslate API requires iso639-1 (2 letters) codes.
# All public methods here accept/return iso639-3 except where explicitly named *_iso1.


class ArgosTranslator:

    _index_lock = threading.Lock()
    _index_updated:bool = False

    _pair_locks:dict[str, threading.Lock] = {}
    _pair_locks_guard = threading.Lock()

    def __init__(self, neural_machine:str='argostranslate')->None:
        self.neural_machine = neural_machine
        self.translation = None
        self.source_lang_iso1 = None
        self.target_lang_iso1 = None

    @classmethod
    def ensure_index(cls)->None:
        with cls._index_lock:
            if not cls._index_updated:
                argostranslate.package.update_package_index()
                cls._index_updated = True

    @classmethod
    def get_pair_lock(cls, source_iso1:str, target_iso1:str)->threading.Lock:
        key = f'{source_iso1}->{target_iso1}'
        with cls._pair_locks_guard:
            lock = cls._pair_locks.get(key)
            if lock is None:
                lock = threading.Lock()
                cls._pair_locks[key] = lock
            return lock

    @staticmethod
    def get_language_iso3(lang_iso1:str)->str:
        try:
            ld = Lang(lang_iso1)
            if ld:
                return ld.pt3
        except Exception:
            pass
        return lang_iso1

    @staticmethod
    def get_language_iso1(lang_iso3:str)->str|None:
        try:
            ld = Lang(lang_iso3)
            if ld:
                return ld.pt1 or None
        except Exception:
            pass
        return None

    @staticmethod
    def is_pair_installed(from_iso1:str, to_iso1:str)->bool:
        try:
            for pkg in argostranslate.package.get_installed_packages():
                if pkg.from_code == from_iso1 and pkg.to_code == to_iso1:
                    return True
            return False
        except Exception:
            return False

    def get_all_sources_iso1(self)->list[str]:
        self.ensure_index()
        pkgs = argostranslate.package.get_available_packages()
        return sorted(set(p.from_code for p in pkgs))

    def get_target_options(self, source_iso3:str)->list[tuple[str, str]]:
        source_iso1 = self.get_language_iso1(source_iso3)
        if not source_iso1:
            return []
        self.ensure_index()
        pkgs = argostranslate.package.get_available_packages()
        # Direct targets
        direct = {p.to_code for p in pkgs if p.from_code == source_iso1}
        reachable = set(direct)
        # English-pivot: if source->en exists, add all en->* targets
        if source_iso1 != 'en' and 'en' in direct:
            en_targets = {p.to_code for p in pkgs if p.from_code == 'en'}
            reachable |= en_targets
        reachable.discard(source_iso1)
        options:list[tuple[str, str]] = []
        for iso1 in reachable:
            iso3 = self.get_language_iso3(iso1)
            if iso3 == source_iso3 or iso3 not in language_mapping:
                continue
            details = language_mapping[iso3]
            label = (
                f"{details['name']} - {details['native_name']}"
                if details['name'] != details['native_name']
                else details['name']
            )
            options.append((label, iso3))
        options.sort(key=lambda o: o[0])
        return options

    def build_translation(self, source_iso1:str, target_iso1:str, timeout:float = 60.0)->object|None:
        started = time.monotonic()
        while True:
            try:
                installed = argostranslate.translate.get_installed_languages()
                # Map codes to language objects
                src_lang = next((l for l in installed if l.code == source_iso1), None)
                tgt_lang = next((l for l in installed if l.code == target_iso1), None)
                en_lang = next((l for l in installed if l.code == 'en'), None)
                if src_lang is None or tgt_lang is None:
                    pass 
                elif src_lang is not None and tgt_lang is not None:
                    # 1. Try direct translation
                    translation = src_lang.get_translation(tgt_lang)
                    if translation is not None:
                        return translation
                    # 2. Try English Pivot Manually
                    # If direct fails but we have English, check if pivot path exists
                    if en_lang is not None and source_iso1 != 'en' and target_iso1 != 'en':
                        trans_src_en = src_lang.get_translation(en_lang)
                        trans_en_tgt = en_lang.get_translation(tgt_lang)
                        if trans_src_en is not None and trans_en_tgt is not None:
                            # Create a custom pivot translator object
                            class PivotTranslation:
                                def __init__(self, t1, t2):
                                    self.t1 = t1
                                    self.t2 = t2
                                def translate(self, text):
                                    return self.t2.translate(self.t1.translate(text))
                            return PivotTranslation(trans_src_en, trans_en_tgt)
            except Exception as e:
                error = f'build_translation() retry error: {e}'
                print(error)
            elapsed = time.monotonic() - started
            if elapsed >= timeout:
                break
            time.sleep(1.0)
        return None

    @staticmethod
    def install(pkg:Any)->None:
        # pkg downloaded and installed, again when it fills the models drive and removing the unused models made room:
        # what the failed round wrote goes first (argos takes any existing .argosmodel for a complete download and any
        # folder of its packages for an installed package)
        models_retry(lambda: argostranslate.package.install_from_path(pkg.download()), str(argostranslate.settings.package_data_dir), f'argos {pkg.from_code}→{pkg.to_code}')

    @staticmethod
    def stamp_used(source_iso1:str, target_iso1:str)->None:
        # the installed packages of the pair (its English pivot too) stamped as used: never removed to make room while e2a
        # translates with them
        pairs = {(source_iso1, target_iso1), (source_iso1, 'en'), ('en', target_iso1)}
        try:
            models_used(*[pkg.package_path for pkg in argostranslate.package.get_installed_packages() if (pkg.from_code, pkg.to_code) in pairs])
        except Exception:
            pass

    def download_and_install(self, source_iso1:str, target_iso1:str)->tuple[str|None, bool]:
        try:
            pair_lock = self.get_pair_lock(source_iso1, target_iso1)
            with pair_lock:
                self.ensure_index()
                available = argostranslate.package.get_available_packages()
                # Check direct package
                direct_pkg = next(
                    (
                        p
                        for p in available
                        if p.from_code == source_iso1 and p.to_code == target_iso1
                    ),
                    None,
                )
                if direct_pkg is not None:
                    if not self.is_pair_installed(source_iso1, target_iso1):
                        print(legends['msg_argos_downloading'].format(src=source_iso1, dst=target_iso1))
                        self.install(direct_pkg)
                        msg = legends['msg_argos_installed'].format(src=source_iso1, dst=target_iso1)
                        print(msg)
                    return None, True
                # English-pivot fallback
                if source_iso1 != 'en' and target_iso1 != 'en':
                    src_to_en = next(
                        (
                            p
                            for p in available
                            if p.from_code == source_iso1 and p.to_code == 'en'
                        ),
                        None,
                    )
                    en_to_tgt = next(
                        (
                            p
                            for p in available
                            if p.from_code == 'en' and p.to_code == target_iso1
                        ),
                        None,
                    )
                    if src_to_en is not None and en_to_tgt is not None:
                        print(legends['msg_argos_pivot_none'].format(src=source_iso1, dst=target_iso1))
                        if not self.is_pair_installed(source_iso1, 'en'):
                            msg = legends['msg_argos_downloading'].format(src=source_iso1, dst='en')
                            print(msg)
                            self.install(src_to_en)
                            msg = legends['msg_argos_installed'].format(src=source_iso1, dst='en')
                            print(msg)
                        if not self.is_pair_installed('en', target_iso1):
                            msg = legends['msg_argos_downloading'].format(src='en', dst=target_iso1)
                            print(msg)
                            self.install(en_to_tgt)
                            msg = legends['msg_argos_installed'].format(src='en', dst=target_iso1)
                            print(msg)
                        msg = legends['msg_argos_pivot_ready'].format(src=source_iso1, dst=target_iso1)
                        print(msg)
                        return None, True

                error = legends['error_argos_no_package'].format(src=source_iso1, dst=target_iso1)
                return error, False
        except Exception as e:
            error = f'ArgosTranslator.download_and_install() error: {e}'
            return error, False

    def start(self, source_iso1:str, target_iso1:str)->tuple[str|None, bool]:
        try:
            if self.neural_machine != 'argostranslate':
                return legends['error_argos_machine_unsupported'].format(machine=self.neural_machine), False
            self.stamp_used(source_iso1, target_iso1)
            error, ok = self.download_and_install(source_iso1, target_iso1)
            if not ok:
                return error, False
            translation = self.build_translation(source_iso1, target_iso1, timeout=60.0)
            if translation is None:
                error = legends['error_argos_no_path'].format(src=source_iso1, dst=target_iso1)
                return error, False
            self.stamp_used(source_iso1, target_iso1)
            self.translation = translation
            self.source_lang_iso1 = source_iso1
            self.target_lang_iso1 = target_iso1
            return None, True
        except Exception as e:
            error = f'ArgosTranslator.start() error: {e}'
            return error, False

    def process(self, text:str)->tuple[str, bool]:
        try:
            if not text or not text.strip():
                return text, True
            if self.translation is None:
                return 'ArgosTranslator.process() error: not started', False
            return self.translation.translate(text), True
        except Exception as e:
            error = f'ArgosTranslator.process() error: {e}'
            return error, False

    def translate(self, text:str, sml_pattern:re.Pattern|None)->tuple[str, bool]:
        try:
            if not text or not text.strip():
                return text, True
            if not sml_pattern:
                return self.process(text)

            parts:list[tuple[str, bool]] = []
            last_end = 0
            for m in sml_pattern.finditer(text):
                if m.start() > last_end:
                    parts.append((text[last_end : m.start()], False))
                parts.append((m.group(0), True))
                last_end = m.end()
            if last_end < len(text):
                parts.append((text[last_end:], False))

            buf:list[str] = []
            for part, is_sml in parts:
                if is_sml:
                    buf.append(part)
                else:
                    translated_part, ok = self.process(part)
                    if not ok:
                        return translated_part, False
                    buf.append(translated_part)

            return ''.join(buf), True
        except Exception as e:
            error = f'ArgosTranslator.translate() error: {e}'
            return error, False
