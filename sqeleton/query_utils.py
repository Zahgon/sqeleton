"Module for query utilities that didn't make it into the query-builder (yet)"

from contextlib import suppress

from sqeleton.databases import DbPath, QueryError, Oracle
from sqeleton.queries import table, commit, Expr


def _drop_table_oracle(name: DbPath):
    t = table(name)
    # Experience shows double drop is necessary
    with suppress(QueryError):
        yield t.drop()
        yield t.drop()
    yield commit


def _drop_table(name: DbPath):
    t = table(name)
    yield t.drop(if_exists=True)
    yield commit


def drop_table(db, tbl):
    if isinstance(db, Oracle):
        db.query(_drop_table_oracle(tbl))
    else:
        db.query(_drop_table(tbl))


def _append_to_table_oracle(path: DbPath, expr: Expr):
    """See append_to_table"""
    pass


def _append_to_table(path: DbPath, expr: Expr):
    """Append to table"""
    pass


def append_to_table(db, path, expr):
    pass
