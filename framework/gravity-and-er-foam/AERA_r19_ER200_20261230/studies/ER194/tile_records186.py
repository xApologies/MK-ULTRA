from pathlib import Path
import sqlite3
def check(r61, r62, closure):
    def open_read(p):
        return sqlite3.connect(Path(p).resolve().as_uri()+"?mode=ro&immutable=1",uri=True)
    a,b,d=map(open_read,(r61,r62,closure))
    try:
        for db in (a,b):
            assert db.execute("select status from open_debt where address='@open/tile_coupling_law'").fetchone()==('ACTIVE',)
            assert db.execute("select status from claims where address='@claim/tile_change_changes_relation'").fetchone()==('CURRENT',)
            assert db.execute("select status from equations where address='@eq/local_update_generator'").fetchone()==('OPEN',)
            tags=[(r[0],r[2],r[4]) for r in db.execute('select * from relations where id in (10,16,17,18,19,20) order by id')]
            assert tags==[(10,'CONDITIONS','CANDIDATE_DERIVED'),(16,'CHANGES','CURRENT_INTERPRETATION'),(17,'PROPAGATES_IN','CURRENT_INTERSECTION'),(18,'REQUIRES','WORKING_CANDIDATE'),(19,'APPENDS','WORKING_CANDIDATE'),(20,'CHANGES_FUTURE_AVAILABILITY_OF','R60_CANDIDATE')]
        assert a.execute("select status from equations where address='@eq/multiscale_update'").fetchone()==('WORKING_CANDIDATE',)
        assert a.execute("select status from objects where address='@object/chirality_tile'").fetchone()==('CURRENT',)
        assert b.execute("select status from claims where address='@claim/partner_not_forced'").fetchone()==('CURRENT_AUDIT',)
        print('PASS R61 and R62. Incident update requirement, open tile coupling and conditional influence on future generators.')
        rows=[r[2] for r in d.execute('select * from equations where label in ("E005","E006","E007","E008") order by label')]
        assert rows==['R_B := H_B','R_B^P = 𝓗_B','R_B^(¬P) = H_B^temporal','𝓡_0 = C × C']
        roles=[r[1:4] for r in d.execute('select * from dependencies where dependency_id in (19,20,21,23) order by dependency_id')]
        assert roles==[(5,'conditions',26),(6,'conditions',26),(4,'conditions',26),(27,'acts_on',6)]
        print('PASS Closure E005 to E008. Shared pair, History family and temporal record are typed separately.')
    finally:
        for db in (a,b,d):db.close()
