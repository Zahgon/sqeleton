"""Expressions bound to a specific database"""

import inspect
from functools import wraps
from typing import Union, TYPE_CHECKING

from runtype import dataclass

from .abcs import AbstractDatabase, AbstractCompiler
from .queries.ast_classes import ExprNode, TablePath, Compilable
from .queries.api import table
from .schema import create_schema


@dataclass
class BoundNode(ExprNode):
    database: AbstractDatabase
    node: Compilable

    def __getattr__(self, attr):
        value = getattr(self.node, attr)
        if inspect.ismethod(value):

            @wraps(value)
            def bound_method(*args, **kw):
                pass

            return bound_method
        return value

    def query(self, res_type=list):
        return self.database.query(self.node, res_type=res_type)

    @property
    def type(self):
        pass

    def compile(self, c: AbstractCompiler) -> str:
        assert c.database is self.database
        return c.compile_elem(self.node)


def bind_node(node, database):
    pass


ExprNode.bind = bind_node


@dataclass
class BoundTable(BoundNode):  # ITable
    database: AbstractDatabase
    node: TablePath

    def with_schema(self, schema):
        pass

    def query_schema(self, *, refine: bool = True, refine_where = None, case_sensitive=True):
        pass

    @property
    def schema(self):
        pass


def bound_table(database: AbstractDatabase, table_path: Union[TablePath, str, tuple], **kw):
    pass


if TYPE_CHECKING:
    class BoundTable(BoundTable, TablePath):
        pass
