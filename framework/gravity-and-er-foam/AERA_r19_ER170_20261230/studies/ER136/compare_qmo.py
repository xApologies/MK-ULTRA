"""Compare the complete next row for every fixed-sector arrival in the source example."""
import sys, json, hashlib, tempfile, contextlib, io, itertools
from pathlib import Path
def run(repo):
    root=repo/'api/gr-qmo'
    modules=root/'mk43_integration'
    impl=modules/'native_configuration_correspondence.py'
    t=root/'tests/test_native_configuration_correspondence.py'
    lift=modules/'configuration_lift.py'
    for p,sha in [(t,'d0727b6e4c25eb1c9bd64c1418d5858d280c345c94cc72ba77a3b558e78b4148'),(impl,'60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95'),(lift,'c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84')]:
        if hashlib.sha256(p.read_bytes()).hexdigest()!=sha:raise ValueError('Unexpected source bytes at '+str(p))
    with tempfile.TemporaryDirectory() as d:
        out=Path(d)/'test.json'
        prev=sys.argv
        sys.argv=[str(t),'--module',str(impl),'--accepted-module',str(lift),'--output',str(out)]
        data={'__file__':str(t),'__name__':'__main__'}
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(t.read_bytes(),str(t),'exec'),data)
        except SystemExit as stop:
            if stop.code!=0:raise
        finally:
            sys.argv=prev
        report=json.loads(out.read_text())
        assert report['passed']==report['total']==231
    m,states,kernel,sector,c=[data[k] for k in ('m','states','kernel','sector','c')]
    row=m.correspondence_row(c,states,kernel,sector)
    # Identity of linear maps covers every vector. Original test names here
    # refer to its three arbitrary nodes, unrelated to P1 chart labels.
    L,R='v','w'
    mid=c.marked
    assert mid=='u'
    tests=missing=0
    for y in row['outputs'].values():
        following=m.correspondence_row(y,states,kernel,sector)
        before=m.connection_map(y)
        for z in following['outputs'].values():
            after=m.connection_map(z)
            old,new=(states[dict(w.nodes)[mid]].rho for w in (y,z))
            h=m.multiply(new,m.transpose(old))
            # Keep the incoming value at the old middle frame, then re-express it.
            corrected=m.multiply(after[mid,R],m.multiply(h,before[L,mid]))
            direct=m.multiply(before[mid,R],before[L,mid])
            naive=m.multiply(after[mid,R],before[L,mid])
            assert corrected==direct
            assert (naive!=direct)==(h!=m.I)
            assert z.marked==mid and z.history[:-1]==y.history
            tests+=1
            missing+=naive!=direct
    assert tests==81 and missing==54
    print('PASS',tests,'matrix joins using the actual diagnostic frame word. Omitting the middle re-expression changes',missing,'composed maps.')
    n=pairs=0
    arrivals=tuple(row['endpoint_fibers'].values())
    assert len(arrivals)==3
    for group in arrivals:
        assert len(group)==3
        Y=[a['complete_successor'] for a in group]
        assert len(set(Y))==3 and len({m.endpoint_key(y) for y in Y})==1
        assert len({y.history for y in Y})==3
        for l,r in itertools.combinations(Y,2):
            pairs+=1
            rl,rr=(m.correspondence_row(y,states,kernel,sector) for y in (l,r))
            assert rl['events']==rr['events'] and len(rl['events'])==9
            assert rl['endpoint_marginal']==rr['endpoint_marginal']
            assert rl['row']['kernel_row']==rr['row']['kernel_row']
            for k,a in rl['outputs'].items():
                b=rr['outputs'][k]
                assert m.endpoint_key(a)==m.endpoint_key(b) and a.history!=b.history
                assert a.history[:-1]==l.history and b.history[:-1]==r.history and a.history[-1]==b.history[-1]
                assert a.marked==b.marked==l.marked==r.marked==c.marked
                n+=1
    assert pairs==9 and n==81
    print('PASS 231 original diagnostics. 9 distinct retained arrivals in 3 groups, 9 unordered within-group comparisons, 81 matched next events. Mark fixed, unequal histories retained, identical next laws on the source fixture.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(Path(sys.argv[1]).resolve())
