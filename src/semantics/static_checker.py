"""
Static Semantic Checker for HLang Programming Language
"""

from functools import reduce
from typing import Dict, List, Set, Optional, Any, Tuple, Union, NamedTuple
from ..utils.visitor import ASTVisitor
from ..utils.nodes import (
    ASTNode, Program, ConstDecl, FuncDecl, Param, VarDecl, Assignment, 
    IfStmt, WhileStmt, ForStmt, ReturnStmt, BreakStmt, ContinueStmt, 
    ExprStmt, BlockStmt, IntType, FloatType, BoolType, StringType, 
    VoidType, ArrayType, IdLValue, ArrayAccessLValue, BinaryOp, UnaryOp, 
    FunctionCall, ArrayAccess, Identifier, IntegerLiteral, FloatLiteral, 
    BooleanLiteral, StringLiteral, ArrayLiteral
)
from .static_error import (
    StaticError, Redeclared, Undeclared, TypeMismatchInExpression,
    TypeMismatchInStatement, TypeCannotBeInferred, NoEntryPoint,
    MustInLoop
)

# Import marker classes with different names to avoid conflict  
from .static_error import Identifier as IdentifierMarker, Function as FunctionMarker

class StaticChecker(ASTVisitor):
    def visit_program(self, node: 'Program'): pass
    
    
    def visit_const_decl(self, node: 'ConstDecl'): pass
    
    
    def visit_func_decl(self, node: 'FuncDecl'): pass
    
    
    def visit_param(self, node: 'Param'): pass
    
    # Type system
    
    def visit_int_type(self, node: 'IntType'): pass
    
    
    def visit_float_type(self, node: 'FloatType'): pass
    
    
    def visit_bool_type(self, node: 'BoolType'): pass
    
    
    def visit_string_type(self, node: 'StringType'): pass
    
    
    def visit_void_type(self, node: 'VoidType'): pass
    
    
    def visit_array_type(self, node: 'ArrayType'): pass
    
    # Statements
    
    def visit_var_decl(self, node: 'VarDecl'): pass
    
    
    def visit_assignment(self, node: 'Assignment'): pass
    
    
    def visit_if_stmt(self, node: 'IfStmt'): pass
    
    
    def visit_while_stmt(self, node: 'WhileStmt'): pass
    
    
    def visit_for_stmt(self, node: 'ForStmt'): pass
    
    
    def visit_return_stmt(self, node: 'ReturnStmt'): pass
    
    
    def visit_break_stmt(self, node: 'BreakStmt'): pass
    
    
    def visit_continue_stmt(self, node: 'ContinueStmt'): pass
    
    
    def visit_expr_stmt(self, node: 'ExprStmt'): pass
    
    
    def visit_block_stmt(self, node: 'BlockStmt'): pass
    
    # Left-values
    
    def visit_id_lvalue(self, node: 'IdLValue'): pass
    
    
    def visit_array_access_lvalue(self, node: 'ArrayAccessLValue'): pass
    
    # Expressions
    
    def visit_binary_op(self, node: 'BinaryOp'): pass
    
    
    def visit_unary_op(self, node: 'UnaryOp'): pass
    
    
    def visit_function_call(self, node: 'FunctionCall'): pass
    
    
    def visit_array_access(self, node: 'ArrayAccess'): pass
    
    
    def visit_array_literal(self, node: 'ArrayLiteral'): pass
    
    
    def visit_identifier(self, node: 'Identifier'): pass
    
    # Literals
    
    def visit_integer_literal(self, node: 'IntegerLiteral'): pass
    
    
    def visit_float_literal(self, node: 'FloatLiteral'): pass
    
    
    def visit_boolean_literal(self, node: 'BooleanLiteral'): pass
    
    
    def visit_string_literal(self, node: 'StringLiteral'): pass
