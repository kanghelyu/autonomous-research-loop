from pathlib import Path
import concurrent.futures,copy,hashlib,importlib.util,json,os,subprocess,sys,tempfile,unittest
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('research_record',HERE/'research_record.py')
rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)

class RecordTests(unittest.TestCase):
    def setUp(self):
        test_root=(HERE/'isolated-tests').resolve();test_root.mkdir(exist_ok=True)
        self.tmp=tempfile.TemporaryDirectory(dir=test_root)
        assert Path(self.tmp.name).resolve().is_relative_to(test_root)
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.record=self.root/'one.md'
        self.record.write_bytes(rr.PREAMBLE)
    def payload(self,round_id='round-1',agent='test-agent'):
        p={'round_id':round_id,'agent':agent,'campaign':'test-campaign','scope':'Recording reliability test',
           'outcome':'MAINTENANCE','sources':[],
           'coverage':{'declared_complete':True,'unrecorded_material':[],'not_checked':['Mathematical truth is outside this software test.']}}
        for key,title in rr.SECTIONS:p[key]='No new mathematical or physical claim; this section records the isolated software test and its bounded scope.'
        return p
    def begin(self,p):return rr.append(self.record,{k:p[k] for k in ['round_id','agent','campaign','scope']},'ROUND-START')
    def test_valid_completion_and_idempotent_retry(self):
        p=self.payload();self.begin(p);first=rr.append(self.record,p,'ROUND-END');second=rr.append(self.record,p,'ROUND-END')
        self.assertEqual(first['entry_sha256'],second['entry_sha256']);self.assertTrue(second['idempotent'])
        self.assertEqual(rr.check_record(self.record,p['round_id'],p['agent'],p['campaign'])['completed_rounds'],1)
    def test_different_content_cannot_replace_closed_round(self):
        p=self.payload();self.begin(p);rr.append(self.record,p,'ROUND-END');p['mathematics']='Changed claim.'
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
    def test_missing_section_and_unrecorded_material_refuse_close(self):
        p=self.payload();self.begin(p)
        for key,title in rr.SECTIONS:
            q=copy.deepcopy(p);del q[key]
            with self.assertRaises(ValueError):rr.append(self.record,q,'ROUND-END')
        p['coverage']['unrecorded_material']=['A derivation remains only in conversation.']
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
    def test_no_start_or_wrong_agent_cannot_close(self):
        p=self.payload()
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
        self.begin(p);p['agent']='another-agent'
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
    def test_non_english_new_prose_refused(self):
        p=self.payload();self.begin(p);p['physics']='中文正文'
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
    def test_changed_source_refused(self):
        p=self.payload();self.begin(p);source=self.root/'input.txt';source.write_bytes(b'original')
        p['sources']=[{'path':str(source),'sha256':hashlib.sha256(b'original').hexdigest(),'role':'test input'}]
        source.write_bytes(b'changed')
        with self.assertRaises(ValueError):rr.append(self.record,p,'ROUND-END')
    def test_multiple_checkpoints_preserve_open_round(self):
        p=self.payload();self.begin(p);p['coverage']['declared_complete']=False;p['coverage']['unrecorded_material']=['Unfinished source review.']
        for ident in ['cp1','cp2']:
            p['checkpoint_id']=ident;rr.append(self.record,p,'CHECKPOINT')
        self.assertEqual(rr.check_record(self.record)['open_rounds'],1)
        with self.assertRaises(ValueError):rr.check_record(self.record,p['round_id'],p['agent'],p['campaign'])
    def test_tampering_and_truncation_are_detected(self):
        p=self.payload();self.begin(p);rr.append(self.record,p,'ROUND-END');original=self.record.read_bytes()
        self.record.write_bytes(original.replace(b'isolated software test',b'altered software test',1))
        with self.assertRaises(ValueError):rr.check_record(self.record)
        self.record.write_bytes(original[:-15])
        with self.assertRaises(ValueError):rr.check_record(self.record)
    def test_real_process_concurrency_loses_no_entries(self):
        def worker(i):
            p=self.payload(f'parallel-{i}',f'agent-{i}')
            cmd=[sys.executable,str(HERE/'research_record.py'),'--record',str(self.record)]
            begin=cmd+['begin','--round-id',p['round_id'],'--agent',p['agent'],'--campaign',p['campaign'],'--scope',p['scope']]
            for args,data in [(begin,None),(cmd+['append'],json.dumps(p).encode())]:
                result=subprocess.run(args,input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=30)
                if result.returncode:raise RuntimeError(result.stderr.decode())
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(worker,range(12)))
        report=rr.check_record(self.record)
        self.assertEqual(report['completed_rounds'],12);self.assertEqual(report['entries'],24);self.assertEqual(report['open_rounds'],0)
    def test_task_gate_requires_current_bindings_and_exact_completion(self):
        candidate=HERE/'staged/D/ARL/engine'
        engine=candidate if candidate.exists() else HERE.parent
        guard=engine/'scripts/task_guard.py'
        if not guard.exists():self.skipTest('task_guard integration requires the ARL tree')
        plan=self.root/'plan.txt';plan.write_bytes(b'Frozen isolated task criterion.\n')
        role=engine/'agents/arl-adversary.md';owned=self.root/'owned';owned.mkdir()
        p=self.payload()
        task={'task_id':'isolated-task','goal_id':'test-goal','node_id':'test-node',
              'agent_instance':p['agent'],'return_to':'test-root','scope':p['scope'],
              'acceptance':'Only recording integrity is tested.','readiness':'READY',
              'owned_root':str(owned),'role_path':str(role.resolve()),
              'host_capacity':{'limit':1,'source':'isolated test'},
              'resources':{'cpu_threads':1,'memory_gib':.25,'agent_slots':1},'timeout_s':10,
              'plan_pin':{'path':str(plan),'start_line':1,'end_line':1,'sha256':hashlib.sha256(plan.read_bytes()).hexdigest()},
              'input_pins':[],'round_id':p['round_id'],'campaign_root':p['campaign'],'research_record':str(self.record)}
        taskfile=self.root/'task.json';taskfile.write_text(json.dumps(task),encoding='utf-8');ack=self.root/'ack.json'
        env=dict(os.environ,ARL_RESEARCH_RECORD=str(self.record),PYTHONIOENCODING='utf-8')
        def run(args):return subprocess.run([sys.executable,str(guard),*args],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=20)
        result=run(['ack','--task',str(taskfile),'--out',str(ack)])
        self.assertEqual(result.returncode,0,result.stderr.decode())
        command=['finish-round','--task',str(taskfile),'--ack',str(ack),'--round-id',p['round_id']]
        self.assertEqual(run(command).returncode,2)
        self.begin(p);rr.append(self.record,p,'ROUND-END')
        result=run(command);self.assertEqual(result.returncode,0,result.stderr.decode())
        self.assertEqual(json.loads(result.stdout)['recording_gate'],'COMMITTED')
        # A different task revision cannot reuse the acknowledgment.
        task['scope']='Changed exact task scope';taskfile.write_text(json.dumps(task),encoding='utf-8')
        self.assertEqual(run(command).returncode,2)

if __name__=='__main__':unittest.main(verbosity=2)
