"""Fault controls for the DATA validator. No C# behavior or syntax is simulated."""
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def run_validator(root: Path, *arguments: str):
    result = subprocess.run([sys.executable, str(root / 'tools/validate.py'), *arguments],
                            capture_output=True, text=True, timeout=30)
    return result, json.loads(result.stdout)


def test_unmodified_data_passes():
    process, report = run_validator(ROOT)
    assert process.returncode == 0, process.stderr + process.stdout
    assert report['status'] == 'passed'
    assert 'csharp_execution' in report['not_performed_by_this_validator']
    assert report['errors'] == []


@pytest.mark.parametrize('mutation,diagnostic', [
    ('guid', 'wrong catalog GUID'),
    ('assembly', 'wrong assembly identity'),
    ('version', 'wrong/missing BepInPlugin version'),
    ('translated_version', 'installed version differs in translation'),
    ('helper', 'wrong display helper identity'),
    ('helper_null', '$.codeAssembly'),
    ('helper_empty', '$.codeAssembly'),
    ('single_line_type', '$.patterns[0].singleLine'),
    ('single_line_break', 'single-line pattern contains line breaks'),
    ('markup', 'markup'),
    ('missing_key', 'mismatched English/Russian key sets'),
    ('missing_english_key', 'mismatched English/Russian key sets'),
    ('named_placeholder', 'placeholder/markup mismatch'),
    ('duplicate_json_key', 'duplicate JSON key'),
    ('invalid_json', 'invalid JSON catalog'),
    ('cllc_template', '$.cllc.genderedCreatureTranslations.m'),
    ('cllc_gender', 'CLLC gender without a nameplate template'),
    # Caught by tools/catalog.schema.json: before it, a misspelt section silently dropped its texts.
    ('unknown_section', "'rawText' was unexpected"),
    ('null_section', '$.texts'),
    ('empty_value', 'should be non-empty'),
    ('idol_target', 'name alias must use its corresponding full-name key'),
    ('idol_source', '$.nameAliases'),
    ('idol_missing', 'name alias has no full-name words'),
    ('idol_recursive', 'name alias words must be plain full names'),
    ('idol_overlap', 'name alias duplicates raw text'),
    ('idol_ordinary_tokens', 'placeholder/markup mismatch'),
    ('idol_owner', 'name aliases belong to the Valheim game catalog'),
    ('composed_bare_container', 'composed pattern at a shared site without fixed text'),
    ('composed_text_conflict', 'composed text differs from the module text'),
    ('composed_argument', "'anything' does not match"),
    ('composed_no_site', '$.composed[0]'),
    ('composed_item_own_site', 'composed item filter outside game sites'),
    ('composed_item_tokens', 'item description text with tokens or markup'),
])
def test_real_data_mutation_is_detected(tmp_path, mutation, diagnostic):
    root = tmp_path / 'subject'
    # .git and .cache hold release-kit state; its temporary directory, and so tmp_path,
    # can be inside .git, which would make the copy contain itself.
    shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('.git', '.cache', '.private', 'tmp', 'bin', 'obj', 'artifacts', 'evidence', '__pycache__', '.pytest_cache'))
    name = 'BetterArchery' if mutation == 'markup' else 'StructureTweaks'
    if mutation in ('missing_key', 'missing_english_key', 'empty_value'):
        name = 'Warfare'
    elif mutation == 'named_placeholder':
        name = 'InventorySlots'
    elif mutation.startswith('cllc'):
        name = 'CreatureLevelControl'
    elif mutation.startswith('helper') or mutation.startswith('single_line'):
        name = 'ConditionalConfigSync'
    elif mutation.startswith('idol_'):
        name = 'Valheim'
    elif mutation.startswith('composed_item') or mutation == 'translated_version':
        name = 'More_World_Locations_AIO'
    elif mutation.startswith('composed_'):
        name = 'DynamicStorageMaterials'
    path = root / 'catalog' / ('tolmach-' + name + '.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    if mutation == 'guid':
        data['guids'][0] = 'deliberately.wrong.guid'
    elif mutation == 'assembly':
        data['assembly'] = 'Deliberately.Wrong.Assembly'
    elif mutation == 'version':
        data['pluginVersion'] = '99.0.0'
    elif mutation == 'translated_version':
        values = next(rule['values'] for rule in data['literals'] if any(' Installed: ' in en for en in rule['values']))
        key = next(en for en in values if ' Installed: ' in en)
        values[key] = 'Установлена версия 99.0.0'
    elif mutation == 'helper':
        data['codeAssembly'] = 'Deliberately.Wrong.Helper'
    elif mutation == 'helper_null':
        data['codeAssembly'] = None
    elif mutation == 'helper_empty':
        data['codeAssembly'] = ''
    elif mutation == 'single_line_type':
        data['patterns'][0]['singleLine'] = 'true'
    elif mutation == 'single_line_break':
        data['patterns'][0]['source'] += '\n'
    elif mutation == 'markup':
        pattern = next(p for p in data['patterns'] if '</size>' in p['target'])
        pattern['target'] = pattern['target'].replace('</size>', '', 1)
    elif mutation == 'missing_key':
        del data['words'][next(iter(data['words']))]
    elif mutation == 'missing_english_key':
        del data['englishWords'][next(iter(data['englishWords']))]
    elif mutation == 'named_placeholder':
        key = next(k for k, value in data['englishWords'].items() if value == 'Delete {item}?')
        data['words'][key] = 'Удалить предмет?'
    elif mutation == 'cllc_template':
        data['cllc']['genderedCreatureTranslations']['m'] = '{name}[ ]'
    elif mutation == 'cllc_gender':
        data['cllc']['creatureGender']['Troll'] = 'x'
    elif mutation == 'unknown_section':
        data['rawText'] = {}
    elif mutation == 'null_section':
        data['texts'] = None
    elif mutation == 'empty_value':
        data['words'][next(iter(data['words']))] = ''
    elif mutation.startswith('idol_'):
        source = '$item_upgrader_tier0 $item_upgrader_weapon $item_upgrader_name'
        key = data['nameAliases'][source][1:]
        if mutation == 'idol_target':
            data['nameAliases'][source] = '$tolmach_idol_7_armor'
        elif mutation == 'idol_source':
            data['nameAliases'][source.replace('tier0', 'tier8')] = data['nameAliases'].pop(source)
        elif mutation == 'idol_missing':
            del data['words'][key]
            del data['englishWords'][key]
        elif mutation == 'idol_recursive':
            data['words'][key] = source
        elif mutation in ('idol_overlap', 'idol_ordinary_tokens'):
            data.setdefault('rawTexts', {})[source] = data['words'][key]
        elif mutation == 'idol_owner':
            data['id'] = 'Other'
    elif mutation == 'composed_bare_container':
        rule = next(r for r in data['composed'] if r.get('containerOwners'))
        rule['patterns'][0]['source'] = '{0}'
        rule['patterns'][0]['target'] = '{0}'
    elif mutation == 'composed_text_conflict':
        rule = next(r for r in data['composed'] if r.get('sites'))
        source = next(iter(data['texts']))
        rule['texts'][source] = data['texts'][source] + ' (другое)'
    elif mutation == 'composed_argument':
        data['composed'][0]['patterns'][0]['arguments']['0'] = 'anything'
    elif mutation == 'composed_no_site':
        data['composed'][0].pop('sites')
    elif mutation.startswith('composed_item'):
        rule = next(r for r in data['composed'] if r.get('items'))
        if mutation == 'composed_item_own_site':
            rule['sites'].append({'type': 'Forbidden_Catacombs.AltarDoor', 'method': 'GetHoverText'})
        else:
            rule['texts']['$item_cryptkey_description'] = 'Ключ: $item_cryptkey'
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    if mutation == 'duplicate_json_key':
        path.write_text(path.read_text(encoding='utf-8').replace('"id":', '"id": "duplicate", "id":', 1), encoding='utf-8')
    elif mutation == 'invalid_json':
        path.write_text('{"id":', encoding='utf-8')
    process, report = run_validator(root)
    assert process.returncode == 1, process.stderr + process.stdout
    assert any(diagnostic in error for error in report['errors']), report


@pytest.mark.parametrize('module_id', ['ExpertExplorer', 'Norsemen'])
@pytest.mark.parametrize('broken_catalog', ['invalid_json', 'invalid_shape', 'missing'])
def test_incomplete_catalogs_with_evidence_keep_structured_report(tmp_path, module_id, broken_catalog):
    root = tmp_path / 'subject'
    shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('.git', '.cache', '.private', 'tmp', 'bin', 'obj', 'artifacts', 'evidence', '__pycache__', '.pytest_cache'))
    path = root / 'catalog' / ('tolmach-' + module_id + '.json')
    if broken_catalog == 'missing':
        path.unlink()
        diagnostic = 'Binding snapshot/module set mismatch'
    else:
        path.write_text('{"id":' if broken_catalog == 'invalid_json' else 'null', encoding='utf-8')
        diagnostic = 'invalid JSON catalog' if broken_catalog == 'invalid_json' else 'does not match'
    evidence = tmp_path / 'archive'
    (evidence / 'localization').mkdir(parents=True)
    (evidence / 'localization/coverage.json').write_text('{"rows": []}', encoding='utf-8')
    process, report = run_validator(root, '--evidence', str(evidence))
    assert process.returncode == 1, process.stderr + process.stdout
    assert report['status'] == 'failed'
    assert any(diagnostic in error for error in report['errors']), report
    assert any('catalog set is incomplete or invalid' in item for item in report['skipped']), report
    assert 'Traceback' not in process.stderr


@pytest.mark.parametrize('native_change', [None, 'wrong_value', 'missing_key', 'unexpected_key', 'wrong_cart', 'missing_cart'])
def test_game_words_match_both_resources_and_exclude_only_aliases(native_change, tmp_path):
    spec = importlib.util.spec_from_file_location('tolmach_validator', ROOT / 'tools/validate.py')
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    captions = tmp_path / 'localization_captions.csv'
    captions.write_text(',English,Russian\ncaption_groaning,groans,\nsfx_arrow_hit,Arrow hits,\n', encoding='utf-8')
    base = tmp_path / 'localization.csv'
    base.write_text(',English,Russian\nmsg_cart_use,Use,\nother,Not a caption,\n', encoding='utf-8')
    resource = {'caption_groaning': 'groans', 'sfx_arrow_hit': 'Arrow hits', 'msg_cart_use': 'Use'}
    module = {
        'englishWords': dict(resource, tolmach_idol_0_weapon='Wooden weapon idol'),
        'nameAliases': {
            '$item_upgrader_tier0 $item_upgrader_weapon $item_upgrader_name': '$tolmach_idol_0_weapon'
        }
    }
    if native_change == 'wrong_value':
        module['englishWords']['caption_groaning'] = 'incorrect'
    elif native_change == 'missing_key':
        del module['englishWords']['sfx_arrow_hit']
    elif native_change == 'unexpected_key':
        module['englishWords']['unexpected_caption'] = 'Unexpected caption'
    elif native_change == 'wrong_cart':
        module['englishWords']['msg_cart_use'] = 'Wrong'
    elif native_change == 'missing_cart':
        del module['englishWords']['msg_cart_use']
    validator.check_game_words(module, captions, base)
    assert bool(validator.errors) is (native_change is not None)
