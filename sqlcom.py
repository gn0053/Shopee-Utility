import sqlite3
from contextlib import closing

def sqlExecute(statement, param=[], get_all=True):
    db_repository = "Resources\\db\\ver.db"
    # try:
    #     with closing(sqlite3.connect(db_repository), 11.0, check_same_thread = False) as con, con, closing(con.cursor()) as cur:
    #         if param:
    #             cur.execute(statement, param)
    #         else:
    #             cur.execute(statement)
    #         if get_all:
    #             return cur.fetchall()
    #         else:
    #             return cur.fetchone()
    # except:
    #     pass
    with closing(sqlite3.connect(db_repository)) as con, closing(con.cursor()) as cur:
        if param:
            cur.execute(statement, param)
            
        else:
            cur.execute(statement)

        con.commit()
        if get_all:
            return cur.fetchall()
        else:
            return cur.fetchone()