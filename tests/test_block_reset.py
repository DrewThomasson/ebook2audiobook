"""Exercise chapter reset and persistence without starting Gradio or a TTS engine."""
import ast
import os
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_functions(relative_path, names, namespace):
    tree = ast.parse((ROOT / relative_path).read_bytes())
    functions = [node for node in ast.walk(tree)
                 if isinstance(node, ast.FunctionDef) and node.name in names]
    if len(functions) != len(names):
        raise AssertionError(f"Expected one definition for each of {names}")
    exec(compile(ast.Module(body=functions, type_ignores=[]), relative_path, 'exec'), namespace)
    return tree


class BlockResetTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        original = [
            {'id': f'block-{index}', 'text': f'Original {index}', 'keep': True}
            for index in range(31)
        ]
        current = [dict(block, text=f'Edited {index}') for index, block in enumerate(original)]
        self.original = original
        self.session = {
            'id': 'test', 'status': 'edit', 'blocks_orig': {'blocks': list(original)},
            'blocks_current': {'blocks': current, 'page': 0},
            'blocks_current_db': str(Path(directory.name) / 'current.db'),
        }
        self.namespace = {
            'context': SimpleNamespace(get_session=lambda _: self.session),
            'gr': SimpleNamespace(update=lambda **values: values),
            'os': os, 'sqlite3': sqlite3, 'page_size': 15, 'voice_options': [],
            'status_tags': {'EDIT': 'edit', 'READY': 'ready'},
            'legends': {'block_label': 'Block {idx}', 'gr_blocks_header': '{start}–{end} of {total}'},
            '_block_voice_file': lambda _: None, '_update_gr_audiobook_list': lambda _: None,
            'exception_alert': lambda *values: self.fail(values),
        }
        load_functions('lib/core.py', {'create_db_blocks', 'save_db_blocks', 'load_db_blocks', 'save_db_stamp'}, self.namespace)
        tree = load_functions('lib/gradio.py', {
            '_populate_page', '_click_reset_block', '_collect_page', '_navigate_page',
            '_navigate', '_change_current_blocks', '_click_gr_blocks_cancel_btn',
        }, self.namespace)
        registration, = [
            call for call in ast.walk(tree) if isinstance(call, ast.Call)
            and isinstance(call.func, ast.Attribute) and call.func.attr == 'click'
            and isinstance(call.func.value, ast.Name) and call.func.value.id == 'acc_reset_btn'
        ]
        self.handler = next(kw.value for kw in registration.keywords if kw.arg == 'fn')
        self.input_names = [node.id for node in next(kw.value.elts for kw in registration.keywords if kw.arg == 'inputs')]
        self.namespace['save_db_blocks']('test')

    def inputs(self, page, replacement=None):
        rows = self.session['blocks_current']['blocks'][page * 15:(page + 1) * 15]
        texts = [block['text'] for block in rows]
        if replacement is not None:
            texts[0] = replacement
        return ([False] * 15, *([True] * 15), *([None] * 15), *texts)

    def navigate(self, page, direction):
        blocks = self.session['blocks_current']['blocks']
        changes, new_page, *_ = self.namespace['_navigate_page'](
            'test', page, blocks, direction, *self.inputs(page),
        )
        self.session['blocks_current']['blocks'] = changes
        return new_page

    def reset(self, block_id, slot=0, page=0):
        callback = eval(compile(ast.Expression(self.handler), '<reset registration>', 'eval'),
                        {**self.namespace, 'i': slot})
        values = {'gr_session': 'test', 'acc_block_id': block_id, 'gr_blocks_page': page}
        return callback(*(values[name] for name in self.input_names))

    def test_reset_later_block_then_close_and_reload(self):
        page = self.navigate(0, 1)
        self.assertEqual(page, 1)
        data = self.session['blocks_current']['blocks']
        rendered = self.namespace['_populate_page']('test', page, data)
        self.assertEqual(rendered[0]['label'], 'Block 15')
        if 'acc_block_id' in self.input_names:
            self.assertEqual(rendered[5]['value'], 'block-15')
        result = self.reset('block-15', page=page)
        self.assertEqual(result, {'value': 'Original 15'})
        self.namespace['_click_gr_blocks_cancel_btn']('test', page, data, *self.inputs(page, result['value']))
        blocks = self.namespace['load_db_blocks'](self.session['blocks_current_db'])['blocks']
        self.assertEqual((blocks[15]['id'], blocks[15]['text']), ('block-15', 'Original 15'))
        self.assertEqual([blocks[i]['text'] for i in (0, 14, 16)], ['Edited 0', 'Edited 14', 'Edited 16'])

    def test_original_order_does_not_define_block_identity(self):
        self.assertEqual(self.navigate(0, 1), 1)
        self.session['blocks_orig']['blocks'].reverse()
        self.assertEqual(self.reset('block-15', page=1), {'value': 'Original 15'})

    def test_stale_click_and_hidden_slot_are_ignored(self):
        self.assertEqual(self.navigate(0, 1), 1)
        self.assertEqual(self.reset('block-0', page=0), {})
        self.assertEqual(self.navigate(1, 1), 2)
        self.assertEqual(self.reset('', slot=1, page=2), {})
        self.assertEqual(self.reset('block-29', page=2), {})
        self.assertEqual(self.reset('block-30', page=2), {'value': 'Original 30'})
        self.session['blocks_orig']['blocks'].append(self.original[30])
        self.assertEqual(self.reset('block-30', page=2), {})
        self.session['status'] = 'ready'
        self.assertEqual(self.reset('block-30', page=2), {})


if __name__ == '__main__':
    unittest.main()
