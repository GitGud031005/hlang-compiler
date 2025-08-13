"""
AST Generation module for HLang programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.HLangVisitor import HLangVisitor
from build.HLangParser import HLangParser
from src.utils.nodes import *

class ASTGeneration(HLangVisitor):
    def visitProgram(self, ctx: HLangParser.ProgramContext):
        return Program(self.visit(ctx.globconstlist()), self.visit(ctx.globfunclist()))

    def visitGlobconstlist(self, ctx: HLangParser.GlobconstlistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.constdeclstmt())
        tail = self.visit(ctx.globconsttail())
        return [ele] + tail

    def visitGlobconsttail(self, ctx: HLangParser.GlobconsttailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.constdeclstmt())
        tail = self.visit(ctx.globconsttail())
        return [ele] + tail

    def visitGlobfunclist(self, ctx: HLangParser.GlobfunclistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.funcdecl())
        tail = self.visit(ctx.globfunctail())
        return [ele] + tail

    def visitGlobfunctail(self, ctx: HLangParser.GlobfunctailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.funcdecl())
        tail = self.visit(ctx.globfunctail())
        return [ele] + tail

    def visitTypes(self, ctx: HLangParser.TypesContext):
        if ctx.primType():
            return self.visit(ctx.primType())
        return self.visit(ctx.compoType())

    def visitCompoType(self, ctx: HLangParser.CompoTypeContext):
        if ctx.arrayType():
            return self.visit(ctx.arrayType())
        return self.visit(ctx.funcType())

    def visitPrimType(self, ctx: HLangParser.PrimTypeContext):
        if ctx.INTTYPE():
            return IntType()
        if ctx.FLOATTYPE():
            return FloatType()
        if ctx.BOOLTYPE():
            return BoolType()
        if ctx.STRINGTYPE():
            return StringType()
        return VoidType()

    def visitArrayType(self, ctx: HLangParser.ArrayTypeContext):
        elem = self.visit(ctx.multiDim())
        size = int(ctx.INTLIT().getText())
        return ArrayType(elem, size)

    def visitMultiDim(self, ctx: HLangParser.MultiDimContext):
        if ctx.arrayType():
            return self.visit(ctx.arrayType())
        return self.visit(ctx.nonVoidType())

    def visitNonVoidType(self, ctx: HLangParser.NonVoidTypeContext):
        if ctx.arrayType():
            return self.visit(ctx.arrayType())
        if ctx.INTTYPE():
            return IntType()
        if ctx.FLOATTYPE():
            return FloatType()
        if ctx.BOOLTYPE():
            return BoolType()
        return StringType()

    # Not used
    def visitFuncType(self, ctx: HLangParser.FuncTypeContext):
        param_types = self.visit(ctx.typelist())
        return_type = self.visit(ctx.types())
        return (param_types, return_type)

    def visitTypelist(self, ctx: HLangParser.TypelistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.types())
        tail = self.visit(ctx.typetail())
        return [ele] + tail

    def visitTypetail(self, ctx: HLangParser.TypetailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.types())
        tail = self.visit(ctx.typetail())
        return [ele] + tail

    def visitExp(self, ctx: HLangParser.ExpContext):
        return self.visit(ctx.exp1())

    def visitExp1(self, ctx: HLangParser.Exp1Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp1())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp2())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp2())

    def visitExp2(self, ctx: HLangParser.Exp2Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp2())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp3())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp3())

    def visitExp3(self, ctx: HLangParser.Exp3Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp3())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp4())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp4())

    def visitExp4(self, ctx: HLangParser.Exp4Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp4())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp5())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp5())

    def visitExp5(self, ctx: HLangParser.Exp5Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp5())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp6())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp6())

    def visitExp6(self, ctx: HLangParser.Exp6Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp6())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp7())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp7())

    def visitExp7(self, ctx: HLangParser.Exp7Context):
        if ctx.getChildCount() == 3:
            left = self.visit(ctx.exp7())
            op = ctx.getChild(1).getText()
            right = self.visit(ctx.exp8())
            return BinaryOp(left, op, right)
        return self.visit(ctx.exp8())

    def visitExp8(self, ctx: HLangParser.Exp8Context):
        if ctx.getChildCount() == 2:
            op = ctx.getChild(0).getText()
            operand = self.visit(ctx.exp8())
            return UnaryOp(op, operand)
        return self.visit(ctx.exp9())

    def visitExp9(self, ctx: HLangParser.Exp9Context):
        if ctx.funcCall():
            return self.visit(ctx.funcCall())
        if ctx.arrAccess():
            return self.visit(ctx.arrAccess())
        if ctx.literals():
            return self.visit(ctx.literals())
        return Identifier(ctx.ID().getText())

    def visitFuncCall(self, ctx: HLangParser.FuncCallContext):
        func_name = self.visit(ctx.callable_())
        argl = self.visit(ctx.arglist())
        call = FunctionCall(func_name, argl)
        if ctx.accessList():
            return reduce(lambda acc, idx: ArrayAccess(acc, idx) ,self.visit(ctx.accessList()) , call)
        return call

    def visitCallable(self, ctx: HLangParser.CallableContext):
        # if ctx.INTTYPE():
        #     return IntType();
        # if ctx.FLOATTYPE():
        #     return FloatType();
        return Identifier(ctx.getText())

    def visitArglist(self, ctx: HLangParser.ArglistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.exp())
        tail = self.visit(ctx.argTail())
        return [ele] + tail

    def visitArgTail(self, ctx: HLangParser.ArgTailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.exp())
        tail = self.visit(ctx.argTail())
        return [ele] + tail

    def visitArrAccess(self, ctx: HLangParser.ArrAccessContext):
        base = Identifier(ctx.ID().getText())
        arr = reduce(lambda acc, idx: ArrayAccess(acc, idx) ,self.visit(ctx.accessList()) , base)
        if ctx.getChildCount() == 5:
            argl = self.visit(ctx.arglist())
            return FunctionCall(arr, argl)
        return arr

    def visitAccessList(self, ctx: HLangParser.AccessListContext):
        ele = self.visit(ctx.exp())
        tail = self.visit(ctx.accessTail())
        return [ele] + tail

    def visitAccessTail(self, ctx: HLangParser.AccessTailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.exp())
        tail = self.visit(ctx.accessTail())
        return [ele] + tail

    def visitLiterals(self, ctx: HLangParser.LiteralsContext):
        if ctx.prim_lit():
            return self.visit(ctx.prim_lit())
        if ctx.arr_lit():
            return self.visit(ctx.arr_lit())
        return self.visit(ctx.paren_lit())

    def visitPrim_lit(self, ctx: HLangParser.Prim_litContext):
        if ctx.INTLIT():
            return IntegerLiteral(int(ctx.INTLIT().getText()))
        if ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        if ctx.BOOLLIT():
            return BooleanLiteral(ctx.BOOLLIT().getText() == 'true')
        return StringLiteral(ctx.STRINGLIT().getText())

    def visitArr_lit(self, ctx: HLangParser.Arr_litContext):
        ele = self.visit(ctx.arrElesList())
        return ArrayLiteral(ele)

    def visitArrElesList(self, ctx: HLangParser.ArrElesListContext):
        if ctx.exp():
            ele = self.visit(ctx.exp())
            tail = self.visit(ctx.arrElesTail())
            return [ele] + tail
        if ctx.arr_lit():
            return [self.visit(ctx.arr_lit())]
        return []

    def visitArrElesTail(self, ctx: HLangParser.ArrElesTailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.exp())
        tail = self.visit(ctx.arrElesTail())
        return [ele] + tail

    def visitParen_lit(self, ctx: HLangParser.Paren_litContext):
        return self.visit(ctx.exp())

    def visitStmt(self, ctx: HLangParser.StmtContext):
        return self.visit(ctx.getChild(0))

    def visitExpstmt(self, ctx: HLangParser.ExpstmtContext):
        return ExprStmt(self.visit(ctx.exp()))

    def visitVardeclstmt(self, ctx: HLangParser.VardeclstmtContext):
        name = ctx.ID().getText()
        typ = self.visit(ctx.typeanno())
        val = self.visit(ctx.exp())
        return VarDecl(name, typ, val)

    def visitTypeanno(self, ctx: HLangParser.TypeannoContext):
        if ctx.nonVoidType():
            return self.visit(ctx.nonVoidType())
        elif ctx.arrayType():
            return self.visit(ctx.arrayType())
        return None

    def visitConstdeclstmt(self, ctx: HLangParser.ConstdeclstmtContext):
        name = ctx.ID().getText()
        typ = self.visit(ctx.typeanno())
        val = self.visit(ctx.exp())
        return ConstDecl(name, typ, val)

    def visitAssignstmt(self, ctx: HLangParser.AssignstmtContext):
        lval = self.visit(ctx.lvalue())
        rval = self.visit(ctx.exp())
        return Assignment(lval, rval)

    def visitLvalue(self, ctx: HLangParser.LvalueContext):
        if ctx.ID():
            return IdLValue(ctx.ID().getText())
        arr = self.visit(ctx.arrAccess())
        return ArrayAccessLValue(arr.array, arr.index)

    def visitCondistmt(self, ctx: HLangParser.CondistmtContext):
        cond = self.visit(ctx.exp())
        then_block = self.visit(ctx.blockstmt())
        elifs = self.visit(ctx.elseIfList())
        els = self.visit(ctx.elseBlock())
        return IfStmt(cond, then_block, elifs, els)

    def visitElseIfList(self, ctx: HLangParser.ElseIfListContext):
        if ctx.getChildCount() == 0:
            return []
        cond = self.visit(ctx.exp())
        block = self.visit(ctx.blockstmt())
        tail = self.visit(ctx.elseIfTail())
        return [(cond, block)] + tail

    def visitElseIfTail(self, ctx: HLangParser.ElseIfTailContext):
        if ctx.getChildCount() == 0:
            return []
        cond = self.visit(ctx.exp())
        block = self.visit(ctx.blockstmt())
        tail = self.visit(ctx.elseIfTail())
        return [(cond, block)] + tail

    def visitElse(self, ctx: HLangParser.ElseBlockContext):
        if ctx.blockstmt():
            return self.visit(ctx.blockstmt())
        return None

    def visitLoopstmt(self, ctx: HLangParser.LoopstmtContext):
        return self.visit(ctx.getChild(0))

    def visitWhile(self, ctx: HLangParser.WhileContext):
        cond = self.visit(ctx.exp())
        body = self.visit(ctx.blockstmt())
        return WhileStmt(cond, body)

    def visitFor(self,	ctx: HLangParser.ForContext):
        var = ctx.ID().getText()
        loop = self.visit(ctx.exp())
        body = self.visit(ctx.blockstmt())
        return ForStmt(var, loop, body)

    def visitControlstmt(self, ctx: HLangParser.ControlstmtContext):
        return self.visit(ctx.getChild(0))

    def visitBreak(self, ctx: HLangParser.BreakContext):
        return BreakStmt()

    def visitContinue(self, ctx: HLangParser.ContinueContext):
        return ContinueStmt()

    def visitReturn(self, ctx: HLangParser.ReturnContext):
        if ctx.exp():
            return ReturnStmt(self.visit(ctx.exp()))
        return ReturnStmt()

    def visitBlockstmt(self, ctx: HLangParser.BlockstmtContext):
        return BlockStmt(self.visit(ctx.stmtlist()))

    def visitStmtlist(self, ctx: HLangParser.StmtlistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.stmt())
        tail = self.visit(ctx.stmttail())
        return [ele] + tail

    def visitStmttail(self, ctx: HLangParser.StmttailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.stmt())
        tail = self.visit(ctx.stmttail())
        return [ele] + tail

    def visitFuncdecl(self, ctx: HLangParser.FuncdeclContext):
        name = ctx.ID().getText()
        params = self.visit(ctx.paramlist())
        ret_type = self.visit(ctx.types())
        block = self.visit(ctx.blockstmt())
        return FuncDecl(name, params, ret_type, block.statements)

    def visitParamlist(self, ctx: HLangParser.ParamlistContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.param())
        tail = self.visit(ctx.paramtail())
        return [ele] + tail

    def visitParamtail(self, ctx: HLangParser.ParamtailContext):
        if ctx.getChildCount() == 0:
            return []
        ele = self.visit(ctx.param())
        tail = self.visit(ctx.paramtail())
        return [ele] + tail

    def visitParam(self, ctx: HLangParser.ParamContext):
        name = ctx.ID().getText()
        typ = self.visit(ctx.nonVoidType())
        return Param(name, typ)
