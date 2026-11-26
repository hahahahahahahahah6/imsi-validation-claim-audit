import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from imsi_validation_claim_audit.audit import audit, claims, evidence
from imsi_validation_claim_audit.phrases import IMSIVALIDATION, NOIMSIVALIDATION, GENERIC_NAMES

ROOT = Path(__file__).resolve().parents[1]


class AuditTests(unittest.TestCase):
    def test_claims(self):
        for phrase in IMSIVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NOIMSIVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        for text, result in [('documented imsi validation claim false', (True, False)), ('imsi validation claim audit', (True, False)), ('documented no imsi validation claim false', (False, True)), ('doesn’t validate-imsi', (False, True)), ('```\nvalidate imsi\n```', (False, False)), ('`validate imsi`', (True, False)), ('invalidates imogen', (False, False))]:
            with self.subTest(text=text):
                self.assertEqual(claims(text), result)

    def test_routes(self):
        routes = []
        for method in ('validate', 'is_valid'):
            routes.extend(['import stdnum.imsi\nstdnum.imsi.'+method+'(x)', 'import stdnum.imsi as fg\nfg.'+method+'(x)', 'import stdnum\nstdnum.imsi.'+method+'(x)', 'from stdnum import imsi\nimsi.'+method+'(x)', 'from stdnum.imsi import '+method+'\n'+method+'(x)', 'from stdnum.imsi import '+method+' as v\nv(x)'])
        for name in GENERIC_NAMES:
            routes.extend(['obj.'+name+'(x)', 'obj = object()\nobj.'+name+'(x)', 'from library import '+name+'\n'+name+'(x)', 'from library import '+name+' as f\nf(x)'])
        for route in routes:
            with self.subTest(route=route):
                self.assertTrue(evidence(route))

    def test_not_evidence(self):
        cases = ['import stdnum.imsi', 'imo', 'validate(x)', 'is_valid(x)', 'compact(x)', 'calc_check_digit(x)', 'format(x)', 'validate_imsi(x)', 'obj.validate(x)', 'obj.is_valid(x)', 'obj.imo(x)', 'obj.compact(x)', 'obj.calc_check_digit(x)', 'obj.format(x)', 'import stdnum.imsi\nstdnum.imsi.compact(x)', 'import stdnum.imsi\nstdnum.imsi.format(x)', 'import stdnum.imsi\nstdnum.imsi.calc_check_digit(x)', 'from stdnum import ean\nean.validate(x)', 'from stdnum import ean\nean.calc_check_digit(x)', 'from stdnum import luhn\nluhn.validate(x)', 'from stdnum import luhn\nluhn.calc_check_digit(x)', 'import re\nre.match("IMSI", x)', 'import re\nre.search("IMSI", x)', 'import re\nre.fullmatch("IMSI", x)', 'len(x)==7', 'x.isdigit()', 'x.removeprefix("IMSI")', 'x.startswith("IMSI")', 'imei.validate(x)', 'imsi.validate(x)', 'mmsi.validate(x)', 'hin.validate(x)', 'eni.validate(x)', 'registry.lookup(x)', 'ais.track(x)', 'validators.imo(x)', 'idutils.is_imo(x)', '"validate imsi"', '# obj.validate_imsi(x)', 'obj.validate_imsi', 'def broken(:', 'import stdnum.imsi as m\nm = None\nm.validate(x)', 'from stdnum.imsi import validate\ndef validate(x): pass\nvalidate(x)', 'from lib import validate_imsi as f\nwith open(x) as f: pass\nf(x)', 'import lib as x\nwith open(y) as x: pass\nx.validate_imsi(z)', 'def validate_imsi(x): pass\nobj.validate_imsi(x)', 'import subprocess\nsubprocess.run(["checker", x])']
        cases += ['split(x)', 'info(x)', 'obj.split(x)', 'obj.info(x)', 'import stdnum.imsi\nstdnum.imsi.split(x)', 'import stdnum.imsi\nstdnum.imsi.info(x)', 'from stdnum import imei\nimei.is_valid(x)', 'from stdnum import imei\nimei.validate(x)', 'from stdnum import imo\nimo.validate(x)', 'from stdnum import imo\nimo.is_valid(x)', 'validators.imsi(x)', 'idutils.is_imsi(x)', 'phone.validate(x)', 'iccid.validate(x)', 'mcc in known_codes']
        for case in cases:
            with self.subTest(case=case):
                self.assertFalse(evidence(case))

    def test_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p/'README.md').write_text('validate imsi')
            self.assertEqual(audit(p)[0]['severity'], 'HIGH')
            (p/'tests').mkdir()
            (p/'tests/test_x.py').write_text('import stdnum.imsi\nstdnum.imsi.validate(x)')
            self.assertEqual(audit(p)[0]['severity'], 'MEDIUM')
            (p/'a.py').write_text('import stdnum.imsi')
            (p/'b.py').write_text('stdnum.imsi.validate(x)')
            self.assertEqual(audit(p)[0]['severity'], 'MEDIUM')
            (p/'a.py').write_text('import stdnum.imsi\nstdnum.imsi.validate(x)')
            self.assertEqual(audit(p), [])
            (p/'README.md').write_text('no imsi validation')
            self.assertEqual(audit(p)[0]['id'], 'documented-no-imsi-validation-claim-false')
            self.assertEqual(audit(p, ['a.py']), [])
            (p/'a.py').unlink()
            self.assertEqual(audit(p), [])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p/'README.md').write_text('validate imsi')
            (p/'test_x.py').write_text('import stdnum.imsi\nstdnum.imsi.validate(x)')
            cmd = [sys.executable, '-m', 'imsi_validation_claim_audit', 'audit', tmp]
            result = subprocess.run(cmd+['--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['id'], 'documented-imsi-validation-claim-false')
            self.assertEqual(subprocess.run(cmd+['--fail-on', 'medium'], capture_output=True).returncode, 2)
            self.assertEqual(subprocess.run(cmd+['--ignore', 'test_x.py'], capture_output=True).returncode, 2)
            self.assertEqual(subprocess.run(cmd+['--fail-on', 'HIGH'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run([sys.executable, '-m', 'imsi_validation_claim_audit', 'audit', tmp+'/missing'], capture_output=True).returncode, 1)

    def test_readme(self):
        text = (ROOT/'README.md').read_text()
        prose = '\n'.join(text.split('```')[::2]).lower()
        for phrase in IMSIVALIDATION + NOIMSIVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, prose)
        self.assertEqual(claims(text), (False, False))
        self.assertEqual(audit(ROOT), [])
        self.assertNotIn('the phrase', text)
        self.assertNotIn('a tool that', text)
        self.assertEqual(len(IMSIVALIDATION), 50)
        self.assertEqual(len(NOIMSIVALIDATION), 24)
        self.assertEqual(len(GENERIC_NAMES), 24)
        for value in ('imsi-validation-claim-audit', 'documented-imsi-validation-claim-false', 'documented-no-imsi-validation-claim-false'):
            self.assertNotIn(value, text.split('```')[0])


if __name__ == '__main__':
    unittest.main()
