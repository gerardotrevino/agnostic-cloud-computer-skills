#!/usr/bin/env python3
"""Offline release/reference and disposable checkout tests; no actual provisioning."""
import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root',type=Path,default=Path.cwd())
parser.add_argument('--skills-root',type=Path)
args,rest=parser.parse_known_args()
R=args.root.resolve(); S=(args.skills_root or R).resolve()
spec=importlib.util.spec_from_file_location('checkout',R/'scripts/check-checkout.py')
checkout=importlib.util.module_from_spec(spec);spec.loader.exec_module(checkout)

def cmd(*args):
    return subprocess.check_output(['git','-c','user.name=Fixture Developer','-c','user.email=fixture@example.org',*map(str,args)],stderr=subprocess.DEVNULL,text=True).strip()

class Policy(unittest.TestCase):
    def rules(self):return (R/'agent-operating-contract/references/operating-rules.md').read_text()
    def test_mandatory_entrypoint_and_versions(self):
        text=(R/'agent-operating-contract/SKILL.md').read_text()
        for x in ('version: "2.9"','references/operating-rules.md','CREDENTIAL-POLICY.md','GIT-SYNC-POLICY.md','completely'):
            self.assertIn(x,text)
        self.assertIn('credential-policy-v1.4',(R/'agent-operating-contract/CREDENTIAL-POLICY.md').read_text())
    def test_sequential_sections(self):
        self.assertEqual([int(x) for x in re.findall(r'^## (\d+)\. ',self.rules(),re.M)],list(range(1,25)))
    def test_defined_numbered_references(self):
        t=self.rules(); defined=set(re.findall(r'^#{2,4} (\d+(?:\.\d+)*)\b',t,re.M))|{'15.0'}
        refs=set(re.findall(r'\bSections?\s*(\d+(?:\.\d+)*)',t))
        self.assertFalse(refs-defined,str(refs-defined))
    def test_local_markdown_references(self):
        files=[R/'agent-operating-contract/SKILL.md',R/'agent-operating-contract/references/operating-rules.md',S/'software-engineering-standards/SKILL.md']
        for file in files:
            for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
                if '://' in link or link.startswith('#') or '<' in link:continue
                self.assertTrue((file.parent/link.split('#')[0]).exists(),str(file)+':'+link)
    def test_manifest_hashes(self):
        m=json.loads((R/'UNIVERSAL-RELEASE.json').read_text());self.assertEqual(m['contract_version'],'2.9')
        for f in m['files']:
            root=S if f['role']=='skills' else R
            self.assertEqual(hashlib.sha256((root/f['path']).read_bytes()).hexdigest(),f['sha256'],f['path'])
    def test_generic_release_no_concrete_company(self):
        # Project-specific private facts must not enter the enumerated public core.
        banned=re.compile(r'paybook|parallax|gitlab-ng|internal-services\.network|richelle|monique|cloud-pc-',re.I)
        paths=['agent-operating-contract/SKILL.md','agent-operating-contract/CREDENTIAL-POLICY.md','agent-operating-contract/references/operating-rules.md','session-bootstrap/SKILL.md','GIT-SYNC-POLICY.md']
        for p in paths:self.assertIsNone(banned.search((R/p).read_text()),p)
        self.assertIsNone(banned.search((S/'cloud-computer-provisioning/SKILL.md').read_text()))
    def test_credentials_and_transcript_boundary(self):
        c=(R/'agent-operating-contract/CREDENTIAL-POLICY.md').read_text()
        for phrase in ('`600`','Never solicit a credential','burned','Do not use the disclosed value','scope','spend budget','rate limit','expiry','no human watching','Semantic memory must not ingest credentials','same Unix user'):
            self.assertIn(phrase,c)
        t=self.rules()
        for phrase in ('verbatim','credential-redacted','verbatim human and assistant transcript language','only permitted removal','[gap: turns not preserved]'):
            self.assertIn(phrase,t)
    def test_scope_migration_and_finite_order(self):
        t=self.rules()
        for phrase in ('Go-specific','not universal','Preserve applied SQL','do not recurse indefinitely','self-referential','Source publication and index refresh do not grant runtime','force-push'):
            self.assertIn(phrase.lower(),t.lower())
        section=t[t.index('### 21.2'):t.index('### 21.3')]
        self.assertLess(section.index('Finalize'),section.index('stage'))
        self.assertLess(section.index('stage'),section.index('Mine'))
    def test_companion_no_forced_branch_or_shared_admin(self):
        e=(S/'software-engineering-standards/SKILL.md').read_text()
        g=(S/'software-engineering-standards/references/git-conventions.md').read_text()
        self.assertIn('Section 18.1',e);self.assertNotIn('code is on a feature branch',e)
        self.assertNotIn('Direct pushes to `main` are prohibited',g)
        p=(S/'cloud-computer-provisioning/SKILL.md').read_text()
        for bad in ('sudo ufw allow 5050','sudo ufw allow 8000:8009','Verify that Postgres, Redis','docker network create dev-shared'):
            self.assertNotIn(bad,p)
        self.assertIn('Never overwrite',p);self.assertIn('individually named approved',p)
    def test_ingress_identity_is_profile_conditional(self):
        t=self.rules()
        self.assertNotIn('Required for Caddy HTTPS routing',t)
        self.assertNotIn('declare three pieces of identity',t)
        self.assertIn('domain/subdomain is a host-profile value, not universal developer identity',t)
        self.assertIn('Reuse confirmed complete identity',t)
    def test_real_loader_and_trusted_checkout_gate(self):
        t=self.rules(); b=(R/'session-bootstrap/SKILL.md').read_text()
        self.assertIn('may be in governance or the product repository',t)
        self.assertIn('Clone only a missing destination after required access succeeds',t)
        self.assertIn('scripts/check-checkout.py',b)
        self.assertIn('Do not execute a checker from an unverified foreign checkout',b)

class Checkout(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        self.remote=self.root/'remote.git';cmd('init','--bare','--initial-branch=main',self.remote)
        seed=self.root/'seed';cmd('clone',self.remote,seed)
        (seed/'source.txt').write_text('base\n');cmd('-C',seed,'add','source.txt');cmd('-C',seed,'commit','-m','base');cmd('-C',seed,'push','origin','main')
        self.seed=seed;self.repo=self.root/'working';cmd('clone',self.remote,self.repo);self.url=str(self.remote)
    def tearDown(self):self.temp.cleanup()
    def snapshot(self):
        gd=self.repo/'.git'
        files={str(p.relative_to(gd)):p.read_bytes() for p in gd.rglob('*') if p.is_file() and any(x in p.parts for x in ('refs',))}
        for f in ('HEAD','index','config','packed-refs'):
            if (gd/f).exists():files[f]=(gd/f).read_bytes()
        files['source.txt']=(self.repo/'source.txt').read_bytes();return files
    def state(self,wanted):
        before=self.snapshot();self.assertEqual(checkout.inspect(self.repo,self.url),wanted);self.assertEqual(self.snapshot(),before)
    def test_clean(self):self.state('clean')
    def test_missing(self):self.assertEqual(checkout.inspect(self.root/'absent',self.url),'missing')
    def test_foreign(self):
        p=self.root/'foreign';p.mkdir();(p/'note').write_text('retain');self.assertEqual(checkout.inspect(p,self.url),'foreign');self.assertEqual((p/'note').read_text(),'retain')
    def test_dirty(self):(self.repo/'source.txt').write_text('retain edit');self.state('dirty')
    def test_untracked(self):(self.repo/'note.txt').write_text('retain');self.state('dirty')
    def test_mismatched_secret_origin_not_displayed(self):
        # Synthetic-only token URL; the gate must not expose origin values.
        cmd('-C',self.repo,'remote','set-url','origin','https://credential@example.org/foreign.git');self.state('origin-mismatch')
        result=subprocess.run(['python3',str(R/'scripts/check-checkout.py'),str(self.repo),self.url],capture_output=True,text=True)
        self.assertNotIn('credential',result.stdout+result.stderr)
    def test_wrong_branch(self):cmd('-C',self.repo,'checkout','-b','other');self.state('wrong-branch')
    def test_detached(self):cmd('-C',self.repo,'checkout','--detach');self.state('wrong-branch')
    def test_busy(self):(self.repo/'.git/index.lock').write_text('other-holder');self.state('busy')
    def test_ahead(self):
        (self.repo/'source.txt').write_text('local');cmd('-C',self.repo,'commit','-am','local');self.state('ahead')
    def test_clean_behind(self):
        (self.seed/'source.txt').write_text('remote');cmd('-C',self.seed,'commit','-am','remote');cmd('-C',self.seed,'push');cmd('-C',self.repo,'fetch','origin');self.state('clean-behind')
    def test_diverged(self):
        (self.seed/'source.txt').write_text('remote');cmd('-C',self.seed,'commit','-am','remote');cmd('-C',self.seed,'push');cmd('-C',self.repo,'fetch','origin')
        (self.repo/'source.txt').write_text('local');cmd('-C',self.repo,'commit','-am','local');self.state('diverged')
    def test_tracking(self):cmd('-C',self.repo,'branch','--unset-upstream');self.state('tracking-mismatch')
    def test_hook_not_run(self):
        hook=self.repo/'.git/hooks/post-checkout';hook.write_text('#!/bin/sh\ntouch "'+str(self.root/'executed')+'"\n');hook.chmod(0o755);self.state('clean');self.assertFalse((self.root/'executed').exists())

if __name__=='__main__':unittest.main(argv=['release-tests',*rest],verbosity=2)
