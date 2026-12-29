"""Use pinned inputs. Keep recovery on the construction side of the interface."""
from itertools import product
from dataclasses import fields

def check(data, r7, r8, r9, contract):
    c=data['construction']
    assert c['identifications']==['l_12 ~ r_11']
    assert c['shared_state_label']=='N' and not c['empty_set_mutated']
    assert c['fusion_relation']=='eta_star=(q,(L,l_12),(R,r_11),rho_star,FUSE)'
    assert data['interface']['contact_satisfied'] and data['interface']['boundary_eligible']
    assert data['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert data['operator']=='F_NN_0'
    # Read the side-specific injection and invert ON ITS IMAGE.
    q=r7['q']
    inverse={}
    for s in 'AB':
        mat=data['input_'+s]['matrix']
        pairs={r7['qrep'](z):z for z in r7[s]}
        assert len(pairs)==len(r7[s])==4
        assert all(r7['label_raw']((s,i,j))==(mat[i][j]=='E') for i,j in product(range(2),repeat=2))
        inverse[s]=pairs
    assert set(inverse['A']) & set(inverse['B'])=={q}
    assert r7['M_Q'](q)==q and r7['label_Q'](q)==0
    a,b=inverse['A'][q],inverse['B'][q]
    assert a==r7['a_star'] and b==r7['b_star']==r7['M_raw'](a)
    # ER121 product chart. Only the lower pair is identified.
    u,v=a+(1,),b+(1,)
    assert (u,v)==(('A',0,1,1),('B',0,0,1))
    assert all((r7['label_raw'](z[:3]) ^ z[3])==1 for z in (u,v))
    def lift_quot(z):
        return q if z in (a+(0,),b+(0,)) else z
    images={s:{lift_quot(z+(h,)) for z in r7[s] for h in (0,1)} for s in 'AB'}
    assert len(images['A']|images['B'])==15
    assert images['A']&images['B']=={q} and u!=v
    # A map on the quotient alone cannot flip the shared lower class to both partners.
    assert lift_quot(a+(0,))==lift_quot(b+(0,)) and lift_quot(u)!=lift_quot(v)
    print('PASS R01/R02/R07. Each restricted inverse uniquely recovers its lower null. In the product chart 15 classes remain. The B role locates v, but flipping both representatives fails descent.')
    assert {'provenance','source_order','witness'}<=set(contract['maps']['R2_seam']['forgets'])
    assert {'provenance','witness','ordered_source_images'}<=set(contract['maps']['R3_full']['retains'])
    assert r8['R2'](r8['F_AB'])==r8['R2'](r8['F_BA'])
    assert r8['R3'](r8['F_AB'])!=r8['R3'](r8['F_BA'])
    assert r8['R3'](r8['F_AB'])[-1]=='eta_AB'
    assert [x.name for x in fields(r9['FusionRecord'])]==['carrier','ordered_sources','seam','chirality','opposition','balance','content']
    x,y=r9['y1'],r9['y2']
    assert r9['read_R3'](x)==r9['read_R3'](y)
    assert r9['read_RH'](x)!=r9['read_RH'](y)
    assert len(r9['read_R3'](x))==7
    for route in (r9['p1'],r9['p2'],r9['loop']):
        for a in (x,y):
            out=r9['transport_prov'](a,route)
            assert out.F==a.F and out.history==a.history+route
            assert r9['read_R3'](a)==r9['read_R3'](out)
    print('PASS R08 reads ordered sources and witness at R3. R09 reads route differences at RH while appending each supplied word leaves the structural record fixed.')

