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
    def visit(self, node, o):
        return node.accept(self, o)
    def visit_program(self, node: 'Program', o): pass
    
    
    def visit_const_decl(self, node: 'ConstDecl', o): pass
    
    
    def visit_func_decl(self, node: 'FuncDecl', o): pass
    
    
    def visit_param(self, node: 'Param', o): pass
    
    # Type system
    
    def visit_int_type(self, node: 'IntType', o): pass
    
    
    def visit_float_type(self, node: 'FloatType', o): pass
    
    
    def visit_bool_type(self, node: 'BoolType', o): pass
    
    
    def visit_string_type(self, node: 'StringType', o): pass
    
    
    def visit_void_type(self, node: 'VoidType', o): pass
    
    
    def visit_array_type(self, node: 'ArrayType', o): pass
    
    # Statements
    
    def visit_var_decl(self, node: 'VarDecl', o): pass
    
    
    def visit_assignment(self, node: 'Assignment', o): pass
    
    
    def visit_if_stmt(self, node: 'IfStmt', o): pass
    
    
    def visit_while_stmt(self, node: 'WhileStmt', o): pass
    
    
    def visit_for_stmt(self, node: 'ForStmt', o): pass
    
    
    def visit_return_stmt(self, node: 'ReturnStmt', o): pass
    
    
    def visit_break_stmt(self, node: 'BreakStmt', o): pass
    
    
    def visit_continue_stmt(self, node: 'ContinueStmt', o): pass
    
    
    def visit_expr_stmt(self, node: 'ExprStmt', o): pass
    
    
    def visit_block_stmt(self, node: 'BlockStmt', o): pass
    
    # Left-values
    
    def visit_id_lvalue(self, node: 'IdLValue', o): pass
    
    
    def visit_array_access_lvalue(self, node: 'ArrayAccessLValue', o): pass
    
    # Expressions
    
    def visit_binary_op(self, node: 'BinaryOp', o): pass
    
    
    def visit_unary_op(self, node: 'UnaryOp', o): pass
    
    
    def visit_function_call(self, node: 'FunctionCall', o): pass
    
    
    def visit_array_access(self, node: 'ArrayAccess', o): pass
    
    
    def visit_array_literal(self, node: 'ArrayLiteral', o): pass
    
    
    def visit_identifier(self, node: 'Identifier', o): pass
    
    # Literals
    
    def visit_integer_literal(self, node: 'IntegerLiteral', o): pass
    
    
    def visit_float_literal(self, node: 'FloatLiteral', o): pass
    
    
    def visit_boolean_literal(self, node: 'BooleanLiteral', o): pass
    
    
    def visit_string_literal(self, node: 'StringLiteral', o): pass

    def check_program(self, node: 'Program'):
        self.visit(node, None)
