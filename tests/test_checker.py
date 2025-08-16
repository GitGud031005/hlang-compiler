from utils import Checker


def test_001():
    """Test a valid program that should pass all checks"""
    source = """
const PI: float = 3.14;
func main() -> void {
    let x: int = 5;
    let y = x + 1;
}
"""
    expected = "Static checking passed"
    # Just check that it doesn't return an error
    assert Checker(source).check_from_source() == expected

def test_002():
    """Test redeclared variable error"""
    source = """
func main() -> void {
    let x: int = 5;
    let x: int = 10;
}
"""
    expected = "Redeclared Variable: x"
    assert Checker(source).check_from_source() == expected

def test_003():
    """Test undeclared identifier error"""
    source = """
func main() -> void {
    let x = y + 1;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == expected

def test_004():
    """Test type mismatch error"""
    source = """
func main() -> void {
    let x: int = "hello";
}
"""
    expected = "Type Mismatch In Statement: VarDecl(x, int, StringLiteral('hello'))"
    assert Checker(source).check_from_source() == expected

def test_005():
    """Test no main function error"""
    source = """
func hello() -> void {
    let x: int = 5;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected

def test_006():
    """Test break not in loop error"""
    source = """
func main() -> void {
    break;
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == expected

def test_007():
    """Undeclared function used inside main"""
    source = """
func main() -> void {
    foo();
}
"""
    expected = "Undeclared Function: foo"
    assert Checker(source).check_from_source() == expected


def test_008():
    """Undeclared identifier used in expression"""
    source = """
func main() -> void {
    let x = y + 1;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == expected


def test_009():
    """Break outside of any loop"""
    source = """
func main() -> void {
    break;
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == expected


def test_010():
    """Continue outside of any loop"""
    source = """
func main() -> void {
    continue;
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == expected


def test_011():
    """No main function present"""
    source = """
func hello() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_012():
    """main has wrong return type (non-void)"""
    source = """
func main() -> int { return 0; }
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_013():
    """main has parameters (not allowed)"""
    source = """
func main(n: int) -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_014():
    """Redeclare variable in same scope"""
    source = """
func main() -> void {
    let x: int = 1;
    let x: int = 2;
}
"""
    expected = "Redeclared Variable: x"
    assert Checker(source).check_from_source() == expected


def test_015():
    """Redeclare variable across same block (after nested block)"""
    source = """
func main() -> void {
    let a: int = 1;
    {
        let a: int = 2; // shadow ok
    }
    let a: int = 3;     // redeclare in same scope -> error
}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == expected


def test_016():
    """Redeclare constant globally"""
    source = """
const X: int = 1;
const X: int = 2;
func main() -> void {}
"""
    expected = "Redeclared Constant: X"
    assert Checker(source).check_from_source() == expected


def test_017():
    """Constant then function with same name 'main' (function must be unique)"""
    source = """
const main: int = 1;
func main() -> void {}
"""
    expected = "Redeclared Function: main"
    assert Checker(source).check_from_source() == expected


def test_018():
    """Redeclare function name"""
    source = """
func foo() -> void {}
func foo() -> void {}
func main() -> void {}
"""
    expected = "Redeclared Function: foo"
    assert Checker(source).check_from_source() == expected


def test_019():
    """Redeclare parameter in function header"""
    source = """
func f(a: int, a: int) -> void {}
func main() -> void {}
"""
    expected = "Redeclared Parameter: a"
    assert Checker(source).check_from_source() == expected


def test_020():
    """Use param name as local variable in same scope (redeclared)"""
    source = """
func f(a: int) -> void {
    let a: int = 2;
}
func main() -> void {}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == expected


def test_021():
    """Undeclared identifier on RHS assignment"""
    source = """
func main() -> void {
    let x: int = 0;
    x = y;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == expected


def test_022():
    """Assign to undeclared identifier (LHS)"""
    source = """
func main() -> void {
    y = 1;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == expected


def test_023():
    """Call undeclared built-in-like name"""
    source = """
func main() -> void {
    print1("hi");
}
"""
    expected = "Undeclared Function: print1"
    assert Checker(source).check_from_source() == expected


def test_024():
    """Break valid only inside while"""
    source = """
func main() -> void {
    while(true) {
        break;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_025():
    """Continue valid only inside for"""
    source = """
func main() -> void {
    for (i in [1,2,3]) {
        continue;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_026():
    """Continue outside loop -> error"""
    source = """
func main() -> void {
    { continue; }
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == expected


def test_027():
    """If with non-bool condition 1 -> error"""
    source = """
func main() -> void {
    if (1) { }
}
"""
    expected = "Type Mismatch In Statement: IfStmt(condition=IntegerLiteral(1), then_stmt=BlockStmt([]))"
    assert Checker(source).check_from_source() == expected


def test_028():
    """While with non-bool condition string -> error"""
    source = """
func main() -> void {
    while("s") {}
}
"""
    expected = "Type Mismatch In Statement: WhileStmt(StringLiteral('s'), BlockStmt([]))"
    assert Checker(source).check_from_source() == expected


def test_029():
    """For with non-array iterable -> error"""
    source = """
func main() -> void {
    for (x in 42) {}
}
"""
    expected = "Type Mismatch In Statement: ForStmt(x, IntegerLiteral(42), BlockStmt([]))"
    assert Checker(source).check_from_source() == expected


def test_030():
    """Assign to constant -> error"""
    source = """
const A: int = 5;
func main() -> void {
    A = 6;
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(A), IntegerLiteral(6))"
    assert Checker(source).check_from_source() == expected


def test_031():
    """main calling itself is allowed (declared)"""
    source = """
func main() -> void { main(); }
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_032():
    """Function arity mismatch (too many args)"""
    source = """
func f(a: int) -> void {}
func main() -> void { f(1,2); }
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(f), [IntegerLiteral(1), IntegerLiteral(2)]))"
    assert Checker(source).check_from_source() == expected


def test_033():
    """Function arity mismatch (too few args)"""
    source = """
func f(a: int, b: int) -> void {}
func main() -> void { f(1); }
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(f), [IntegerLiteral(1)]))"
    assert Checker(source).check_from_source() == expected


def test_034():
    """Function argument type mismatch"""
    source = """
func f(a: int) -> void {}
func main() -> void { f(true); }
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(f), [BooleanLiteral(True)]))"
    assert Checker(source).check_from_source() == expected


def test_035():
    """Return type mismatch (void function returns value)"""
    source = """
func f() -> void { return 1; }
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt(IntegerLiteral(1))"
    assert Checker(source).check_from_source() == expected


def test_036():
    """Return type mismatch (non-void function returns void)"""
    source = """
func f() -> int { return; }
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt()"
    assert Checker(source).check_from_source() == expected


def test_037():
    """Binary % requires ints (float used)"""
    source = """
func main() -> void {
    let x: int = 1 % 2.0;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), %, FloatLiteral(2.0))"
    assert Checker(source).check_from_source() == expected


def test_038():
    """Relational on strings is invalid per our checker"""
    source = """
func main() -> void {
    let b: bool = "a" < "b";
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('a'), <, StringLiteral('b'))"
    assert Checker(source).check_from_source() == expected


def test_039():
    """Logical operators require bools"""
    source = """
func main() -> void {
    let b: bool = 1 && true;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), &&, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_040():
    """Unary ! requires bool"""
    source = """
func main() -> void {
    let b = !1;
}
"""
    expected = "Type Mismatch In Expression: UnaryOp(!, IntegerLiteral(1))"
    assert Checker(source).check_from_source() == expected


def test_041():
    """Unary - requires numeric (bool given)"""
    source = """
func main() -> void {
    let x = -true;
}
"""
    expected = "Type Mismatch In Expression: UnaryOp(-, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_042():
    """Array index must be int (bool given)"""
    source = """
func main() -> void {
    let a = [1,2,3];
    let x = a[false];
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(Identifier(a), BooleanLiteral(False))"
    assert Checker(source).check_from_source() == expected


def test_043():
    """Array element type mismatch (heterogeneous)"""
    source = """
func main() -> void {
    let a = [1, 2.0];
}
"""
    expected = "Type Mismatch In Expression: ArrayLiteral([IntegerLiteral(1), FloatLiteral(2.0)])"
    assert Checker(source).check_from_source() == expected


def test_044():
    """Assign array of wrong size"""
    source = """
func main() -> void {
    let a: [int; 3] = [1,2];
}
"""
    expected = "Type Mismatch In Statement: VarDecl(a, [int; 3], ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]))"
    assert Checker(source).check_from_source() == expected


def test_045():
    """Index into non-array value"""
    source = """
func main() -> void {
    let x = 1;
    let y = x[0];
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(Identifier(x), IntegerLiteral(0))"
    assert Checker(source).check_from_source() == expected


def test_046():
    """Assign into non-array target"""
    source = """
func main() -> void {
    let x = 1;
    x[0] = 2;
}
"""
    expected = "Type Mismatch In Expression: ArrayAccessLValue(Identifier(x), IntegerLiteral(0))"
    assert Checker(source).check_from_source() == expected


def test_047():
    """Pipeline uses undeclared right function"""
    source = """
func main() -> void {
    let r = 1 >> F;
}
"""
    expected = "Undeclared Function: F"
    assert Checker(source).check_from_source() == expected


def test_048():
    """Pipeline left is undeclared identifier"""
    source = """
func A(a: int) -> int { return 1; }
func main() -> void {
    let r = X >> A;
}
"""
    expected = "Undeclared Identifier: X"
    assert Checker(source).check_from_source() == expected


def test_049():
    """Pipeline type mismatch (left type does not match first param)"""
    source = """
func A(a: int) -> int { return 1; }
func main() -> void {
    let r = true >> A;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(BooleanLiteral(True), >>, Identifier(A))"
    assert Checker(source).check_from_source() == expected


def test_050():
    """Pipeline with extra arguments wrong type"""
    source = """
func B(a: int, b: int) -> int { return a + b; }
func main() -> void {
    let r = 1 >> B(true);
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), >>, FunctionCall(Identifier(B), [BooleanLiteral(True)]))"
    assert Checker(source).check_from_source() == expected


def test_051():
    """Use of built-ins with wrong arity"""
    source = """
func main() -> void {
    let s = int2str();
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(int2str), [])"
    assert Checker(source).check_from_source() == expected


def test_052():
    """Use of built-ins with wrong argument type"""
    source = """
func main() -> void {
    let s = int2str(true);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(int2str), [BooleanLiteral(True)])"
    assert Checker(source).check_from_source() == expected


def test_053():
    """Built-in input returns string; assign to bool -> mismatch"""
    source = """
func main() -> void {
    let b: bool = input();
}
"""
    expected = "Type Mismatch In Statement: VarDecl(b, bool, FunctionCall(Identifier(input), []))"
    assert Checker(source).check_from_source() == expected


def test_054():
    """len-like usage not in language (simulated as function call -> undeclared)"""
    source = """
func main() -> void {
    let n = len([1,2,3]);
}
"""
    expected = "Undeclared Function: len"
    assert Checker(source).check_from_source() == expected


def test_055():
    """Shadowing is allowed: inner variable hides outer"""
    source = """
func main() -> void {
    let x: int = 1;
    {
        let x: string = "a";
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_056():
    """Parameter reassignment is not allowed (param is immutable)"""
    source = """
func f(a: int) -> void {
    a = 2;
}
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(a), IntegerLiteral(2))"
    assert Checker(source).check_from_source() == expected


def test_057():
    """Array size mismatch in declaration (too many)"""
    source = """
func main() -> void {
    let a: [int; 2] = [1,2,3];
}
"""
    expected = "Type Mismatch In Statement: VarDecl(a, [int; 2], ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)]))"
    assert Checker(source).check_from_source() == expected


def test_058():
    """Nested array wrong inner type"""
    source = """
func main() -> void {
    let m: [[int; 2]; 1] = [[1, 2.0]];
}
"""
    expected = "Type Mismatch In Expression: ArrayLiteral([IntegerLiteral(1), FloatLiteral(2.0)])"
    assert Checker(source).check_from_source() == expected


def test_059():
    """Access 2D array with non-int index on second dimension"""
    source = """
func main() -> void {
    let m = [[1,2],[3,4]];
    let x = m[0]["a"];
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(ArrayAccess(Identifier(m), IntegerLiteral(0)), StringLiteral('a'))"
    assert Checker(source).check_from_source() == expected


def test_060():
    """Assignment type mismatch after inferred type"""
    source = """
func main() -> void {
    let x = 1;
    x = 2.0;
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(x), FloatLiteral(2.0))"
    assert Checker(source).check_from_source() == expected


def test_061():
    """Reassign array with different length"""
    source = """
func main() -> void {
    let a = [1,2,3];
    a = [9,9];
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(a), ArrayLiteral([IntegerLiteral(9), IntegerLiteral(9)]))"
    assert Checker(source).check_from_source() == expected


def test_062():
    """If/else chain with non-bool in else-if"""
    source = """
func main() -> void {
    if (true) {} else if (1) {} else {}
}
"""
    expected = "Type Mismatch In Statement: IfStmt(condition=BooleanLiteral(True), then_stmt=BlockStmt([]), elif_branches=[(IntegerLiteral(1), BlockStmt([]))], else_stmt=BlockStmt([]))"
    assert Checker(source).check_from_source() == expected


def test_063():
    """Using function value as identifier (not callable without ())"""
    source = """
func foo() -> int { return 1; }
func main() -> void {
    let x = foo; // identifier use -> undeclared (no function values)
}
"""
    expected = "Undeclared Identifier: foo"
    assert Checker(source).check_from_source() == expected


def test_064():
    """Assign to function name identifier (invalid)"""
    source = """
func foo() -> int { return 1; }
func main() -> void {
    foo = 1;
}
"""
    expected = "Undeclared Identifier: foo"
    assert Checker(source).check_from_source() == expected


def test_065():
    """Use unknown operator combination: string - string"""
    source = """
func main() -> void {
    let x = "a" - "b";
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(StringLiteral('a'), -, StringLiteral('b'))"
    assert Checker(source).check_from_source() == expected


def test_066():
    """Equality between int and bool -> mismatch"""
    source = """
func main() -> void {
    let b: bool = 1 == true;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), ==, BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_067():
    """Compare array with array -> invalid"""
    source = """
func main() -> void {
    let a = [1];
    let b = [1];
    let c = a == b;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_068():
    """Use pipeline with non-callable on right"""
    source = """
func main() -> void {
    let r = 1 >> 2;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), >>, IntegerLiteral(2))"
    assert Checker(source).check_from_source() == expected


def test_069():
    """Pipeline where right function has no params (expects none)"""
    source = """
func Z() -> int { return 0; }
func main() -> void {
    let r = 1 >> Z;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), >>, Identifier(Z))"
    assert Checker(source).check_from_source() == expected


def test_070():
    """Pipeline multi-step valid then void result used in let -> mismatch"""
    source = """
func A(a: int) -> int { return a; }
func B(a: int) -> void { return; }
func main() -> void {
    let r = 1 >> A >> B;
}
"""
    expected = "Type Mismatch In Statement: VarDecl(r, BinaryOp(BinaryOp(IntegerLiteral(1), >>, Identifier(A)), >>, Identifier(B)))"
    assert Checker(source).check_from_source() == expected


def test_071():
    """Call to main from global constant init is allowed (but main undeclared at that point) -> No Entry or Undeclared? Main must be entry only"""
    source = """
const X = main();
func main() -> void {}
"""
    expected = "Undeclared Function: main"
    assert Checker(source).check_from_source() == expected


def test_072():
    """Global const using undeclared ident -> error"""
    source = """
const A = B;
func main() -> void {}
"""
    expected = "Undeclared Identifier: B"
    assert Checker(source).check_from_source() == expected


def test_073():
    """Redeclare built-in function name as user function"""
    source = """
func input() -> void {}
func main() -> void {}
"""
    expected = "Redeclared Function: input"
    assert Checker(source).check_from_source() == expected


def test_074():
    """Redeclare built-in conversion as const"""
    source = """
const int2str = 1;
func main() -> void {}
"""
    expected = "Redeclared Constant: int2str"
    assert Checker(source).check_from_source() == expected


def test_075():
    """main spelled differently (case-sensitive)"""
    source = """
func Main() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_076():
    """Array literal empty requires explicit type in var decl"""
    source = """
func main() -> void {
    let a = [];
}
"""
    expected = "Type Cannot Be Inferred: VarDecl(a, ArrayLiteral([]))"
    assert Checker(source).check_from_source() == expected


def test_077():
    """Const empty array without type cannot be inferred"""
    source = """
const A = [];
func main() -> void {}
"""
    expected = "Type Cannot Be Inferred: ConstDecl(A, ArrayLiteral([]))"
    assert Checker(source).check_from_source() == expected


def test_078():
    """Assign wrong-typed element into array"""
    source = """
func main() -> void {
    let a = [1,2,3];
    a[0] = 1.0;
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(a), IntegerLiteral(0)), FloatLiteral(1.0))"
    assert Checker(source).check_from_source() == expected


def test_079():
    """For loop iteration variable shadowing is local—redeclaring same name inside should error"""
    source = """
func main() -> void {
    for (i in [1,2]) {
        let i = 3;
    }
}
"""
    expected = "Redeclared Variable: i"
    assert Checker(source).check_from_source() == expected


def test_080():
    """Break in nested non-loop block still illegal"""
    source = """
func main() -> void {
    { { break; } }
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == expected


def test_081():
    """Continue in nested non-loop block still illegal"""
    source = """
func main() -> void {
    { { continue; } }
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == expected


def test_082():
    """Use of function as array (call then index) with missing call parens on callee"""
    source = """
func foo() -> int { return 1; }
func main() -> void {
    let x = foo[0];
}
"""
    expected = "Type Mismatch In Expression: ArrayAccess(Identifier(foo), IntegerLiteral(0))"
    assert Checker(source).check_from_source() == expected


def test_083():
    """Assign to array element with wrong element type in nested arrays"""
    source = """
func main() -> void {
    let m = [[1,2],[3,4]];
    m[1][0] = true;
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(ArrayAccess(Identifier(m), IntegerLiteral(1)), IntegerLiteral(0)), BooleanLiteral(True))"
    assert Checker(source).check_from_source() == expected


def test_084():
    """Pipeline chaining valid shape then assign to int but returns void at end"""
    source = """
func A(a: int) -> int { return a; }
func B(a: int) -> void { return; }
func main() -> void {
    let i: int = 1 >> A >> B;
}
"""
    expected = "Type Mismatch In Statement: VarDecl(i, int, BinaryOp(BinaryOp(IntegerLiteral(1), >>, Identifier(A)), >>, Identifier(B)))"
    assert Checker(source).check_from_source() == expected


def test_085():
    """Pipeline with wrong left type for second stage"""
    source = """
func A(a: int) -> string { return "x"; }
func B(a: int) -> int { return a; }
func main() -> void {
    let r = 1 >> A >> B;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(BinaryOp(IntegerLiteral(1), >>, Identifier(A)), >>, Identifier(B))"
    assert Checker(source).check_from_source() == expected


def test_086():
    """Use boolean in arithmetic +"""
    source = """
func main() -> void {
    let x = true + 1;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(BooleanLiteral(True), +, IntegerLiteral(1))"
    assert Checker(source).check_from_source() == expected


def test_087():
    """Use string in arithmetic *"""
    source = """
func main() -> void {
    let x = 2 * "s";
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(2), *, StringLiteral('s'))"
    assert Checker(source).check_from_source() == expected


def test_088():
    """Division int/int to int allowed (no error)"""
    source = """
func main() -> void {
    let a: int = 5 / 2;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_089():
    """Compare bools with relational < is invalid"""
    source = """
func main() -> void {
    let b: bool = true < false;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(BooleanLiteral(True), <, BooleanLiteral(False))"
    assert Checker(source).check_from_source() == expected


def test_090():
    """main returns value within branch (void function) -> mismatch"""
    source = """
func main() -> void {
    if (true) { return 1; }
}
"""
    expected = "Type Mismatch In Statement: ReturnStmt(IntegerLiteral(1))"
    assert Checker(source).check_from_source() == expected


def test_091():
    """No entry point when only non-void functions exist"""
    source = """
func f() -> int { return 1; }
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_092():
    """main wrong name entirely"""
    source = """
func start() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected


def test_093():
    """Type mismatch in return inside else-if chain"""
    source = """
func main() -> void {
    if (true) { return; }
    else if (false) { return; }
    else { return 1; }
}
"""
    expected = "Type Mismatch In Statement: ReturnStmt(IntegerLiteral(1))"
    assert Checker(source).check_from_source() == str(expected)



def test_094():
    """Global variables not allowed (let at top level) -> treat as syntax; here simulate with const ok then use"""
    source = """
const X: int = 1;
func main() -> void { let y = X; }
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_095():
    """Use undeclared array variable in index assignment"""
    source = """
func main() -> void {
    a[0] = 1;
}
"""
    expected = "Undeclared Identifier: a"
    assert Checker(source).check_from_source() == expected


def test_096():
    """Call unknown function in expression context"""
    source = """
func main() -> void {
    let x = foo(1,2);
}
"""
    expected = "Undeclared Function: foo"
    assert Checker(source).check_from_source() == expected


def test_097():
    """Call built-in print with non-string arg -> mismatch"""
    source = """
func main() -> void {
    print(1);
}
"""
    expected = "Type Mismatch In Statement: ExprStmt(FunctionCall(Identifier(print), [IntegerLiteral(1)]))"
    assert Checker(source).check_from_source() == expected


def test_098():
    """Use input with arguments -> mismatch"""
    source = """
func main() -> void {
    let s = input(1);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(input), [IntegerLiteral(1)])"
    assert Checker(source).check_from_source() == expected


def test_099():
    """str2int requires string; give int -> mismatch"""
    source = """
func main() -> void {
    let a = str2int(1);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(str2int), [IntegerLiteral(1)])"
    assert Checker(source).check_from_source() == expected


def test_100():
    """str2float requires string; give bool -> mismatch"""
    source = """
func main() -> void {
    let a = str2float(true);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(str2float), [BooleanLiteral(True)])"
    assert Checker(source).check_from_source() == expected


def test_101():
    """bool2str requires bool; give int -> mismatch"""
    source = """
func main() -> void {
    let s = bool2str(0);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(bool2str), [IntegerLiteral(0)])"
    assert Checker(source).check_from_source() == expected


def test_102():
    """float2str requires float; give string -> mismatch"""
    source = """
func main() -> void {
    let s = float2str("1.0");
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(float2str), [StringLiteral('1.0')])"
    assert Checker(source).check_from_source() == expected


def test_103():
    """int2str requires int; give float -> mismatch"""
    source = """
func main() -> void {
    let s = int2str(1.5);
}
"""
    expected = "Type Mismatch In Expression: FunctionCall(Identifier(int2str), [FloatLiteral(1.5)])"
    assert Checker(source).check_from_source() == expected


def test_104():
    source = """
func main() -> void {
    let a = [1,2];
    let b = [1,2];
    let c: bool = a == b;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected


def test_105():
    """Redeclare built-in print as constant"""
    source = """
const print = 1;
func main() -> void {}
"""
    expected = "Redeclared Constant: print"
    assert Checker(source).check_from_source() == expected


def test_106():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_107():
    """Valid minimal program passes static checking"""
    source = """
func noReturn() -> int {}

func main() -> void {}
"""
    expected = "Type Mismatch In Statement: ReturnStmt()"
    assert Checker(source).check_from_source() == expected

def test_108():
    """Valid minimal program passes static checking"""
    source = """
const a = foo();  // Does it throw Undeclare('Function', foo) or Valid because foo is forward declared?
func foo() -> int{
     return 1;
} 

func main() -> void {}
"""
    expected = "Undeclared Function: foo"
    assert Checker(source).check_from_source() == expected

def test_109():
    """Valid minimal program passes static checking"""
    source = """
func fighter() -> int{
    return foo();
}
func foo() -> int{
     return 1;
} 

func main() -> void {}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_110():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {
    let a = b + 1;                      // b not yet declared
    let b = a * 2;                      // Creates circular dependency
}
"""
    expected = "Undeclared Identifier: b"
    assert Checker(source).check_from_source() == expected

def test_111():
    """Valid minimal program passes static checking"""
    source = """
func print(s: string) -> string {
    return s;
}

func main() -> void {
    print("Hello, World!");
}
"""
    expected = "Redeclared Function: print"
    assert Checker(source).check_from_source() == expected

def test_112():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {
    let a = 5 == 5.0;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), ==, FloatLiteral(5.0))"
    assert Checker(source).check_from_source() == expected

def test_113():
    """Valid minimal program passes static checking"""
    source = """
const a = [1,2,3];
func main() -> void {
    a[1] = 2;
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(a), IntegerLiteral(1)), IntegerLiteral(2))"
    assert Checker(source).check_from_source() == expected

def test_114():
    """Valid minimal program passes static checking"""
    source = """
const a = [1,2,3];
func main() -> void {
    a = [4,5,6];
}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(a), ArrayLiteral([IntegerLiteral(4), IntegerLiteral(5), IntegerLiteral(6)]))"
    assert Checker(source).check_from_source() == expected

def test_115():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {
    let a = "hello" + "world";
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_116():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {
    let a = "hello" + 123;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_117():
    """Valid minimal program passes static checking"""
    source = """
func main() -> void {
    let a = 123.5 + "hello";
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_118():
    """Valid minimal program passes static checking"""
    source = """
const arr = [1, 2, 3];
func main() -> void {
    let a = arr[0] + "hello";
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_119():
    """Valid minimal program passes static checking"""
    source = """
const arr = [1, 2, 3];
func main() -> void {
    let a = arr + "hello";
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(Identifier(arr), +, StringLiteral('hello'))"
    assert Checker(source).check_from_source() == expected

def test_120():
    """Valid minimal program passes static checking"""
    source = """
func voidFunction(a: string) -> void {}
func main() -> void {
    let value = voidFunction("test");
}
"""
    expected = "Type Mismatch In Statement: VarDecl(value, FunctionCall(Identifier(voidFunction), [StringLiteral('test')]))"
    assert Checker(source).check_from_source() == expected

def test_120():
    """Valid minimal program passes static checking"""
    source = """
func voidFunction() -> void {}
func main() -> void {
    let value = 5 + voidFunction();
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(5), +, FunctionCall(Identifier(voidFunction), []))"
    assert Checker(source).check_from_source() == expected

def test_121():
    source = """
func immuParam(a: int) -> void {
    a = 1;
}   
func main() -> void {}
"""
    expected = "Type Mismatch In Statement: Assignment(IdLValue(a), IntegerLiteral(1))"
    assert Checker(source).check_from_source() == str(expected)

def test_122():
    """Valid minimal program passes static checking"""
    source = """
func fillArray(arr: [int; 3], value: int) -> void {
    for (i in [0, 1, 2]) {
        arr[i] = value;  // Modifies original array
    }
}
func main() -> void {
    let numbers = [1, 2, 3];
    fillArray(numbers, 99);
}
"""
    expected = "Type Mismatch In Statement: Assignment(ArrayAccessLValue(Identifier(arr), Identifier(i)), Identifier(value))"
    assert Checker(source).check_from_source() == expected

def test_123():
    """Valid minimal program passes static checking"""
    source = """
const x = 0;
func main() -> void {
    let x = x + 1;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == expected

def test_124():
    """Valid minimal program passes static checking"""
    source = """
const x = 0;
func a() -> void {
    let a = 0;
    let b = c;
    let c = a;
}
func maiN() -> void {
    let x = x + 1;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == expected

