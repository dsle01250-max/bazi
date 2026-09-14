"""Interpret explicitly supplied qualitative premises, never infer a natal chart.

Four evidence states are engineering choices. A matched textual branch is not a
complete geju judgment. No numeric strength, closed-world negation, or global
ordering of the Five Phases is used.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERSION = 'ziping-pianguan-fragments-v0.1'
STATES = ('supported', 'refuted', 'unknown', 'conflict')
EVIDENCE_KINDS = ('text_premise', 'hypothetical', 'annotator_judgment')


class InputError(ValueError):
    pass


def _require(condition, message):
    if not condition:
        raise InputError(message)


class QualitativeStateEngine:
    def __init__(self, rulebook=None):
        self.book = deepcopy(rulebook) if rulebook is not None else json.loads(
            (HERE / 'rules.json').read_text(encoding='utf-8'))
        _require(self.book.get('version') == VERSION, 'Unsupported rulebook version')
        self.rules = self.book['rules']
        self.predicates = self.book['predicates']
        ids = [r['id'] for r in self.rules]
        _require(len(ids) == len(set(ids)), 'Duplicate rule id')
        for rule in self.rules:
            _require(rule['source'] in self.book['sources'], 'Missing rule source')
            for literal in rule['when']:
                self._check_predicate(literal)
            for target in rule.get('defeats', []):
                _require(target in ids and target != rule['id'], 'Invalid defeat target')
        # Defeat priority must be explicit, acyclic, and source-explained.
        graph = {r['id']: r.get('defeats', []) for r in self.rules}
        def visit(node, stack):
            _require(node not in stack, 'Cyclic defeat priority')
            for nxt in graph[node]:
                visit(nxt, stack | {node})
        for node in ids:
            visit(node, set())

    def _check_predicate(self, item):
        _require(isinstance(item, dict), 'Fact/literal must be an object')
        name = item.get('predicate')
        _require(name in self.predicates, f'Unknown predicate: {name}')
        args = item.get('args')
        _require(isinstance(args, list) and len(args) == self.predicates[name]['arity'],
                 f'Wrong arguments for {name}')
        _require(all(isinstance(a, str) and a for a in args), 'Arguments must be nonempty ids')
        _require(type(item.get('value')) is bool, f'{name} requires a Boolean assertion')

    def validate(self, case):
        _require(isinstance(case, dict), 'Case must be an object')
        _require(set(case) <= {'id', 'version', 'mode', 'occurrences', 'bindings', 'facts',
                              'note', 'case_kind', 'updates', 'history'}, 'Unsupported case fields')
        _require(case.get('version') == VERSION, 'Unsupported rule version')
        _require(case.get('mode') == 'qualitative_premises',
                 'Only explicit qualitative premises are accepted; raw charts are unsupported')
        _require(isinstance(case.get('id'), str) and case['id'], 'Case id required')
        _require(isinstance(case.get('occurrences'), list), 'Occurrence list required')
        nodes = {}
        for node in case['occurrences']:
            _require(isinstance(node, dict), 'Occurrence must be an object')
            nid = node.get('id')
            _require(isinstance(nid, str) and nid and nid not in nodes, 'Duplicate/missing occurrence id')
            _require(node.get('role') in self.book['roles'], f'Invalid occurrence role: {nid}')
            nodes[nid] = node
        bindings = case.get('bindings', {})
        _require(isinstance(bindings, dict), 'Bindings must be an object')
        for variable, nid in bindings.items():
            _require(variable in self.book['roles'], 'Unknown binding variable')
            _require(nid in nodes and nodes[nid]['role'] == variable, 'Binding role mismatch')
        _require(isinstance(case.get('facts'), list), 'Fact list required')
        fact_ids = set()
        for fact in case['facts']:
            self._check_predicate(fact)
            _require(set(fact) <= {'id','predicate','args','value','basis','evidence_kind'},
                     'Unsupported fact fields')
            fid = fact.get('id')
            _require(isinstance(fid, str) and fid and fid not in fact_ids, 'Duplicate/missing fact id')
            fact_ids.add(fid)
            _require(all(a in nodes for a in fact['args']), 'Fact refers to missing occurrence')
            if fact['predicate'] == 'before':
                _require(fact['args'][0] != fact['args'][1], 'An occurrence cannot precede itself')
            _require(isinstance(fact.get('basis'), str) and fact['basis'].strip(), 'Each fact needs its basis')
            _require(fact.get('evidence_kind') in EVIDENCE_KINDS, 'Each fact needs an evidence kind')
            spec = self.predicates[fact['predicate']]
            for arg, allowed in zip(fact['args'], spec['roles']):
                _require(allowed == '*' or nodes[arg]['role'] == allowed, 'Predicate role mismatch')
        return case

    def _literal(self, case, literal):
        args = [case['bindings'].get(a[1:]) if a.startswith('$') else a for a in literal['args']]
        if None in args:
            return dict(predicate=literal['predicate'], args=args, expected=literal['value'],
                        state='unknown', for_ids=[], against_ids=[], missing_binding=True)
        positive, negative = [], []
        for fact in case['facts']:
            if fact['predicate'] == literal['predicate'] and fact['args'] == args:
                (positive if fact['value'] else negative).append(fact['id'])
            if literal['predicate'] == 'before' and fact['predicate'] == 'before':
                if fact['args'] == args[::-1] and fact['value']:
                    negative.append(fact['id'])
        # Exclusive categories are versioned local premises, not a total numeric order.
        for group in self.book['exclusive_groups']:
            if literal['predicate'] in group:
                for fact in case['facts']:
                    if fact['predicate'] in group and fact['predicate'] != literal['predicate']:
                        if fact['args'] == args and fact['value']:
                            negative.append(fact['id'])
        for_ids, against_ids = (positive, negative) if literal['value'] else (negative, positive)
        state = ('conflict' if for_ids and against_ids else 'supported' if for_ids
                 else 'refuted' if against_ids else 'unknown')
        return dict(predicate=literal['predicate'], args=args, expected=literal['value'],
                    state=state, for_ids=sorted(set(for_ids)), against_ids=sorted(set(against_ids)))

    def evaluate(self, case):
        self.validate(case)
        rows = {}
        for rule in self.rules:
            evidence = [self._literal(case, literal) for literal in rule['when']]
            values = {x['state'] for x in evidence}
            # A known false conjunction is blocked; contradictions remain visible.
            state = ('blocked' if 'refuted' in values else 'conflict' if 'conflict' in values
                     else 'undetermined' if 'unknown' in values else 'matched')
            rows[rule['id']] = dict(rule_id=rule['id'], label=rule['label'], base_status=state,
                                   status=state, premises=evidence, source=rule['source'],
                                   route=rule['route'], kind=rule['kind'], output=rule['output'],
                                   defeated_by=[], pending_defeaters=[])
        # Specific exceptions defease only their declared general rule.
        # A missing exception premise is not evidence that the exception is absent.
        resolved = set()
        def resolve(rid):
            if rid in resolved:
                return
            row = rows[rid]
            for other in self.rules:
                if rid not in other.get('defeats', []):
                    continue
                resolve(other['id'])
                ost = rows[other['id']]['status']
                if ost == 'matched':
                    row['defeated_by'].append(other['id'])
                elif ost in ('undetermined', 'conflict', 'provisional'):
                    row['pending_defeaters'].append(other['id'])
            if row['base_status'] == 'matched':
                if row['defeated_by']:
                    row['status'] = 'defeated'
                elif row['pending_defeaters']:
                    row['status'] = 'provisional'
            resolved.add(rid)
        for rid in rows:
            resolve(rid)
        matched = [x for x in rows.values() if x['status'] == 'matched']
        # Preserve competing route claims, do not pick the last rule or vote.
        tensions = []
        for route in sorted({x['route'] for x in matched}):
            supportive = [x['rule_id'] for x in matched if x['route'] == route and x['kind'] == 'text_support']
            adverse = [x['rule_id'] for x in matched if x['route'] == route and x['kind'] == 'path_impediment']
            if supportive and adverse:
                tensions.append(dict(route=route, support=supportive, impediment=adverse))
        return dict(case_id=case['id'], version=VERSION,
                    scope='source_branch_interpretation_only', overall_geju='not_established',
                    automatic_strength_inference=False, prediction_tested=False,
                    matched_outputs=[dict(rule_id=x['rule_id'], route=x['route'], kind=x['kind'], output=x['output'])
                                     for x in matched],
                    route_tensions=tensions, rules=list(rows.values()))

    def transition(self, case, update):
        """Recompute from an explicitly re-adjudicated snapshot, no automatic Yun effects."""
        self.validate(case)
        _require(isinstance(update, dict), 'Update must be an object')
        _require(set(update) <= {'id','basis','remove_fact_ids','add_facts','add_occurrences','bindings'},
                 'Unsupported update fields')
        _require(update.get('basis'), 'Transition needs a reason/source')
        current = deepcopy(case)
        ids = {f['id'] for f in case['facts']}
        removed = set(update.get('remove_fact_ids', []))
        _require(removed <= ids, 'Cannot retract an unknown fact')
        current['facts'] = [f for f in current['facts'] if f['id'] not in removed]
        current['facts'].extend(deepcopy(update.get('add_facts', [])))
        current['occurrences'].extend(deepcopy(update.get('add_occurrences', [])))
        current['bindings'].update(update.get('bindings', {}))
        current['id'] = update.get('id', case['id'] + '/updated')
        current.setdefault('history', []).append(dict(from_id=case['id'], basis=update['basis'],
                                                     removed=sorted(removed),
                                                     added=[f['id'] for f in update.get('add_facts', [])]))
        self.validate(current)
        return current, self.evaluate(current)

    def verify_sources(self, repo):
        records = []
        for sid, source in self.book['sources'].items():
            path = (Path(repo) / source['path']).resolve()
            path.relative_to(Path(repo).resolve())
            raw = path.read_bytes()
            _require(hashlib.sha256(raw).hexdigest() == source['sha256'], f'Source changed: {sid}')
            lines = raw.decode('utf-8-sig').splitlines()
            _require(source['quote'] in lines[source['line']-1], f'Quote/line mismatch: {sid}')
            records.append(sid)
        return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cases', type=Path, default=HERE / 'cases.json')
    parser.add_argument('--case-id')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify-sources', type=Path)
    args = parser.parse_args()
    try:
        engine = QualitativeStateEngine()
        verified = engine.verify_sources(args.verify_sources) if args.verify_sources else None
        collection = json.loads(args.cases.read_text(encoding='utf-8'))
        cases = [c for c in collection['cases'] if args.case_id is None or c['id'] == args.case_id]
        _require(bool(cases), 'No matching cases')
        results = []
        for case in cases:
            snapshots = [engine.evaluate(case)]
            current = case
            for update in case.get('updates', []):
                current, result = engine.transition(current, update)
                snapshots.append(result)
            results.append(dict(id=case['id'], snapshots=snapshots))
        payload = dict(version=VERSION, case_count=len(cases), source_ids_verified=verified,
                       source_branch_interpretation_only=True, results=results)
        output = json.dumps(payload, ensure_ascii=False, indent=2) + '\n'
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(output, encoding='utf-8')
            print(json.dumps(dict(case_count=len(cases), output=str(args.output),
                                  source_ids_verified=verified), ensure_ascii=False))
        else:
            print(output)
        return 0
    except (InputError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps(dict(error=str(exc)), ensure_ascii=False))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
