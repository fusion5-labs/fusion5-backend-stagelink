#!/usr/bin/env python3
"""Verify/apply one backend stage to a Git repo; never stage, commit or push."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
MAN=json.loads((HERE/'STAGE_MANIFEST.json').read_text(encoding='utf-8'))
def sha(data):return hashlib.sha256(data).hexdigest()
def git(repo,*args):
 x=subprocess.run(['git','-C',str(repo),*args],capture_output=True,text=True)
 if x.returncode:raise RuntimeError((x.stderr or x.stdout).strip())
 return x.stdout.strip()
def check_path(root,rel):
 p=Path(rel)
 if p.is_absolute() or not p.parts or any(part in ('.','..','.git') for part in p.parts):
  raise RuntimeError('Unsafe path: '+rel)
 cur=root
 for part in p.parts:
  cur=cur/part
  if cur.is_symlink():raise RuntimeError('Symlink in target: '+str(cur))
 if not cur.resolve().is_relative_to(root):raise RuntimeError('Outside repository: '+rel)
 return cur
def main():
 parser=argparse.ArgumentParser(description='Local, hash-checked StageLink backend project stage application.')
 parser.add_argument('--repo',required=True,help='Exact path of the existing Git repository root.')
 m=parser.add_mutually_exclusive_group(required=True)
 m.add_argument('--check',action='store_true');m.add_argument('--apply',action='store_true')
 args=parser.parse_args()
 repo=Path(args.repo).expanduser().resolve(strict=True)
 if Path(git(repo,'rev-parse','--show-toplevel')).resolve()!=repo:
  raise RuntimeError('Pass the Git repository root, not a subdirectory')
 errors=[];pending=[];already=[]
 for f in MAN['operations']:
  path=f['path'];dest=check_path(repo,path);act=f['action']
  if dest.exists() and not dest.is_file():raise RuntimeError('Target is not a regular file: '+path)
  cur=sha(dest.read_bytes()) if dest.exists() else None
  prev=f.get('previous_sha256');desired=f.get('sha256') if act=='write' else None
  if act=='write':
   src=check_path(HERE/'project',path)
   if not src.is_file() or sha(src.read_bytes())!=desired:
    errors.append('Missing/corrupt package content: '+path);continue
  if cur==desired:
   already.append(path)
  elif cur==prev:
   pending.append((path,act))
  elif cur is not None and cur==f.get('allowed_integrated_sha256'):
   already.append(path+' [newer/final version retained]')
  else:
   errors.append('Expected '+str(prev)[:12]+', found '+str(cur)[:12]+' for '+path)
 print('Stage:',MAN['stage_name'])
 print('Repository:',repo)
 print('To apply:',len(pending),'Already present:',len(already),'Conflicts:',len(errors))
 if errors:
  for e in errors[:30]:print('ERROR:',e,file=sys.stderr)
  if len(errors)>30:print('And',len(errors)-30,'more conflicts',file=sys.stderr)
  print('STOP: do not force or overwrite shared files. Start from the matching preceding member stage.',file=sys.stderr)
  return 2
 if args.check:
  print('CHECK PASSED. No code or Git index changed.');return 0
 if not pending:
  print('Already integrated. No code or Git index changed.');return 0
 dirty=git(repo,'status','--porcelain','--untracked-files=all')
 if dirty:
  print('ERROR: Pre-existing Git changes. Review and handle them first. Nothing applied.',file=sys.stderr)
  print(dirty[:2000],file=sys.stderr);return 3
 # Preconditions and all source contents were checked before the first modification.
 for rel,act in pending:
  dst=check_path(repo,rel)
  if act=='delete':
   dst.unlink()
  else:
   src=check_path(HERE/'project',rel)
   dst.parent.mkdir(parents=True,exist_ok=True)
   tmp=dst.with_name(dst.name+'.stagelink-partial-tmp')
   if tmp.exists():raise RuntimeError('Unremoved prior temporary file: '+str(tmp))
   try:
    tmp.write_bytes(src.read_bytes());os.replace(tmp,dst)
    if rel=='backend/scripts/check-integration.sh':dst.chmod(0o755)
   finally:
    if tmp.exists():tmp.unlink()
 print('APPLIED',len(pending),'local files. Nothing staged, committed or pushed.')
 print('Review in VS Code Source Control; git status --short --untracked-files=all')
 return 0
if __name__=='__main__':
 try:sys.exit(main())
 except (OSError,ValueError,RuntimeError) as e:
  print('ERROR:',e,file=sys.stderr);sys.exit(1)
