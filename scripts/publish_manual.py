# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Publish the bilingual DITA manual as PDF2/FOP, HTML5, roff and GNU Info."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote, urlsplit

if __package__:
    from ._local_output import reject_links
    from .build_man_pages import COMMANDS, render_topic
    from .manual_sources import (
        DECLARATIONS,
        LANGUAGES,
        ROOT,
        collect_topics,
        parse_xml,
        safe_source,
        source_target,
    )
else:
    from _local_output import reject_links
    from build_man_pages import COMMANDS, render_topic
    from manual_sources import (
        DECLARATIONS,
        LANGUAGES,
        ROOT,
        collect_topics,
        parse_xml,
        safe_source,
        source_target,
    )

REPOSITORY = 'https://github.com/steveprudhomme/gnuastrolist/blob/main/'
RENDER_RESOURCES = (
    'src/gnu_astrolist/data/fonts/DejaVuSans.ttf',
    'src/gnu_astrolist/data/fonts/DejaVuSans-Bold.ttf',
    'docs/publication/pdf/catalog.xml',
    'docs/publication/pdf/fo/attrs/custom.xsl',
    'docs/publication/html5/manual.css',
)


class PublicationError(RuntimeError):
    def __init__(self, report):
        self.report = report
        super().__init__('Publication incomplète : consulter publication.json et les journaux locaux')


def check_sources(root: Path) -> dict:
    """Check local XML, identifiers and resources, without fetching a DTD."""
    root = Path(root).absolute()
    counts = {}
    for language in LANGUAGES:
        topics = collect_topics(root, language)
        known = {topic.path: topic for topic in topics}
        for topic in topics:
            for element in topic.node.iter():
                href = element.get('href')
                if element.tag == 'image' and href and urlsplit(href).scheme:
                    raise ValueError('Les illustrations du manuel doivent être des ressources locales')
                if not href or urlsplit(href).scheme:
                    continue
                target = source_target(root, topic.path, href)
                safe_source(root, target)
                if element.tag == 'xref' and target in known:
                    ids = {item.get('id') for item in known[target].node.iter()}
                    if any(item not in ids for item in urlsplit(href).fragment.split('/') if item):
                        raise ValueError(f'Missing DITA reference: {topic.path}: {href}')
        counts[language] = len(topics)
    return {'xml_well_formed': True, 'topics': counts,
            'official_grammar_validation': 'separate_check_required'}


def _output(root: Path, output: Path) -> Path:
    root = root.absolute()
    output = output if output.is_absolute() else root / output
    reject_links(output)
    target = output.resolve()
    local = (root / 'local').resolve()
    if not target.is_relative_to(local) or target == local:
        raise ValueError('La sortie doit être un nouveau sous-dossier de local/')
    if target.exists():
        raise FileExistsError('Le dossier de sortie existe; choisir un nouveau nom')
    return target


def _commands(tools: dict | None) -> dict:
    tools = dict(tools or {})
    for name, fallback in (('dita', 'dita'), ('texi2any', 'texi2any')):
        command = tools.get(name)
        if command is None:
            found = shutil.which(fallback) or (shutil.which('makeinfo') if name == 'texi2any' else None)
            tools[name] = [found] if found else []
        elif not isinstance(command, list) or not all(isinstance(item, str) and item for item in command):
            raise ValueError(f'Préfixe de commande invalide : {name}')
    if 'java_home' in tools and not isinstance(tools['java_home'], str):
        raise ValueError('java_home doit être un chemin texte')
    return tools


def _run(command: list[str], arguments: list[str], cwd: Path, log: Path, environment: dict) -> None:
    if not command:
        raise FileNotFoundError('Générateur absent; configurer les outils de publication')
    # A batch launcher needs cmd.exe on Windows. list2cmdline quotes the trusted
    # executable and generated path arguments; no user shell fragment is accepted.
    invocation = command + arguments
    if (os.name == 'nt' and Path(command[0]).name.lower() == 'dita.bat'
            and len(command) == 1 and environment.get('JAVA_HOME')):
        # The standard batch file expands every JAR into cmd.exe's 8191-byte
        # command limit. Launch the same Ant entry point directly with Java.
        home = Path(command[0]).resolve().parent.parent
        java = Path(environment['JAVA_HOME']) / 'bin/java.exe'
        jars = sorted((home / 'lib').glob('*.jar')) + sorted((home / 'plugins').rglob('*.jar'))
        invocation = [str(java), '-Djava.awt.headless=true', '-Dcli.log-format=plain',
                      '-Dcli.color=false', f'-Dant.home={home}', f'-Ddita.dir={home}',
                      '-classpath', os.pathsep.join((str(home / 'lib/ant-launcher.jar'), str(home / 'config'))),
                      'org.apache.tools.ant.launch.Launcher', '-cp',
                      os.pathsep.join(str(path) for path in jars),
                      '-buildfile', str(home / 'build.xml'), '-main', 'org.dita.dost.invoker.Main', *arguments]
    elif os.name == 'nt' and Path(command[0]).suffix.lower() in {'.bat', '.cmd'}:
        if any(any(char in item for char in '&|<>^%!"\r\n') for item in invocation):
            raise ValueError('Caractère de shell interdit dans un argument batch')
        # Pass a complete native command line. Passing /c as a Python list
        # would escape its nested quotes again with backslashes for cmd.exe.
        invocation = (subprocess.list2cmdline([os.environ.get('COMSPEC', 'cmd.exe')])
                      + ' /d /s /c "' + subprocess.list2cmdline(invocation) + '"')
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open('w', encoding='utf-8', newline='\n') as stream:
        completed = subprocess.run(invocation, cwd=cwd, env=environment, stdout=stream,
                                   stderr=subprocess.STDOUT, check=False, timeout=600)
    if completed.returncode:
        raise RuntimeError(f'Générateur terminé avec le code {completed.returncode}; journal {log.name}')


def _snapshot(root: Path, stage: Path, language: str) -> Path:
    """Copy the publication snapshot; do not let tools rewrite editorial sources."""
    topics = collect_topics(root, language)
    published = {topic.path for topic in topics}
    mapping = f'docs/publication/manual-{language}.ditamap'
    target_map = stage / f'manual-{language}.ditamap'
    target_map.parent.mkdir(parents=True, exist_ok=True)
    canonical_map = stage / mapping
    canonical_map.parent.mkdir(parents=True, exist_ok=True)
    canonical_map.write_bytes(safe_source(root, mapping))
    (stage / 'pyproject.toml').write_bytes(safe_source(root, 'pyproject.toml'))
    for resource in RENDER_RESOURCES:
        destination = stage / resource
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(safe_source(root, resource))
    mapped = parse_xml(root / mapping)
    for reference in mapped.iter('topicref'):
        reference.set('href', source_target(root, mapping, reference.attrib['href']))
    target_map.write_bytes(('<?xml version="1.0" encoding="UTF-8"?>\n' + DECLARATIONS['map'] + '\n').encode() + ET.tostring(mapped, encoding='utf-8'))
    for topic in topics:
        node = copy.deepcopy(topic.node)
        for element in node.iter():
            href = element.get('href')
            if not href or urlsplit(href).scheme:
                continue
            target = source_target(root, topic.path, href)
            if element.tag == 'image':
                destination = stage / target
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(safe_source(root, target))
            elif target not in published:
                # Supplementary source documents are external links, not hidden
                # downloads or dependencies of the offline manual.
                fragment = urlsplit(href).fragment
                element.set('href', REPOSITORY + quote(target, safe='/') + ('#' + fragment if fragment else ''))
                element.set('scope', 'external')
                element.set('format', 'html')
        destination = stage / topic.path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(('<?xml version="1.0" encoding="UTF-8"?>\n' + DECLARATIONS['topic'] + '\n').encode() + ET.tostring(node, encoding='utf-8'))
    return target_map


def _fop_config(root: Path, folder: Path) -> Path:
    fonts = root / 'src/gnu_astrolist/data/fonts'
    config = ET.Element('fop', {'version': '1.0'})
    ET.SubElement(config, 'strict-validation').text = 'true'
    renderer = ET.SubElement(ET.SubElement(config, 'renderers'), 'renderer', {'mime': 'application/pdf'})
    font_list = ET.SubElement(renderer, 'fonts')
    for filename, weight in (('DejaVuSans.ttf', 'normal'), ('DejaVuSans-Bold.ttf', 'bold')):
        safe_source(root, fonts.relative_to(root) / filename)
        font = ET.SubElement(font_list, 'font', {'embed-url': (fonts / filename).as_uri(), 'embedding-mode': 'subset'})
        for name in ('DejaVu Sans', 'serif', 'sans-serif', 'monospace'):
            for style in ('normal', 'italic'):
                ET.SubElement(font, 'font-triplet', {'name': name, 'style': style, 'weight': weight})
    destination = folder / 'fop.xconf'
    destination.write_bytes(ET.tostring(config, encoding='utf-8', xml_declaration=True))
    return destination


def publish(root: Path, output: Path, languages=('fr', 'en'), tools: dict | None = None) -> dict:
    root = Path(root).absolute()
    target = _output(root, Path(output))
    if not languages or any(language not in LANGUAGES for language in languages) or len(set(languages)) != len(languages):
        raise ValueError('Langues invalides ou répétées')
    sources = check_sources(root)
    inputs = {'pyproject.toml': safe_source(root, 'pyproject.toml')}
    inputs.update({name: safe_source(root, name) for name in RENDER_RESOURCES})
    topic_lists = {}
    for language in languages:
        mapping = f'docs/publication/manual-{language}.ditamap'
        inputs[mapping] = safe_source(root, mapping)
        topic_lists[language] = collect_topics(root, language)
        for topic in topic_lists[language]:
            inputs[topic.path] = safe_source(root, topic.path)
            for element in topic.node.iter('image'):
                href = element.get('href', '')
                if not urlsplit(href).scheme:
                    image = source_target(root, topic.path, href)
                    inputs[image] = safe_source(root, image)
    commands = _commands(tools)
    environment = dict(os.environ)
    if commands.get('java_home'):
        environment['JAVA_HOME'] = commands['java_home']
    target.mkdir(parents=True)
    work = target / '.work'
    work.mkdir()
    frozen = work / 'inputs'
    for path, content in inputs.items():
        destination = frozen / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
    report = {'schema_version': 1, 'complete': False, 'sources': sources,
              'pipeline': 'DITA-OT PDF2/FOP and HTML5; DITA-to-roff; DITA-to-Texinfo-to-Info',
              'languages': {}}
    try:
        from .build_manual_info import render_manual
    except ImportError:
        from build_manual_info import render_manual
    for language in languages:
        base = target / language
        records = report['languages'][language] = {}
        stage = work / language / 'source'
        try:
            mapping = _snapshot(frozen, stage, language)
            fop = _fop_config(stage, work)
        except (OSError, ValueError, KeyError, ET.ParseError) as error:
            for name in ('pdf', 'html5', 'man', 'info'):
                records[name] = {'status': 'failed', 'error': f'Préparation : {error}'}
            continue
        for name in ('pdf', 'html5', 'man', 'texinfo', 'info'):
            (base / name).mkdir(parents=True, exist_ok=True)
        for format_name in ('pdf', 'html5', 'man', 'info'):
            log = base / 'logs' / f'{format_name}.log'
            try:
                if format_name in ('pdf', 'html5'):
                    arguments = [f'--input={mapping}', f'--format={format_name}',
                                 f'--output={base / format_name}', f'--temp={work / language / format_name}',
                                 f'-Dargs.input.dir={stage}', '-Dvalidate=true', '-Dprocessing-mode=strict']
                    if format_name == 'pdf':
                        arguments += ['-Dpdf.formatter=fop', f'-Dargs.output.base=manual-{language}',
                                      f'-Dargs.fo.userconfig={fop}', '-Dorg.dita.pdf2.i18n.enabled=false',
                                      f'-Dcustomization.dir={stage / "docs/publication/pdf"}']
                    else:
                        arguments += ['-Dargs.html5.toc=index', '-Dnav-toc=full', '-Dargs.rellinks=all',
                                      '-Dargs.css=manual.css', f'-Dargs.cssroot={stage / "docs/publication/html5"}',
                                      '-Dargs.csspath=css', '-Dargs.copycss=yes']
                    _run(commands['dita'], arguments, root, log, environment)
                    produced = base / format_name / (f'manual-{language}.pdf' if format_name == 'pdf' else 'index.html')
                    if not produced.is_file() or not produced.stat().st_size:
                        raise ValueError(f'Sortie absente ou vide : {produced.name}')
                    if format_name == 'pdf' and not produced.read_bytes().startswith(b'%PDF-'):
                        raise ValueError('PDF signature missing')
                    records[format_name] = {'status': 'generated', 'path': produced.relative_to(target).as_posix()}
                elif format_name == 'man':
                    paths = []
                    for topic in collect_topics(stage, language):
                        command = Path(topic.path).stem
                        if command not in COMMANDS or not topic.path.startswith('docs/man/'):
                            continue
                        destination = base / 'man/man1' / f'{command}.1'
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        destination.write_bytes(render_topic(safe_source(stage, topic.path), command, language))
                        paths.append(destination.relative_to(target).as_posix())
                    if len(paths) != len(COMMANDS):
                        raise ValueError('Toutes les commandes publiques doivent avoir leur page man')
                    records['man'] = {'status': 'generated', 'paths': paths}
                else:
                    texi = base / 'texinfo' / f'gnu-astrolist-{language}.texi'
                    texi.write_text(render_manual(stage, language), encoding='utf-8', newline='\n')
                    produced = base / 'info' / f'gnu-astrolist-{language}.info'
                    _run(commands['texi2any'], ['--info', '--no-split', f'--output={produced}', str(texi)], root, log, environment)
                    if not produced.is_file() or b'Node: Top' not in produced.read_bytes():
                        raise ValueError('GNU Info output missing its Top node')
                    records['info'] = {'status': 'generated', 'path': produced.relative_to(target).as_posix(),
                                       'intermediate': texi.relative_to(target).as_posix()}
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
                records[format_name] = {'status': 'failed', 'error': str(error)}
        snapshots = {topic.path: hashlib.sha256(inputs[topic.path]).hexdigest()
                     for topic in topic_lists[language]}
        records['source_sha256'] = snapshots
    changed = []
    for path, data in inputs.items():
        try:
            if safe_source(root, path) != data:
                changed.append(path)
        except (OSError, ValueError):
            changed.append(path)
    report['source_changed_during_publication'] = changed
    report['complete'] = not changed and all(records[name]['status'] == 'generated'
                                             for records in report['languages'].values()
                                             for name in ('pdf', 'html5', 'man', 'info'))
    (target / 'publication.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    if not report['complete']:
        raise PublicationError(report)
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('local/manual-publication'))
    parser.add_argument('--language', action='append', choices=LANGUAGES)
    parser.add_argument('--tools', type=Path, default=Path('local/manual-tools.json'))
    parser.add_argument('--check-sources', action='store_true')
    args = parser.parse_args(argv)
    try:
        if args.check_sources:
            print(json.dumps(check_sources(ROOT), ensure_ascii=False))
            return 0
        configuration = json.loads(args.tools.read_text(encoding='utf-8')) if args.tools.exists() else None
        report = publish(ROOT, args.output, tuple(args.language or LANGUAGES), configuration)
        print('Publication complète : ' + ', '.join(report['languages']) + ' — PDF, HTML5, man, GNU Info')
        print(f'Bilan : {args.output / "publication.json"}')
        return 0
    except (OSError, ValueError, RuntimeError, ET.ParseError) as error:
        print(f'Publication refusée : {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
