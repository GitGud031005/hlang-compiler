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
    # Definitions
    BUILTINS: Dict[str, Tuple[List[type], type, bool]] = {
        "input":      ([], StringType, False),
        "print":      ([StringType], VoidType,  False),
        "int2str":    ([IntType],   StringType, True),
        "float2str":  ([FloatType], StringType, True),
        "bool2str":   ([BoolType],  StringType, True),
        "str2int":    ([StringType], IntType,   True),
        "str2float":  ([StringType], FloatType, True),
    }
    PRIMS = (IntType, FloatType, BoolType, StringType)

    # Helper Functions
    def insert_to_scope(self, scope: Dict[str, Tuple[str, Any]], name, kind, typ):
        if name in scope:
            raise Redeclared(kind, name)
        scope[name] = (kind, typ)
    
    def lookup(self, name: str, allow_function: bool) -> Tuple[str, Any]:
        if name in self.BUILTINS:
            if allow_function:
                param_typ, ret_typ, _ = self.BUILTINS[name]
                return ("Function", ([t() for t in param_typ], ret_typ()))
            raise Undeclared(IdentifierMarker(), name)
        for scope in reversed(self.scopes):
            if name in scope:
                kind, typ = scope[name]
                if kind == "Function" and not allow_function:
                    raise Undeclared(IdentifierMarker(), name)
                return (kind, typ)
        if allow_function:
            raise Undeclared(FunctionMarker(), name)
        else:
            raise Undeclared(IdentifierMarker(), name)

    def r_same_type(self, t1: Any, t2: Any) -> bool:
        if type(t1) is not type(t2):
            return False
        if isinstance(t1, ArrayType):
            return t1.size == t2.size and self.r_same_type(t1.element_type, t2.element_type)
        return True
    
    def expr_type(self, e, allow_fn_call: bool = True) -> Any:
        return self.visit(e, allow_fn_call)

    def check_call(self, param_ts, ret_t, args, node: FunctionCall):
        if len(param_ts) != len(args):
            raise TypeMismatchInExpression(node)
        for exp_t, arg in zip(param_ts, args):
            if not self.r_same_type(exp_t, self.expr_type(arg)):
                raise TypeMismatchInExpression(node)

    def pipeline(self, node: BinaryOp, o=None):
        left_t = self.expr_type(node.left)
        right = node.right
        if isinstance(right, Identifier):
            kind, typ = self.lookup(right.name, allow_function=True)
            if kind != "Function":
                raise Undeclared(FunctionMarker(), right.name)
            ps, ret = typ
            if len(ps) != 1 or not self.r_same_type(ps[0], left_t):
                raise TypeMismatchInExpression(node)
            return ret
        if isinstance(right, FunctionCall):
            fn_id = right.function if isinstance(right.function, Identifier) else None
            fn_name = fn_id.name if isinstance(fn_id, Identifier) else None
            if fn_name in self.BUILTINS and not self.BUILTINS[fn_name][2]:
                raise TypeMismatchInExpression(node)
            kind, typ = self.lookup(fn_name, allow_function=True)
            if kind != "Function":
                raise Undeclared(FunctionMarker(), fn_name)
            ps, ret = typ
            all_arg_types = [left_t] + [self.expr_type(a) for a in right.args]
            if len(all_arg_types) != len(ps):
                raise TypeMismatchInExpression(node)
            for e, a in zip(ps, all_arg_types):
                if not self.r_same_type(e, a):
                    raise TypeMismatchInExpression(node)
            return ret
        raise TypeMismatchInExpression(node)

    # Program and declarations
    def check_program(self, node: Program):
        return self.visit_program(node, None)
    
    def visit(self, node, o):
        return node.accept(self, o)
    
    def visit_program(self, node: Program, o=None):
        self.scopes: List[Dict[str, Tuple[str, Any]]] = [dict()]
        self.loops = 0
        self.ret_stack: List[Any] = []
        self.ret_flag: List[bool] = []
        for c in node.const_decls:
            self.visit(c, None)
        for f in node.func_decls:
            if f.name in self.BUILTINS:
                raise Redeclared("Function", f.name)
            self.insert_to_scope(self.scopes[0], f.name, "Function", ([p.param_type for p in f.params], f.return_type))
        main = self.scopes[0].get("main")
        if not (main and main[0] == "Function" and len(main[1][0]) == 0 and isinstance(main[1][1], VoidType)):
            raise NoEntryPoint()
        for f in node.func_decls:
            self.visit_func_decl(f, None)
        return "Static checking passed"

    def visit_const_decl(self, node: ConstDecl, o=None):
        if len(self.scopes) != 1:
            # Keep prior behavior of rejecting local consts.
            raise Redeclared("Constant", node.name)
        if node.name in self.BUILTINS:
            raise Redeclared("Constant", node.name)
        if isinstance(node.value, ArrayLiteral) and not node.value.elements:
            if node.type_annotation is None:
                raise TypeCannotBeInferred(node)
            if not isinstance(node.type_annotation, ArrayType) or node.type_annotation.size != 0:
                raise TypeMismatchInStatement(node)
            val_type = node.type_annotation
        else:
            val_type = self.expr_type(node.value, allow_fn_call=False)
            if node.type_annotation and not self.r_same_type(node.type_annotation, val_type):
                raise TypeMismatchInStatement(node)
            if node.type_annotation:
                val_type = node.type_annotation
        self.insert_to_scope(self.scopes[0], node.name, "Constant", val_type)

    def visit_func_decl(self, node: FuncDecl, o=None):
        self.scopes.append(dict())
        reduce(lambda x,y: self.visit(y,x) + x, node.params,[])
        self.ret_stack.append(node.return_type)
        self.ret_flag.append(False)
        for s in node.body:
            self.visit(s, None)
        if not isinstance(node.return_type, VoidType) and not self.ret_flag[-1]:
            raise TypeMismatchInStatement(ReturnStmt())
        self.ret_flag.pop()
        self.ret_stack.pop()
        self.scopes.pop()

    def visit_param(self, node: Param, o=None):
        if node.name in o:
            raise Redeclared("Parameter", node.name)
        self.insert_to_scope(self.scopes[-1], node.name, "Parameter", node.param_type)
        return [node.name]

    # Type system
    def visit_int_type(self, node: IntType, o=None):    return IntType()
    def visit_float_type(self, node: FloatType, o=None): return FloatType()
    def visit_bool_type(self, node: BoolType, o=None):   return BoolType()
    def visit_string_type(self, node: StringType, o=None): return StringType()
    def visit_void_type(self, node: VoidType, o=None):   return VoidType()
    def visit_array_type(self, node: ArrayType, o=None): return node

    # Statements
    def visit_var_decl(self, node: VarDecl, o=None):
        if isinstance(node.value, ArrayLiteral) and not node.value.elements:
            if node.type_annotation is None:
                raise TypeCannotBeInferred(node)
            if not isinstance(node.type_annotation, ArrayType) or node.type_annotation.size != 0:
                raise TypeMismatchInStatement(node)
            val_type = node.type_annotation
        else:
            typ = self.expr_type(node.value)
            if isinstance(typ, VoidType):
                raise TypeMismatchInStatement(node)
            if node.type_annotation and not self.r_same_type(node.type_annotation, typ):
                raise TypeMismatchInStatement(node)
            val_type = node.type_annotation or typ
        self.insert_to_scope(self.scopes[-1], node.name, "Variable", val_type)

    def visit_assignment(self, node: Assignment, o=None):
        lhs_typ = self.visit(node.lvalue, None)
        if isinstance(node.lvalue, IdLValue):
            kind, _ = self.lookup(node.lvalue.name, allow_function=False)
            if kind in ("Constant", "Parameter"):
                raise TypeMismatchInStatement(node)
        else:
            base = node.lvalue.array
            while isinstance(base, ArrayAccess):
                base = base.array
            if isinstance(base, Identifier):
                kind, _ = self.lookup(base.name, allow_function=False)
                if kind in ("Constant", "Parameter"):
                    raise TypeMismatchInStatement(node)
        rhs_typ = self.expr_type(node.value)
        if not self.r_same_type(lhs_typ, rhs_typ):
            raise TypeMismatchInStatement(node)

    def visit_if_stmt(self, node: IfStmt, o=None):
        if not isinstance(self.expr_type(node.condition), BoolType):
            raise TypeMismatchInStatement(node)
        self.visit(node.then_stmt, None)
        for cond, blk in node.elif_branches:
            if not isinstance(self.expr_type(cond), BoolType):
                raise TypeMismatchInStatement(node)
            self.visit(blk, None)
        if node.else_stmt:
            self.visit(node.else_stmt, None)

    def visit_while_stmt(self, node: WhileStmt, o=None):
        if not isinstance(self.expr_type(node.condition), BoolType):
            raise TypeMismatchInStatement(node)
        self.loops += 1
        self.visit(node.body, None)
        self.loops -= 1

    def visit_for_stmt(self, node: ForStmt, o=None):
        it_t = self.expr_type(node.iterable)
        if not isinstance(it_t, ArrayType):
            raise TypeMismatchInStatement(node)
        self.scopes.append(dict())
        self.insert_to_scope(self.scopes[-1], node.variable, "LoopVar", it_t.element_type)
        self.loops += 1
        self.visit(node.body, {"share_scope": True})
        self.loops -= 1
        self.scopes.pop()

    def visit_return_stmt(self, node: ReturnStmt, o=None):
        expect = self.ret_stack[-1]
        if self.ret_flag:
            self.ret_flag[-1] = True
        if node.value is None:
            if not isinstance(expect, VoidType):
                raise TypeMismatchInStatement(node)
        else:
            t = self.expr_type(node.value)
            if not self.r_same_type(t, expect):
                raise TypeMismatchInStatement(node)

    def visit_break_stmt(self, node: BreakStmt, o=None):
        if self.loops == 0:
            raise MustInLoop(node)

    def visit_continue_stmt(self, node: ContinueStmt, o=None):
        if self.loops == 0:
            raise MustInLoop(node)

    def visit_expr_stmt(self, node: ExprStmt, o=None):
        try:
            t = self.expr_type(node.expr)
        except TypeMismatchInExpression:
            raise TypeMismatchInStatement(node)
        if not isinstance(t, VoidType):
            raise TypeMismatchInStatement(node)

    def visit_block_stmt(self, node: BlockStmt, o=None):
        if isinstance(o, dict) and o.get("share_scope"):
            for s in node.statements:
                self.visit(s, None)
            return
        self.scopes.append(dict())
        for s in node.statements:
            self.visit(s, None)
        self.scopes.pop()

    # Left-values
    def visit_id_lvalue(self, node: IdLValue, o=None):
        _, typ = self.lookup(node.name, allow_function=False)
        return typ

    def visit_array_access_lvalue(self, node: ArrayAccessLValue, o=None):
        if isinstance(node.array, Identifier):
            try:
                kind, _ = self.lookup(node.array.name, allow_function=True)
                if kind == "Function":
                    _ = self.expr_type(node.index)
                    raise TypeMismatchInExpression(node)
            except Undeclared:
                pass
        arr_t = self.expr_type(node.array)
        idx_t = self.expr_type(node.index)
        if not isinstance(arr_t, ArrayType) or not isinstance(idx_t, IntType):
            raise TypeMismatchInExpression(node)
        return arr_t.element_type

    # Expressions
    def visit_identifier(self, node: Identifier, o=None):
        _, typ = self.lookup(node.name, allow_function=False)
        return typ

    def visit_array_access(self, node: ArrayAccess, o=None):
        if isinstance(node.array, Identifier):
            try:
                kind, _ = self.lookup(node.array.name, allow_function=True)
                if kind == "Function":
                    _ = self.expr_type(node.index)
                    raise TypeMismatchInExpression(node)
            except Undeclared:
                pass
        arr_t = self.expr_type(node.array)
        idx_t = self.expr_type(node.index)
        if not isinstance(arr_t, ArrayType) or not isinstance(idx_t, IntType):
            raise TypeMismatchInExpression(node)
        return arr_t.element_type

    def visit_unary_op(self, node: UnaryOp, o=None):
        t = self.expr_type(node.operand)
        if node.operator in ("+", "-"):
            if isinstance(t, IntType):   return IntType()
            if isinstance(t, FloatType): return FloatType()
        if node.operator == "!" and isinstance(t, BoolType):
            return BoolType()
        raise TypeMismatchInExpression(node)

    def visit_binary_op(self, node: BinaryOp, o=None):
        if node.operator == ">>":
            return self.pipeline(node, o)
        lt = self.expr_type(node.left)
        rt = self.expr_type(node.right)
        op = node.operator
        if op == "+" and (isinstance(lt, StringType) or isinstance(rt, StringType)):
            other = rt if isinstance(lt, StringType) else lt
            if isinstance(other, self.PRIMS):
                return StringType()
            raise TypeMismatchInExpression(node)
        if op in ("+", "-", "*", "/"):
            if isinstance(lt, StringType) or isinstance(rt, StringType):
                raise TypeMismatchInExpression(node)
            if isinstance(lt, IntType) and isinstance(rt, IntType):
                return IntType()
            if isinstance(lt, (IntType, FloatType)) and isinstance(rt, (IntType, FloatType)):
                return FloatType()
            raise TypeMismatchInExpression(node)
        if op == "%":
            if isinstance(lt, IntType) and isinstance(rt, IntType):
                return IntType()
            raise TypeMismatchInExpression(node)
        if op in ("<", "<=", ">", ">="):
            if isinstance(lt, (IntType, FloatType)) and isinstance(rt, (IntType, FloatType)):
                return BoolType()
            raise TypeMismatchInExpression(node)
        if op in ("==", "!="):
            if self.r_same_type(lt, rt):
                return BoolType()
            raise TypeMismatchInExpression(node)
        if op in ("&&", "||"):
            if isinstance(lt, BoolType) and isinstance(rt, BoolType):
                return BoolType()
            raise TypeMismatchInExpression(node)
        raise TypeMismatchInExpression(node)

    def visit_function_call(self, node: FunctionCall, o=None):
        fn = node.function
        fn_name = fn.name if isinstance(fn, Identifier) else None
        if fn_name in self.BUILTINS:
            param_typ, ret_typ, _ = self.BUILTINS[fn_name]
            expected = [cls() for cls in param_typ]
            ret_t = ret_typ()
            self.check_call(expected, ret_t, node.args, node)
            return ret_t
        if not o:
            raise Undeclared(FunctionMarker(), fn_name)
        kind, typ = self.lookup(fn_name, allow_function=True)
        if kind != "Function":
            raise Undeclared(FunctionMarker(), fn_name)
        param_ts, ret_t = typ
        self.check_call(param_ts, ret_t, node.args, node)
        return ret_t

    def visit_array_literal(self, node: ArrayLiteral, o=None):
        if not node.elements:
            raise TypeCannotBeInferred(node)
        ts = [self.expr_type(x) for x in node.elements]
        head = ts[0]
        for t in ts[1:]:
            if not self.r_same_type(head, t):
                raise TypeMismatchInExpression(node)
        return ArrayType(head, len(ts))

    # Literals
    def visit_integer_literal(self, node: IntegerLiteral, o=None): return IntType()
    def visit_float_literal(self, node: FloatLiteral, o=None):   return FloatType()
    def visit_boolean_literal(self, node: BooleanLiteral, o=None): return BoolType()
    def visit_string_literal(self, node: StringLiteral, o=None):  return StringType()
