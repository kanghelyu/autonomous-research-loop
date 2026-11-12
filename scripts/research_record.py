#!/usr/bin/env python3
"""Append English scientific round records to one locked, hash-chained Markdown.

This validates recording structure and source bindings, never mathematical truth
or semantic completeness. Historical sources can be embedded losslessly in the
same Markdown; no second narrative record or index is written.
"""
from __future__ import annotations
import argparse,base64,contextlib,datetime,hashlib,io,json,lzma,os,re,sys,time,zipfile
from pathlib import Path

SCHEMA='arl-unified-record-v1'
MARKER=b'<!-- ARL-ENTRY '
SECTIONS=(('mathematics','Mathematics: claims, assumptions and derivations'),
          ('physics','Physics: model, observables and validity regime'),
          ('attempts','Attempts, negative results and corrections'),
          ('evidence','Evidence, review and limitations'),
          ('changes','Changed artifacts and downstream impact'),
          ('open_items','Open obligations and unresolved conflicts'),
          ('next_actions','Next actions and resumption conditions'),
          ('coverage_statement','Recording coverage and exclusions'))
PREAMBLE='''# Unified ARL Research Record

Language: English. One append-only scientific record for every participating
agent and campaign. Local canonical path: `$ARL_WORKSPACE/RESEARCH-RECORD.md` (or `ARL_RESEARCH_RECORD`).

Read the scientific synthesis and current round entries before source annexes.
Archived material preserves historical claims and corrections; importing it does
not endorse, re-prove, translate or independently review every statement.
Source revisions and evidence strength control interpretation. The existing
campaign plan still routes execution; it is not a second scientific round log.

Every round ends with a committed entry covering precise mathematical claims,
derivations, physical assumptions and approximations, attempts and failures,
evidence, changes, unresolved work, next actions and recording coverage. A
checkpoint preserves unfinished work. New narrative reports, private agent
notes and per-round Markdown files are prohibited outside this one record.
Manuscript/code/data artifacts and existing machine registries remain artifacts.

Append through `scripts/research_record.py`; never use direct shared appends,
replace this file, or create an agent-specific copy. The sidecar lock is a lock,
not another record. Chain verification detects alteration and incomplete writes;
it does not prove that an agent disclosed every substantive observation.

## Committed round entries

'''.encode('utf-8')

def canonical(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
def digest(value):return hashlib.sha256(value).hexdigest()
def archive_zip(packed):
    # The optional outer XZ stream shares a dictionary across similar historical
    # source versions. Its digest is checked before decompression by each caller.
    if packed.startswith(b'\xfd7zXZ\x00'):packed=lzma.decompress(packed)
    return zipfile.ZipFile(io.BytesIO(packed))
def english(value):
    # Greek mathematics and other Unicode notation are allowed. The narrative
    # language remains an author declaration; CJK prose is a detectable refusal.
    if re.search(r'[\u3400-\u9fff\uf900-\ufaff]',value):
        raise ValueError('new record prose must be English; encode historical source bytes in the source archive')
def default_record():
    if os.environ.get('ARL_RESEARCH_RECORD'):return Path(os.environ['ARL_RESEARCH_RECORD'])
    # The record lives beside the engine in the default install. A host that keeps
    # the record elsewhere sets ARL_RESEARCH_RECORD rather than relying on a path
    # that is true on one machine only.
    workspace=Path(os.environ.get('ARL_WORKSPACE',str(Path.home()/'ARL')))
    return workspace/'RESEARCH-RECORD.md'

@contextlib.contextmanager
def lock(record,timeout=15):
    path=record.with_name('.'+record.name+'.lock')
    if not path.parent.is_dir():raise ValueError('record parent must already exist')
    with path.open('a+b') as stream:
        stream.seek(0,2)
        if stream.tell()==0:stream.write(b'\0');stream.flush()
        start=time.monotonic()
        while True:
            try:
                stream.seek(0)
                if os.name=='nt':
                    import msvcrt
                    msvcrt.locking(stream.fileno(),msvcrt.LK_NBLCK,1)
                else:
                    import fcntl
                    fcntl.flock(stream.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
                break
            except (OSError,BlockingIOError):
                if time.monotonic()-start>=timeout:raise ValueError('shared record lock timed out; no private fallback is permitted')
                time.sleep(.05)
        try:yield
        finally:
            stream.seek(0)
            if os.name=='nt':
                import msvcrt
                msvcrt.locking(stream.fileno(),msvcrt.LK_UNLCK,1)
            else:
                import fcntl
                fcntl.flock(stream.fileno(),fcntl.LOCK_UN)

GENESIS_PIN=None

def pin_preamble(preamble):
    # Only a caller-supplied pin turns the internal anchor into an authenticity check.
    # No value is baked in here: another record has another genesis.
    if GENESIS_PIN is not None and digest(preamble)!=GENESIS_PIN:
        raise ValueError(f'genesis pin mismatch: the record preamble hashes to {digest(preamble)}, not the pinned {GENESIS_PIN}; this is a different record, not a preamble drift')
    return preamble

def preamble_of(raw):
    # The literal preamble stays the primary acceptance path. A record written by an
    # earlier writer version can carry a different literal and still be the same chain:
    # its first entry anchors the genesis bytes, so sha256(preamble) must equal that
    # entry's previous_sha256. That proves internal consistency, not authenticity; a
    # supplied GENESIS_PIN is what proves this is the expected record.
    if raw.startswith(PREAMBLE):return pin_preamble(PREAMBLE)
    index=raw.find(MARKER)
    if index<=0:return None
    end=raw.find(b' -->\n',index)
    if end<0:return None
    try:first=json.loads(raw[index+len(MARKER):end])
    except json.JSONDecodeError:return None
    if first.get('previous_sha256')!=digest(raw[:index]):return None
    print('genesis-anchored preamble',file=sys.stderr)
    return pin_preamble(raw[:index])

def scan(raw):
    preamble=preamble_of(raw)
    if preamble is None:raise ValueError('record preamble differs; refusing to overwrite or silently adopt another record')
    pos=len(preamble);previous=digest(preamble);entries=[];ids=set()
    while pos<len(raw):
        if not raw.startswith(MARKER,pos):raise ValueError(f'uncommitted or malformed tail at byte {pos}')
        end=raw.find(b' -->\n',pos)
        if end<0:raise ValueError('truncated entry header')
        meta=json.loads(raw[pos+len(MARKER):end]);start=end+len(b' -->\n')
        size=meta.get('body_bytes')
        if not isinstance(size,int) or size<0:raise ValueError('invalid body length')
        stop=start+size;body=raw[start:stop]
        footer=('<!-- ARL-END '+meta['id']+' -->\n\n').encode()
        if len(body)!=size or not raw.startswith(footer,stop):raise ValueError('incomplete entry; retain the tail for recovery, do not report completion')
        if meta['schema']!=SCHEMA or meta['sequence']!=len(entries)+1 or meta['id'] in ids:raise ValueError('schema, order or entry identity mismatch')
        if meta['previous_sha256']!=previous or digest(body)!=meta['body_sha256']:raise ValueError(f'entry {len(entries)+1} at byte {pos}: record chain or body digest mismatch')
        claimed=meta['entry_sha256'];unsigned=dict(meta);del unsigned['entry_sha256']
        if digest(canonical(unsigned)+b'\n'+body)!=claimed:raise ValueError(f'entry {len(entries)+1} at byte {pos}: entry digest mismatch')
        entries.append((meta,start,stop));ids.add(meta['id']);previous=claimed;pos=stop+len(footer)
    return entries,previous

def identity(payload):
    campaign=payload['campaign']
    if Path(campaign).is_absolute():campaign=os.path.normcase(str(Path(campaign).resolve())).replace('\\','/')
    return (campaign,payload['agent'],payload['round_id'])
def require_identity(payload):
    for key in ('campaign','agent','round_id','scope'):
        if not isinstance(payload.get(key),str) or not payload[key].strip():raise ValueError('missing '+key)
        english(payload[key])
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.:-]{0,159}',payload['round_id']):raise ValueError('invalid round ID')
def source_rows(sources):
    if not isinstance(sources,list):raise ValueError('sources must be a list (use [] with an explicit explanation for an original derivation)')
    rows=[]
    for source in sources:
        path=Path(source['path']);pin=source['sha256'];role=source.get('role','consumed source')
        if not path.is_absolute() or not re.fullmatch('[0-9a-f]{64}',pin):raise ValueError('source needs an absolute path and exact SHA-256')
        english(str(path)+role)
        if digest(path.read_bytes())!=pin:raise ValueError('source changed before recording: '+str(path))
        rows.append('| `'+str(path).replace('|','\\|')+'` | `'+pin+'` | '+role.replace('|','\\|')+' |')
    return '\n'.join(rows)
def render(payload,event_type):
    require_identity(payload)
    if event_type!='ROUND-START' and payload.get('outcome') not in ('OPEN','PARTIAL','PROVED-RESTRICTED','CANDIDATE','REFUTED','MAINTENANCE','NO-CHANGE','ARCHIVAL-BACKFILL'):
        raise ValueError('an explicit scoped outcome is required; recording does not establish proof acceptance')
    title=payload.get('title',payload['scope']);english(title)
    lines=['## '+title,'',f"Round: `{payload['round_id']}`. Agent: `{payload['agent']}`.",
           'Campaign: `'+payload['campaign']+'`.','', '**Scope:** '+payload['scope'],'']
    if event_type=='ROUND-START':
        lines+=['Status: OPEN. The scientific outcome has not yet been recorded.','']
    else:
        for key,title in SECTIONS:
            value=payload.get(key)
            if not isinstance(value,str) or not value.strip():raise ValueError('missing substantive section '+key)
            english(value);lines+=['### '+title,'',value.strip(),'']
        coverage=payload.get('coverage')
        if not isinstance(coverage,dict) or not isinstance(coverage.get('unrecorded_material'),list):raise ValueError('explicit coverage.unrecorded_material list required')
        if event_type=='ROUND-END' and (coverage.get('declared_complete') is not True or coverage['unrecorded_material']):raise ValueError('a round with unrecorded substantive material cannot close; append a CHECKPOINT')
        english(json.dumps(coverage,ensure_ascii=False))
        rows=source_rows(payload.get('sources'))
        lines+=['### Source bindings','', '| Source | SHA-256 at recording | Role |','|---|---|---|',rows or '| None | Not applicable | See the coverage statement. |','',
                '### Coverage declaration','', '```json',json.dumps(coverage,indent=2,ensure_ascii=False),'```','']
        extra=payload.get('extra_markdown','');english(extra)
        if extra:lines += [extra.rstrip(),'']
    return ('\n'.join(lines)+'\n').encode('utf-8')

def append(record,payload,event_type):
    body=render(payload,event_type);payload_pin=digest(canonical(payload))
    checkpoint_id=payload.get('checkpoint_id','') if event_type=='CHECKPOINT' else ''
    if event_type=='CHECKPOINT' and (not isinstance(checkpoint_id,str) or not re.fullmatch(r'[A-Za-z0-9_.:-]{1,80}',checkpoint_id)):
        raise ValueError('each unfinished checkpoint needs a distinct checkpoint_id')
    ident=digest(canonical([*identity(payload),event_type,checkpoint_id]))[:24]
    with lock(record):
        if not record.exists():raise ValueError('initialize the one shared record first; no silent private record creation')
        raw=record.read_bytes();entries,previous=scan(raw)
        for meta,_,_ in entries:
            if meta['id']==ident:
                if meta['payload_sha256']!=payload_pin:raise ValueError('round/event identity already committed with different content; append a new correction round')
                return dict(meta,idempotent=True)
        matches=[m for m,_,_ in entries if identity(m)==identity(payload)]
        if event_type!='ROUND-START':
            if not any(m['type']=='ROUND-START' for m in matches):raise ValueError('round has no matching committed start')
            if any(m['type']=='ROUND-END' for m in matches):raise ValueError('round is closed; corrections need a new round ID')
        now=datetime.datetime.now(datetime.timezone.utc)
        meta={'schema':SCHEMA,'sequence':len(entries)+1,'id':ident,'type':event_type,
              **{key:payload[key] for key in ('campaign','agent','round_id','scope')},
              'outcome':payload.get('outcome','OPEN'),'timestamp_utc':now.isoformat(),
              'timestamp_asia_shanghai':now.astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),
              'body_bytes':len(body),'body_sha256':digest(body),'payload_sha256':payload_pin,'previous_sha256':previous}
        meta['entry_sha256']=digest(canonical(meta)+b'\n'+body)
        block=MARKER+canonical(meta)+b' -->\n'+body+('<!-- ARL-END '+ident+' -->\n\n').encode()
        with record.open('ab',buffering=0) as stream:
            view=memoryview(block)
            while view:
                count=stream.write(view)
                if not count:raise OSError('short append')
                view=view[count:]
            os.fsync(stream.fileno())
        # Re-read under the same lock before issuing a durable receipt.
        committed,_=scan(record.read_bytes())
        if committed[-1][0]['entry_sha256']!=meta['entry_sha256']:raise ValueError('post-append verification failed')
        return meta

def check_record(record,round_id=None,agent=None,campaign=None,archives=False):
    with lock(record):
        raw=record.read_bytes();entries,head=scan(raw)
    opened={identity(m):m for m,_,_ in entries if m['type']=='ROUND-START'}
    closed={identity(m):m for m,_,_ in entries if m['type']=='ROUND-END'}
    if round_id:
        if not agent or not campaign:raise ValueError('a completion check requires round ID, exact agent and campaign')
        key=identity({'campaign':campaign,'agent':agent,'round_id':round_id})
        if key not in opened or key not in closed:raise ValueError('the specified agent/round has no committed completion')
    archive_report=[]
    if archives:
        for match in re.finditer(rb'<!-- ARL-SOURCE-ZIP sha256=([0-9a-f]{64}) -->\n```base64\n(.*?)\n```',raw,re.S):
            packed=base64.b64decode(re.sub(rb'\s+',b'',match.group(2)),validate=True)
            if digest(packed).encode()!=match.group(1):raise ValueError('embedded source archive digest mismatch')
            with archive_zip(packed) as z:
                manifest=json.loads(z.read('manifest.json'))
                checked=set()
                for item in manifest['sources']:
                    pin=item['sha256']
                    if pin not in checked:
                        data=z.read('sources/'+pin+'.source')
                        if len(data)!=item['bytes'] or digest(data)!=pin:raise ValueError('archived source bytes mismatch')
                        checked.add(pin)
                archive_report.append({'source_paths':len(manifest['sources']),'unique_source_snapshots':len(checked)})
    return {'status':'CHAIN_VALID','entries':len(entries),'open_rounds':len(set(opened)-set(closed)),
            'completed_rounds':len(closed),'head_sha256':head,'archives':archive_report,
            'semantic_completeness':'AGENT_DECLARED_NOT_PROVED','mathematical_acceptance':'NOT_DECIDED'}

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--record',type=Path,default=default_record(),help='the shared record; override only for an authorized host mapping or isolated tests')
    ap.add_argument('--genesis-sha256',help='pin the sha256 of the genesis preamble; operator-supplied, never defaulted, and what separates an authenticity check from the internal-consistency check of the self-anchored branch')
    sub=ap.add_subparsers(dest='action',required=True)
    sub.add_parser('init')
    p=sub.add_parser('begin')
    for key in ('round-id','agent','campaign','scope'):p.add_argument('--'+key,required=True)
    for name in ('append','checkpoint'):
        p=sub.add_parser(name);p.add_argument('--input',default='-',help='UTF-8 JSON on stdin by default; no per-round Markdown')
    p=sub.add_parser('check');p.add_argument('--round-id');p.add_argument('--agent');p.add_argument('--campaign');p.add_argument('--archives',action='store_true')
    p=sub.add_parser('tail');p.add_argument('--count',type=int,default=5)
    p=sub.add_parser('show');p.add_argument('--id',required=True);p.add_argument('--offset-chars',type=int,default=0);p.add_argument('--max-chars',type=int,default=16000)
    p=sub.add_parser('source');p.add_argument('--sha256',required=True)
    args=ap.parse_args(argv);record=args.record.resolve()
    global GENESIS_PIN
    pin=(args.genesis_sha256 or os.environ.get('ARL_GENESIS_SHA256') or '').strip().lower()
    if pin and not re.fullmatch('[0-9a-f]{64}',pin):raise ValueError('genesis pin must be 64 lowercase hex characters')
    GENESIS_PIN=pin or None
    if args.action=='init':
        with lock(record):
            if record.exists():scan(record.read_bytes())
            else:
                with record.open('xb') as stream:stream.write(PREAMBLE);stream.flush();os.fsync(stream.fileno())
        result={'status':'INITIALIZED','record':str(record)}
    elif args.action=='begin':
        result=append(record,{'round_id':args.round_id,'agent':args.agent,'campaign':args.campaign,'scope':args.scope},'ROUND-START')
    elif args.action in ('append','checkpoint'):
        raw=sys.stdin.buffer.read() if args.input=='-' else Path(args.input).read_bytes()
        result=append(record,json.loads(raw.decode('utf-8-sig')),'ROUND-END' if args.action=='append' else 'CHECKPOINT')
    elif args.action=='check':result=check_record(record,args.round_id,args.agent,args.campaign,args.archives)
    elif args.action=='tail':
        with lock(record):
            entries,_=scan(record.read_bytes())
        result={'entries':[m for m,_,_ in entries[-max(1,args.count):]]}
    elif args.action=='show':
        with lock(record):
            raw=record.read_bytes();entries,_=scan(raw)
        selected=[(m,a,b) for m,a,b in entries if m['id']==args.id]
        if len(selected)!=1:raise ValueError('entry ID not found')
        meta,start,stop=selected[0];body=raw[start:stop].decode('utf-8')
        offset=max(0,args.offset_chars);end=min(len(body),offset+max(1,args.max_chars))
        print(json.dumps({'entry':meta,'content_characters':len(body),'shown_range':[offset,end],
                          'truncated':offset>0 or end<len(body),'notice':'A truncated view does not establish full coverage.'}))
        print(body[offset:end]);return 0
    else:
        with lock(record):raw=record.read_bytes();scan(raw)
        for match in re.finditer(rb'<!-- ARL-SOURCE-ZIP sha256=([0-9a-f]{64}) -->\n```base64\n(.*?)\n```',raw,re.S):
            packed=base64.b64decode(re.sub(rb'\s+',b'',match.group(2)),validate=True)
            if digest(packed).encode()!=match.group(1):raise ValueError('archive digest mismatch')
            with archive_zip(packed) as z:
                name='sources/'+args.sha256+'.source'
                if name in z.namelist():
                    data=z.read(name)
                    if digest(data)!=args.sha256:raise ValueError('source digest mismatch')
                    sys.stdout.buffer.write(data);return 0
        raise ValueError('source SHA-256 not found')
    print(json.dumps(result,ensure_ascii=True));return 0

if __name__=='__main__':
    try:raise SystemExit(main())
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as exc:
        print('RECORDING_REFUSED: '+str(exc),file=sys.stderr);raise SystemExit(2)
