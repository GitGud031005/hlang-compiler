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
    _BUILTINS: Dict[str, Tuple[List[type], type, bool]] = {
        "input":      ([], StringType, False),
        "print":      ([StringType], VoidType,  False),
        "int2str":    ([IntType],   StringType, True),
        "float2str":  ([FloatType], StringType, True),
        "bool2str":   ([BoolType],  StringType, True),
        "str2int":    ([StringType], IntType,   True),
        "str2float":  ([StringType], FloatType, True),
    }

    _PRIMS = (IntType, FloatType, BoolType, StringType)

    def visit_program(self, ast: Program, o=None):
        self._scopes: List[Dict[str, Tuple[str, Any]]] = [dict()]
        self._loop_depth = 0
        self._ret_stack: List[Any] = []
        self._seen_ret: List[bool] = []
        for c in ast.const_decls:
            if c.name in self._BUILTINS:
                raise Redeclared("Constant", c.name)
            self._declare_const_global(c)
        for f in ast.func_decls:
            if f.name in self._BUILTINS:
                raise Redeclared("Function", f.name)
            self._insert(self._scopes[0], f.name, "Function", ([p.param_type for p in f.params], f.return_type))
        main = self._scopes[0].get("main")
        if not (main and main[0] == "Function" and len(main[1][0]) == 0 and isinstance(main[1][1], VoidType)):
            raise NoEntryPoint()
        for f in ast.func_decls:
            self.visit_func_decl(f, None)
        return "Static checking passed"

    def _insert(self, scope: Dict[str, Tuple[str, Any]], name: str, kind: str, typ: Any):
        if name in scope:
            raise Redeclared(kind, name)
        scope[name] = (kind, typ)

    def _lookup(self, name: str, *, allow_function: bool) -> Tuple[str, Any]:
        if name in self._BUILTINS:
            if allow_function:
                p_cls, r_cls, _ = self._BUILTINS[name]
                return ("Function", ([cls() for cls in p_cls], r_cls()))
            raise Undeclared(IdentifierMarker(), name)
        for scope in reversed(self._scopes):
            if name in scope:
                kind, typ = scope[name]
                if kind == "Function" and not allow_function:
                    raise Undeclared(IdentifierMarker(), name)
                return (kind, typ)
        raise Undeclared(FunctionMarker() if allow_function else IdentifierMarker(), name)

    def _same_type(self, t1: Any, t2: Any) -> bool:
        if type(t1) is not type(t2):
            return False
        if isinstance(t1, ArrayType):
            return t1.size == t2.size and self._same_type(t1.element_type, t2.element_type)
        return True

    def _declare_const_global(self, c: ConstDecl):
        if isinstance(c.value, ArrayLiteral) and not c.value.elements:
            if c.type_annotation is None:
                raise TypeCannotBeInferred(c)
            if not isinstance(c.type_annotation, ArrayType) or c.type_annotation.size != 0:
                raise TypeMismatchInStatement(c)
            val_t = c.type_annotation
        else:
            val_t = self._infer_expr_type(c.value, allow_fn_call=False)
            if c.type_annotation and not self._same_type(c.type_annotation, val_t):
                raise TypeMismatchInStatement(c)
            if c.type_annotation:
                val_t = c.type_annotation
        self._insert(self._scopes[0], c.name, "Constant", val_t)

    def visit_func_decl(self, ast: FuncDecl, o=None):
        self._scopes.append(dict())
        seen: set[str] = set()
        for p in ast.params:
            if p.name in seen:
                raise Redeclared("Parameter", p.name)
            seen.add(p.name)
            self._insert(self._scopes[-1], p.name, "Parameter", p.param_type)
        self._ret_stack.append(ast.return_type)
        self._seen_ret.append(False)
        for s in ast.body:
            s.accept(self, None)
        if not isinstance(ast.return_type, VoidType) and not self._seen_ret[-1]:
            from ..utils.nodes import ReturnStmt
            raise TypeMismatchInStatement(ReturnStmt())
        self._seen_ret.pop()
        self._ret_stack.pop()
        self._scopes.pop()

    def visit_param(self, ast: Param, o=None):
        return ast.param_type

    def visit_var_decl(self, ast: VarDecl, o=None):
        if isinstance(ast.value, ArrayLiteral) and not ast.value.elements:
            if ast.type_annotation is None:
                raise TypeCannotBeInferred(ast)
            if not isinstance(ast.type_annotation, ArrayType) or ast.type_annotation.size != 0:
                raise TypeMismatchInStatement(ast)
            val_t = ast.type_annotation
        else:
            t = self._infer_expr_type(ast.value)
            if isinstance(t, VoidType):
                raise TypeMismatchInStatement(ast)
            if ast.type_annotation and not self._same_type(ast.type_annotation, t):
                raise TypeMismatchInStatement(ast)
            val_t = ast.type_annotation or t
        self._insert(self._scopes[-1], ast.name, "Variable", val_t)

    def visit_const_decl(self, ast: ConstDecl, o=None):
        raise Redeclared("Constant", ast.name)

    def visit_assignment(self, ast: Assignment, o=None):
        lhs_t = ast.lvalue.accept(self, None)
        if isinstance(ast.lvalue, IdLValue):
            kind, _ = self._lookup(ast.lvalue.name, allow_function=False)
            if kind in ("Constant", "Parameter"):
                raise TypeMismatchInStatement(ast)
        else:
            base = ast.lvalue.array
            while isinstance(base, ArrayAccess):
                base = base.array
            if isinstance(base, Identifier):
                kind, _ = self._lookup(base.name, allow_function=False)
                if kind in ("Constant", "Parameter"):
                    raise TypeMismatchInStatement(ast)
        rhs_t = self._infer_expr_type(ast.value)
        if not self._same_type(lhs_t, rhs_t):
            raise TypeMismatchInStatement(ast)

    def visit_expr_stmt(self, ast: ExprStmt, o=None):
        try:
            t = self._infer_expr_type(ast.expr)
        except TypeMismatchInExpression:
            raise TypeMismatchInStatement(ast)
        if not isinstance(t, VoidType):
            raise TypeMismatchInStatement(ast)

    def visit_block_stmt(self, ast: BlockStmt, o=None):
        if isinstance(o, dict) and o.get("share_scope"):
            for s in ast.statements:
                s.accept(self, None)
            return
        self._scopes.append(dict())
        for s in ast.statements:
            s.accept(self, None)
        self._scopes.pop()

    def visit_while_stmt(self, ast: WhileStmt, o=None):
        if not isinstance(self._infer_expr_type(ast.condition), BoolType):
            raise TypeMismatchInStatement(ast)
        self._loop_depth += 1
        ast.body.accept(self, None)
        self._loop_depth -= 1

    def visit_for_stmt(self, ast: ForStmt, o=None):
        it_t = self._infer_expr_type(ast.iterable)
        if not isinstance(it_t, ArrayType):
            raise TypeMismatchInStatement(ast)
        self._scopes.append(dict())
        self._insert(self._scopes[-1], ast.variable, "LoopVar", it_t.element_type)
        self._loop_depth += 1
        ast.body.accept(self, {"share_scope": True})
        self._loop_depth -= 1
        self._scopes.pop()

    def visit_break_stmt(self, ast: BreakStmt, o=None):
        if self._loop_depth == 0:
            raise MustInLoop(ast)

    def visit_continue_stmt(self, ast: ContinueStmt, o=None):
        if self._loop_depth == 0:
            raise MustInLoop(ast)

    def visit_if_stmt(self, ast: IfStmt, o=None):
        if not isinstance(self._infer_expr_type(ast.condition), BoolType):
            raise TypeMismatchInStatement(ast)
        ast.then_stmt.accept(self, None)
        for cond, blk in ast.elif_branches:
            if not isinstance(self._infer_expr_type(cond), BoolType):
                raise TypeMismatchInStatement(ast)
            blk.accept(self, None)
        if ast.else_stmt:
            ast.else_stmt.accept(self, None)

    def visit_return_stmt(self, ast: ReturnStmt, o=None):
        expect = self._ret_stack[-1]
        if self._seen_ret:
            self._seen_ret[-1] = True
        if ast.value is None:
            if not isinstance(expect, VoidType):
                raise TypeMismatchInStatement(ast)
        else:
            t = self._infer_expr_type(ast.value)
            if not self._same_type(t, expect):
                raise TypeMismatchInStatement(ast)

    def _infer_expr_type(self, e, allow_fn_call: bool = True) -> Any:
        return e.accept(self, allow_fn_call)

    def visit_integer_literal(self, ast: IntegerLiteral, o=None): return IntType()
    def visit_float_literal(self, ast: FloatLiteral, o=None):   return FloatType()
    def visit_boolean_literal(self, ast: BooleanLiteral, o=None): return BoolType()
    def visit_string_literal(self, ast: StringLiteral, o=None):  return StringType()

    def visit_array_literal(self, ast: ArrayLiteral, o=None):
        if not ast.elements:
            raise TypeCannotBeInferred(ast)
        ts = [self._infer_expr_type(x) for x in ast.elements]
        head = ts[0]
        for t in ts[1:]:
            if not self._same_type(head, t):
                raise TypeMismatchInExpression(ast)
        return ArrayType(head, len(ts))

    def visit_identifier(self, ast: Identifier, o=None):
        _, typ = self._lookup(ast.name, allow_function=False)
        return typ

    def visit_array_access(self, ast: ArrayAccess, o=None):
        if isinstance(ast.array, Identifier):
            try:
                kind, _ = self._lookup(ast.array.name, allow_function=True)
                if kind == "Function":
                    _ = self._infer_expr_type(ast.index)
                    raise TypeMismatchInExpression(ast)
            except Undeclared:
                pass
        arr_t = self._infer_expr_type(ast.array)
        idx_t = self._infer_expr_type(ast.index)
        if not isinstance(arr_t, ArrayType) or not isinstance(idx_t, IntType):
            raise TypeMismatchInExpression(ast)
        return arr_t.element_type

    def visit_id_lvalue(self, ast: IdLValue, o=None):
        _, typ = self._lookup(ast.name, allow_function=False)
        return typ

    def visit_array_access_lvalue(self, ast: ArrayAccessLValue, o=None):
        if isinstance(ast.array, Identifier):
            try:
                kind, _ = self._lookup(ast.array.name, allow_function=True)
                if kind == "Function":
                    _ = self._infer_expr_type(ast.index)
                    raise TypeMismatchInExpression(ast)
            except Undeclared:
                pass
        arr_t = self._infer_expr_type(ast.array)
        idx_t = self._infer_expr_type(ast.index)
        if not isinstance(arr_t, ArrayType) or not isinstance(idx_t, IntType):
            raise TypeMismatchInExpression(ast)
        return arr_t.element_type

    def visit_unary_op(self, ast: UnaryOp, o=None):
        t = self._infer_expr_type(ast.operand)
        if ast.operator in ("+", "-"):
            if isinstance(t, IntType):   return IntType()
            if isinstance(t, FloatType): return FloatType()
        if ast.operator == "!" and isinstance(t, BoolType):
            return BoolType()
        raise TypeMismatchInExpression(ast)

    def visit_binary_op(self, ast: BinaryOp, o=None):
        if ast.operator == ">>":
            return self._pipeline(ast, o)
        lt = self._infer_expr_type(ast.left)
        rt = self._infer_expr_type(ast.right)
        op = ast.operator
        if op == "+" and (isinstance(lt, StringType) or isinstance(rt, StringType)):
            other = rt if isinstance(lt, StringType) else lt
            if isinstance(other, self._PRIMS):
                return StringType()
            raise TypeMismatchInExpression(ast)
        if op in ("+", "-", "*", "/"):
            if isinstance(lt, StringType) or isinstance(rt, StringType):
                raise TypeMismatchInExpression(ast)
            if isinstance(lt, IntType) and isinstance(rt, IntType):
                return IntType()
            if isinstance(lt, (IntType, FloatType)) and isinstance(rt, (IntType, FloatType)):
                return FloatType()
            raise TypeMismatchInExpression(ast)
        if op == "%":
            if isinstance(lt, IntType) and isinstance(rt, IntType):
                return IntType()
            raise TypeMismatchInExpression(ast)
        if op in ("<", "<=", ">", ">="):
            if isinstance(lt, (IntType, FloatType)) and isinstance(rt, (IntType, FloatType)):
                return BoolType()
            raise TypeMismatchInExpression(ast)
        if op in ("==", "!="):
            if self._same_type(lt, rt):
                return BoolType()
            raise TypeMismatchInExpression(ast)
        if op in ("&&", "||"):
            if isinstance(lt, BoolType) and isinstance(rt, BoolType):
                return BoolType()
            raise TypeMismatchInExpression(ast)
        raise TypeMismatchInExpression(ast)

    def visit_function_call(self, ast: FunctionCall, o=None):
        fn = ast.function
        fn_name = fn.name if isinstance(fn, Identifier) else None
        if fn_name in self._BUILTINS:
            p_cls, r_cls, _ = self._BUILTINS[fn_name]
            expected = [cls() for cls in p_cls]
            ret_t = r_cls()
            self._check_call_sig(expected, ret_t, ast.args, ast)
            return ret_t
        if not o:
            raise Undeclared(FunctionMarker(), fn_name)
        kind, typ = self._lookup(fn_name, allow_function=True)
        if kind != "Function":
            raise Undeclared(FunctionMarker(), fn_name)
        param_ts, ret_t = typ
        self._check_call_sig(param_ts, ret_t, ast.args, ast)
        return ret_t

    def _check_call_sig(self, param_ts, ret_t, args, node: FunctionCall):
        if len(param_ts) != len(args):
            raise TypeMismatchInExpression(node)
        for exp_t, arg in zip(param_ts, args):
            if not self._same_type(exp_t, self._infer_expr_type(arg)):
                raise TypeMismatchInExpression(node)

    def _pipeline(self, ast: BinaryOp, o=None):
        left_t = self._infer_expr_type(ast.left)
        right = ast.right
        if isinstance(right, Identifier):
            kind, typ = self._lookup(right.name, allow_function=True)
            if kind != "Function":
                raise Undeclared(FunctionMarker(), right.name)
            ps, ret = typ
            if len(ps) != 1 or not self._same_type(ps[0], left_t):
                raise TypeMismatchInExpression(ast)
            return ret
        if isinstance(right, FunctionCall):
            fn_id = right.function if isinstance(right.function, Identifier) else None
            fn_name = fn_id.name if isinstance(fn_id, Identifier) else None
            if fn_name in self._BUILTINS and not self._BUILTINS[fn_name][2]:
                raise TypeMismatchInExpression(ast)
            kind, typ = self._lookup(fn_name, allow_function=True)
            if kind != "Function":
                raise Undeclared(FunctionMarker(), fn_name)
            ps, ret = typ
            all_arg_types = [left_t] + [self._infer_expr_type(a) for a in right.args]
            if len(all_arg_types) != len(ps):
                raise TypeMismatchInExpression(ast)
            for e, a in zip(ps, all_arg_types):
                if not self._same_type(e, a):
                    raise TypeMismatchInExpression(ast)
            return ret
        raise TypeMismatchInExpression(ast)

    def visit_int_type(self, ast: IntType, o=None):    return IntType()
    def visit_float_type(self, ast: FloatType, o=None): return FloatType()
    def visit_bool_type(self, ast: BoolType, o=None):   return BoolType()
    def visit_string_type(self, ast: StringType, o=None): return StringType()
    def visit_void_type(self, ast: VoidType, o=None):   return VoidType()
    def visit_array_type(self, ast: ArrayType, o=None): return ast

    def check_program(self, ast: Program):
        return self.visit_program(ast, None)
