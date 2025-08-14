from utils import Checker
from src.semantics.static_error import (
    StaticError, Redeclared, Undeclared, TypeMismatchInExpression,
    TypeMismatchInStatement, TypeCannotBeInferred, NoEntryPoint,
    MustInLoop
)
from src.utils.nodes import *




def test_001():
    source = """
func main() -> int {
    return 1;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_002():
    source = """
func hello() -> void {
    let x: int = 5;
}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_003():
    source = """
func main() -> void {
    let x: int = 5;
    let x: int = 10;
}
"""
    expected = "Redeclared Variable: x"
    assert Checker(source).check_from_source() == str(expected)

def test_004():
    source = """
const x: int = 5;
const x: int = 10;
func main() -> void {

}
"""
    expected = "Redeclared Constant: x"
    assert Checker(source).check_from_source() == str(expected)

def test_005():
    source = """
func main() -> void {}
func main() -> void {}
"""
    expected = "Redeclared Function: main"
    assert Checker(source).check_from_source() == str(expected)

def test_006():
    source = """
func main() -> void {
    let x = y;
}
"""
    expected = "Undeclared Identifier: y"
    assert Checker(source).check_from_source() == str(expected)

def test_007():
    source = """
func foo() -> void {}
func main() -> void {
    foo();
    goo();
}
"""
    expected = "Undeclared Function: goo"
    assert Checker(source).check_from_source() == str(expected)

def test_008():
    source = """
func main() -> void {
    let x = input();
    let y = input1();
}
"""
    expected = "Undeclared Function: input1"
    assert Checker(source).check_from_source() == str(expected)
 
def test_009():
    source = """
func main() -> void {
    break;
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == str(expected)

def test_010():
    source = """
func main() -> void {}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_011():
    source = """
func Main() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_012():
    source = """
func MAIN() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_013():
    source = """
func main_function() -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_014():
    source = """
func main(argc: int) -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_015():
    source = """
func main(argc: int, argv: string) -> void {}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_016():
    source = """
func main() -> int {return 1;}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_017():
    source = """
func main() -> [int; 2] {return [1,1];}
"""
    expected = "No Entry Point"
    assert Checker(source).check_from_source() == str(expected)

def test_018():
    source = """
const a = 1;
const a = 2;
func main() -> void {}
"""
    expected = "Redeclared Constant: a"
    assert Checker(source).check_from_source() == str(expected)

def test_019():
    source = """
const input = 1;
func main() -> void {}
"""
    expected = "Redeclared Constant: input"
    assert Checker(source).check_from_source() == str(expected)

def test_020():
    source = """
const int2str = 1;
func main() -> void {}
"""
    expected = "Redeclared Constant: int2str"
    assert Checker(source).check_from_source() == str(expected)

def test_021():
    source = """
const print = 1;
func main() -> void {}
"""
    expected = "Redeclared Constant: print"
    assert Checker(source).check_from_source() == str(expected)

def test_022():
    source = """
const main = 1;
func main() -> void {}
"""
    expected = "Redeclared Function: main"
    assert Checker(source).check_from_source() == str(expected)

def test_023():
    source = """
func input() -> void {}
func main() -> void {}
"""
    expected = "Redeclared Function: input"
    assert Checker(source).check_from_source() == str(expected)

def test_024():
    source = """
const a = 1;
func foo() -> void {}
func main() -> void {}
func foo() -> int {}
"""
    expected = "Redeclared Function: foo"
    assert Checker(source).check_from_source() == str(expected)

def test_025():
    source = """
const a = 1;
func goo(a: int, b: string) -> void {}
func foo(c: int, b: string, c: float) -> void {}
func main() -> void {}
"""
    expected = "Redeclared Parameter: c"
    assert Checker(source).check_from_source() == str(expected)

def test_026():
    source = """
func goo(a: int, a: string) -> void {}
func main() -> void {}
"""
    expected = "Redeclared Parameter: a"
    assert Checker(source).check_from_source() == str(expected)

def test_027():
    source = """
const a = 1;
func goo(a: int, b: string) -> void {
    let a = 1;
}
func main() -> void {}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == str(expected)

def test_028():
    source = """
const a = 1;
const b = 1;
func main() -> void {
    let b = 1;
    let a = 1;
    let a = 2;
}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == str(expected)

def test_029():
    source = """
const a = 1;
func main() -> void {
    let a = 1;
    let b = 1;
    {
        let a = 2;
    }
    let b = 1;
}
"""
    expected = "Redeclared Variable: b"
    assert Checker(source).check_from_source() == str(expected)

def test_030():
    source = """
const a = 1;
func main() -> void {
    let a = 1;
    let b = 1;
    {
        let a = 2;
        let a = 1;
    }
}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == str(expected)

def test_031():
    source = """
const a = 1;
func foo() -> void {}
func main() -> void {
    let main = 1;
    {
        let foo = 2;
        let input = 1;
        let str = 3;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_032():
    source = """
func main() -> void {
    while(true){
        break;
        let a = 1;
        for(a in [1]){
            break;
        }
        {
            continue;
        }
        break;
    }
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_033():
    source = """
func main() -> void {
    break;
}
"""
    expected = "Must In Loop: BreakStmt()"
    assert Checker(source).check_from_source() == str(expected)

def test_034():
    source = """
func main() -> void {
    continue;
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == str(expected)

def test_035():
    source = """
func main() -> void {
    {continue;}
}
"""
    expected = "Must In Loop: ContinueStmt()"
    assert Checker(source).check_from_source() == str(expected)

def test_036():
    source = """
const a = 1;
const b = a;
const c = d;
func main() -> void {}
"""
    expected = "Undeclared Identifier: d"
    assert Checker(source).check_from_source() == str(expected)

def test_037():
    source = """
const a = input();
const c = foo();
func main() -> void {}
"""
    expected = "Undeclared Function: foo"
    assert Checker(source).check_from_source() == str(expected)

def test_038():
    source = """
func main() -> void {
    let a = b;
}
"""
    expected = "Undeclared Identifier: b"
    assert Checker(source).check_from_source() == str(expected)

def test_039():
    source = """
const b = 1;
func main() -> void {
    let a = b;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_040():
    source = """
func foo(b: int) -> void {

}
func main() -> void {
    let a = b;
}
"""
    expected = "Undeclared Identifier: b"
    assert Checker(source).check_from_source() == str(expected)

def test_041():
    source = """
func foo(b: int) -> void {
    let a = b;
}
func main() -> void {
    
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_042():
    source = """
const a = 1;
func foo(b: int) -> void {
    let a = b;
    {
        let a = b;
        let b = a;
    }
    let c = a;
}
func main() -> void {}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_043():
    source = """
const a = goo();
func foo() -> void {}
func goo() -> int {return 1;}
func main() -> void {}
"""
    expected = "Undeclared Function: goo"
    assert Checker(source).check_from_source() == str(expected)

def test_044():
    source = """
func foo() -> void {}
func goo() -> int {return 1;}
func main() -> void {
    foo();
    let a = goo();
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_045():
    source = """
func main() -> void {
    print("a");
    let a = str2int("1");
    let b = str2float("1.0");
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_046():
    source = """
func main() -> void {
    print("a");
    let a = bool2str(true);
    let b = int2str(1);
    let c = float2str(1.0);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_046():
    source = """
func main() -> void {
    {
        print("a");
        let a = intA("1");
        let b = floatA("1.0");
    }
}
"""
    expected = "Undeclared Function: intA"
    assert Checker(source).check_from_source() == str(expected)

def test_047():
    source = """
func main() -> void {
    foo();
}
func foo() -> void {}
func goo() -> int {return 1;}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_048():
    source = """
func main() -> void {
    let a = goo();
}
func foo() -> void {}
func goo() -> int {return 1;}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_049():
    source = """
func main() -> void {
    a = 1;
}
"""
    expected = "Undeclared Identifier: a"
    assert Checker(source).check_from_source() == str(expected)

def test_050():
    source = """
func main() -> void {
    let main = 1;
    let a = main;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_051():
    source = """
const foo = 1;
func main() -> void {
    foo();
}
"""
    expected = "Undeclared Function: foo"
    assert Checker(source).check_from_source() == str(expected)

def test_052():
    source = """
const foo = 1;
func main() -> void {
    main = 1;
}
"""
    expected = "Undeclared Identifier: main"
    assert Checker(source).check_from_source() == str(expected)

def test_053():
    source = """
func main() -> void {
    let a = a;
}
"""
    expected = "Undeclared Identifier: a"
    assert Checker(source).check_from_source() == str(expected)

def test_054():
    source = """
func main() -> void {
    main();
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_055():
    source = """
const c = 1;
const b: int = 1;
const a: int = 1.0;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", IntType(), FloatLiteral(1.0)))
    assert Checker(source).check_from_source() == str(expected)

def test_056():
    source = """
const b: string = "a";
const a: string = true;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", StringType(), BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_057():
    source = """
const b: float = 1.2;
const a: float = 1;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", FloatType(), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_058():
    source = """
const a: int = true;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", IntType(), BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_059():
    source = """
const b: bool = true;
const a: bool = 1;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", BoolType(), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_060():
    source = """
const b: [int; 3] = [1, 2, 3];
const a: [int; 4] = [1, 2, 3];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(IntType(), 4), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_061():
    source = """
const a: [float; 3] = [1, 2, 3];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(FloatType(), 3), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_062():
    source = """
const a: [int; 3] = 1;
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(IntType(), 3), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_063():
    source = """
const a: int = [1,2,3];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", IntType(), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_064():
    source = """
const a: [[int; 1]; 2] = [[1], [2]];
const b: [[float; 1]; 2] = [[1], [2]];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("b", ArrayType(ArrayType(FloatType(), 1), 2), ArrayLiteral([ArrayLiteral([IntegerLiteral(1)]), ArrayLiteral([IntegerLiteral(2)])])))
    assert Checker(source).check_from_source() == str(expected)

def test_065():
    source = """
const a: [[int; 3]; 2] = [[1], [2]];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(ArrayType(IntType(), 3), 2), ArrayLiteral([ArrayLiteral([IntegerLiteral(1)]), ArrayLiteral([IntegerLiteral(2)])])))
    assert Checker(source).check_from_source() == str(expected)

def test_066():
    source = """
const a: [[int; 1]; 2] = [[1.0], [2.0]];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(ArrayType(IntType(), 1), 2), ArrayLiteral([ArrayLiteral([FloatLiteral(1.0)]), ArrayLiteral([FloatLiteral(2.0)])])))
    assert Checker(source).check_from_source() == str(expected)

def test_067():
    source = """
const b = [[1], [2]];
const a: [int; 2] = [[1], [2]];
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ConstDecl("a", ArrayType(IntType(), 2), ArrayLiteral([ArrayLiteral([IntegerLiteral(1)]), ArrayLiteral([IntegerLiteral(2)])])))
    assert Checker(source).check_from_source() == str(expected)

def test_068():
    source = """
func main() -> void {
    let a = 1;
    let b: int = 1;
    let c: int = 1.0;
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", IntType(), FloatLiteral(1.0)))
    assert Checker(source).check_from_source() == str(expected)

def test_069():
    source = """
func main() -> void {
    let a: [[int; 2]; 1] = [[2, 3], [3, 4]];
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", ArrayType(ArrayType(IntType(), 2), 1), ArrayLiteral([ArrayLiteral([IntegerLiteral(2), IntegerLiteral(3)]), ArrayLiteral([IntegerLiteral(3), IntegerLiteral(4)])])))
    assert Checker(source).check_from_source() == str(expected)

def test_070():
    source = """
const a = 1;
func main() -> void {
    let i = a;
    a = 1; // const
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_071():
    source = """
const a: [int; 3] = [1,2,3];
func main() -> void {
    let i = a[1];
    a[1] = 1; // const
}
"""
    expected = TypeMismatchInStatement(Assignment(ArrayAccessLValue(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_072():
    source = """
const a: [[int; 2]; 2] = [[1,2],[3,4]];
func main() -> void {
    let i = a[1][1];
    a[1][1] = 1; // const
}
"""
    expected = TypeMismatchInStatement(Assignment(ArrayAccessLValue(ArrayAccess(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(1)), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_073():
    source = """
func main() -> void {
    let a = 1;
    a = 2;
    a = 1.0;
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), FloatLiteral(1.0)))
    assert Checker(source).check_from_source() == str(expected)

def test_074():
    source = """
func main() -> void {
    let a = [1,2,3];
    a = [2,3,4];
    a = [2,3];
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), ArrayLiteral([IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_075():
    source = """
func TIEN() -> void {return;return 1;}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ReturnStmt(IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_076():
    source = """
func TIEN() -> int {return 1; return 1.0;}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ReturnStmt(FloatLiteral(1.0)))
    assert Checker(source).check_from_source() == str(expected)

def test_077():
    source = """
func TIEN() -> [int; 3] {return [1,2,3]; return 2;}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ReturnStmt(IntegerLiteral(2)))
    assert Checker(source).check_from_source() == str(expected)

def test_078():
    source = """
func TIEN() -> [int; 3] {return [1,2,3]; return 2;}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(ReturnStmt(IntegerLiteral(2)))
    assert Checker(source).check_from_source() == str(expected)

def test_079():
    source = """
func TIEN(a: int) -> void {
    let i = a;
    let j: int = a;
    a = 1;
}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_080():
    source = """
const a = 1.2;
func TIEN(a: int) -> void {
    let i: int = a;
    {
        let a = "a";
        let i: string = "a";
    }
    let j: string = i;
}   
func main() -> void {}
"""
    expected = TypeMismatchInStatement(VarDecl("j", StringType(), Identifier("i")))
    assert Checker(source).check_from_source() == str(expected)

def test_081():
    source = """
func main() -> void {
    while(true) {}
    while(1) {}
}
"""
    expected =  TypeMismatchInStatement(WhileStmt(IntegerLiteral(1), BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_082():
    source = """
func main() -> void {
    let i = true;
    let j = 1;
    while(i) {}
    while(j) {}
}
"""
    expected = TypeMismatchInStatement(WhileStmt(Identifier("j"), BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)


def test_083():
    source = """
func main() -> void {
    let i = true;
    while(i) {
        let i = "string";
        i = false;
    }
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("i"), BooleanLiteral(False)))
    assert Checker(source).check_from_source() == str(expected)

def test_084():
    source = """
func main() -> void {
    for (a in [1]) {}
    for (a in 1) {}
}
"""
    expected = TypeMismatchInStatement(ForStmt("a", IntegerLiteral(1), BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_085():
    source = """
const array = [[1], [2]];
func main() -> void {
    let a = 1;
    let b = 1;
    for (a in array) {}
    for (a in b) {}
}
"""
    expected = TypeMismatchInStatement(ForStmt("a", Identifier("b"), BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_086():
    source = """
const array = [[1], [2]];
func main() -> void {
    for (a in array) {
        a = [2];
        a = [1,2];
    }
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)])))
    assert Checker(source).check_from_source() == str(expected)

def test_087():
    source = """
const array = [1,2,3];
func main() -> void {
    for (a in array) {
        a = 2;
        let a = "string";
    }
}
"""
    expected = "Redeclared Variable: a"
    assert Checker(source).check_from_source() == str(expected)

def test_088():
    source = """
const array = [1,2,3];
func main() -> void {
    for (a in array) {
        let b = 1;
        let b = 2;
    }
}
"""
    expected = "Redeclared Variable: b"
    assert Checker(source).check_from_source() == str(expected)

def test_089():
    source = """
func main() -> void {
    if (true) {} else {}
    if (1) {}
}
"""
    expected = TypeMismatchInStatement(IfStmt(IntegerLiteral(1),BlockStmt([]),[],None))
    assert Checker(source).check_from_source() == str(expected)

def test_090():
    source = """
func main() -> void {
    if ([1]) {} else if (false) {} else {}
}
"""
    expected = TypeMismatchInStatement(IfStmt(ArrayLiteral([IntegerLiteral(1)]),BlockStmt([]),[(BooleanLiteral(False), BlockStmt([]))],BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_091():
    source = """
func main() -> void {
    if (true) {} else if (true) {} else if (1) {} else {}
}
"""
    expected = TypeMismatchInStatement(IfStmt(BooleanLiteral(True),BlockStmt([]),[(BooleanLiteral(True), BlockStmt([])), (IntegerLiteral(1), BlockStmt([]))],BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_092():
    source = """
func main() -> void {
    if (true) {
        return;
        return 1;
    }
}
"""
    expected =  TypeMismatchInStatement(ReturnStmt(IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_093():
    source = """
func main() -> void {
    if (true) {return;}
    else if (true) {return;}
    else if (true) {return;}
    else {return 1;}
}
"""
    expected =  TypeMismatchInStatement(ReturnStmt(IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_094():
    source = """
func main() -> void {
    if (true) {return;}
    else if (true) {return;}
    else if (true) {return 1;}
    else {return;}
}
"""
    expected =  TypeMismatchInStatement(ReturnStmt(IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_095():
    source = """
func main() -> void {
    let a = 1;
    let b = 1.0;
    b = a;
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("b"), Identifier("a")))
    assert Checker(source).check_from_source() == str(expected)

def test_096():
    source = """
func main() -> void {
    let a = 1;
    b = a;
}
"""
    expected = "Undeclared Identifier: b"
    assert Checker(source).check_from_source() == str(expected)

def test_097():
    source = """
func foo() -> int {return 1;}
func main() -> void {
    let a = foo;
}
"""
    expected = "Undeclared Identifier: foo"
    assert Checker(source).check_from_source() == str(expected)

def test_098():
    source = """
func foo() -> int {return 1;}
func main() -> void {
    foo = 1;
}
"""
    expected = "Undeclared Identifier: foo"
    assert Checker(source).check_from_source() == str(expected)

def test_099():
    source = """
func main() -> void {
    let a: int = 1 + 2;
    let b: int = 1 - 2;
    let c: int = 1 * 2;
    let d: int = 1 / 2;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_100():
    source = """
func main() -> void {
    let a: int = true + 2;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(BooleanLiteral(True), "+", IntegerLiteral(2)))
    assert Checker(source).check_from_source() == str(expected)

def test_101():
    source = """
func main() -> void {
    let a: int = 2 * [1];
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(2), "*", ArrayLiteral([IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)

def test_102():
    source = """
func main() -> void {
    let a: float = 1 - 1.0;
    let b: float = 1.0 + 1;
    let c: float = 1.0 + 1.0;
    let d: int = 1.0 - 1;
}
"""
    expected = TypeMismatchInStatement(VarDecl("d", IntType(), BinaryOp(FloatLiteral(1.0), "-", IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_103():
    source = """
func main() -> void {
    let a: float = 1 / 1.0;
    let b: float = 1.0 * 1;
    let c: float = 1.0 / 1.0;
    let d: int = 1.0 * 1;
}
"""
    expected = TypeMismatchInStatement(VarDecl("d", IntType(), BinaryOp(FloatLiteral(1.0), "*", IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_104():
    source = """
func main() -> void {
    let a: int = 1 % 2;
    let b: float = 1 % 2;
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", FloatType(), BinaryOp(IntegerLiteral(1), "%", IntegerLiteral(2))))
    assert Checker(source).check_from_source() == str(expected)

def test_105():
    source = """
func main() -> void {
    let a: int = 1 % 2.0;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(1), "%", FloatLiteral(2.0)))
    assert Checker(source).check_from_source() == str(expected)

def test_106():
    source = """
func main() -> void {
    let a: bool = 1 == 1;
    let b: bool = 1.0 != 1.0;
    let c: bool = 1 == 1.0;
    let d: bool = 1.0 != 1;
    let e: bool = "a" != "b";
    let f: bool = true == false;
}
"""
    expected = "Type Mismatch In Expression: BinaryOp(IntegerLiteral(1), ==, FloatLiteral(1.0))"
    assert Checker(source).check_from_source() == str(expected)

def test_107():
    source = """
func main() -> void {
    let a: bool = 1 == true;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(1), "==", BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_108():
    source = """
func main() -> void {
    let a: bool = "a" != true;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('a'), "!=", BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_109():
    source = """
func main() -> void {
    let a: bool = 1 >= 1;
    let b: bool = 1.0 <= 1.0;
    let c: bool = 1 > 1.0;
    let d: bool = 1.0 < 1;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_110():
    source = """
func main() -> void {
    let a: int = 1 == 1;
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", IntType(), BinaryOp(IntegerLiteral(1), "==", IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_111():
    source = """
func main() -> void {
    let a: int = 1 >= 1.0;
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", IntType(), BinaryOp(IntegerLiteral(1), ">=", FloatLiteral(1.0))))
    assert Checker(source).check_from_source() == str(expected)

def test_112():
    source = """
func main() -> void {
    let a: int = true < false;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(BooleanLiteral(True), "<", BooleanLiteral(False)))
    assert Checker(source).check_from_source() == str(expected)

def test_113():
    source = """
func main() -> void {
    let a: bool = true || false;
    let b: bool = false && true;
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_114():
    source = """
func main() -> void {
    let a: int = true || false;
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", IntType(), BinaryOp(BooleanLiteral(True), "||", BooleanLiteral(False))))
    assert Checker(source).check_from_source() == str(expected)

def test_115():
    source = """
func main() -> void {
    let a: bool = 1 && false;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(1), "&&", BooleanLiteral(False)))
    assert Checker(source).check_from_source() == str(expected)

def test_116():
    source = """
func main() -> void {
    let a: int = -+-+1;
    let b: float = -+-+1.0;
    let c: float = -1;
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", FloatType(), UnaryOp("-", IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_117():
    source = """
func main() -> void {
    let a: int = -+-+1;
    let b: float = -+-+1.0;
    let c: float = -1;
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", FloatType(), UnaryOp("-", IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_118():
    source = """
func main() -> void {
    let a: int = -true;
}
"""
    expected = TypeMismatchInExpression(UnaryOp("-", BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_119():
    source = """
func main() -> void {
    let a: bool = !!true;
    let b: int = !!true;
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", IntType(), UnaryOp("!", UnaryOp("!", BooleanLiteral(True)))))
    assert Checker(source).check_from_source() == str(expected)

def test_120():
    source = """
func main() -> void {
    let a: bool = !1;
}
"""
    expected = TypeMismatchInExpression(UnaryOp("!", IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_121():
    source = """
func main() -> void {
    let a = [1, 1.0];
}
"""
    expected = TypeMismatchInExpression(ArrayLiteral([IntegerLiteral(1), FloatLiteral(1.0)]))
    assert Checker(source).check_from_source() == str(expected)

def test_122():
    source = """
func main() -> void {
    let a = [1, "s"];
}
"""
    expected = TypeMismatchInExpression(ArrayLiteral([IntegerLiteral(1), StringLiteral('s')]))
    assert Checker(source).check_from_source() == str(expected)

def test_123():
    source = """
func main() -> void {
    let a: [[int;2];2] = [[1,2], [3,4]];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_124():
    source = """
func main() -> void {
    let a = [[1,2], [3,4.0]];
}
"""
    expected = TypeMismatchInExpression(ArrayLiteral([IntegerLiteral(3), FloatLiteral(4.0)]))
    assert Checker(source).check_from_source() == str(expected)

def test_125():
    source = """
func main() -> void {
    let a = [[1,2], 1];
}
"""
    expected = TypeMismatchInExpression(ArrayLiteral([ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)]), IntegerLiteral(1)]))
    assert Checker(source).check_from_source() == str(expected)

def test_126():
    source = """
func main() -> void {
    let a: [int; 1] = [];
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", ArrayType(IntType(), 1), ArrayLiteral([])))
    assert Checker(source).check_from_source() == str(expected)

def test_127():
    source = """
func main() -> void {
    let a = [1,2,3,4];
    let c: int = a[1] + a[1 * 2 + 1];
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_128():
    source = """
func main() -> void {
    let a = [1,2,3,4];
    let c: int = a[true];
}
"""
    expected = TypeMismatchInExpression(ArrayAccess(Identifier("a"), BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_129():
    source = """
func main() -> void {
    let a = [1,2,3,4];
    let c: float = a[1];
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", FloatType(), ArrayAccess(Identifier("a"), IntegerLiteral(1))))
    assert Checker(source).check_from_source() == str(expected)

def test_130():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    let c: [int; 2] = a[1];
    let d: int = a[1][--2];
    c = a[1][2];
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("c"), ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(2))))
    assert Checker(source).check_from_source() == str(expected)

def test_131():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    let c = a[1]["s"];
}
"""
    expected = TypeMismatchInExpression(ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(1)), StringLiteral('s')))
    assert Checker(source).check_from_source() == str(expected)

def test_132():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    a[1] = [1,2];
    a[1][1] = 1;
    a[1] = [1,2,3];
}
"""
    expected = TypeMismatchInStatement(Assignment(ArrayAccessLValue(Identifier("a"), IntegerLiteral(1)), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_133():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    a[1-1] = [1,2];
    a[true] = 1;
}
"""
    expected = TypeMismatchInExpression(ArrayAccessLValue(Identifier("a"), BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_134():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    a[1-1] = [1,2];
    a[1][true] = 1;
}
"""
    expected = TypeMismatchInExpression(ArrayAccessLValue(ArrayAccess(Identifier("a"), IntegerLiteral(1)), BooleanLiteral(True)))
    assert Checker(source).check_from_source() == str(expected)

def test_135():
    source = """
func main() -> void {
    let a = 1;
    let b = a[1];
}
"""
    expected =TypeMismatchInExpression(ArrayAccess(Identifier("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)


def test_136():
    source = """
func main() -> void {
    let a = [[1, 2], [3, 4]];
    let b = a[1][3][3];
}
"""
    expected = TypeMismatchInExpression(ArrayAccess(ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(3)), IntegerLiteral(3)))
    assert Checker(source).check_from_source() == str(expected)

def test_137():
    source = """
func main() -> void {
    let a = 1;
    a[1] = 2;
}
"""
    expected = TypeMismatchInExpression(ArrayAccessLValue(Identifier("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_138():
    source = """
func main() -> void {
    let a = 1;
    a[1] = 2;
}
"""
    expected = TypeMismatchInExpression(ArrayAccessLValue(Identifier("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_139():
    source = """
func main() -> void {
    let a: string = input();
    let b: bool = input();
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", BoolType(), FunctionCall(Identifier("input"), [])))
    assert Checker(source).check_from_source() == str(expected)

def test_140():
    source = """
func main() -> void {
    let a: string = input(1);
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("input"), [IntegerLiteral(1)]))
    assert Checker(source).check_from_source() == str(expected)

def test_141():
    source = """
func TIEN() -> int {return 1;}
func TIEN1(a: int, b: string) -> int {return 1;}
func TIEN2(a: int) -> int {return 1;}
func main() -> void {
    let a: int = TIEN() + TIEN1(1, "s") + TIEN2(3);
    let b: int = TIEN2(1.0);
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("TIEN2"), [FloatLiteral(1.0)]))
    assert Checker(source).check_from_source() == str(expected)

def test_142():
    source = """
func TIEN() -> int {return 1;}
func TIEN1(a: int, b: string) -> int {return 1;}
func TIEN2(a: int) -> int {return 1;}
func main() -> void {
    let b: int = TIEN1(1);
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("TIEN1"), [IntegerLiteral(1)]))
    assert Checker(source).check_from_source() == str(expected)

def test_143():
    source = """
func TIEN() -> int {return 1;}
func TIEN1(a: int, b: string) -> int {return 1;}
func TIEN2(a: int) -> int {return 1;}
func main() -> void {
    let b: int = TIEN(1);
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("TIEN"), [IntegerLiteral(1)]))
    assert Checker(source).check_from_source() == str(expected)

def test_144():
    source = """
func main() -> void {
    let b: string = int2str(1);
    let c: string = float2str(1.0);
    let d: string = bool2str(true);
    let e: string = int2str();
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("int2str"), []))
    assert Checker(source).check_from_source() == str(expected)

def test_145():
    source = """
func main() -> void {
    let b: string = float2str(float2str(1.0));
}
"""
    expected =  TypeMismatchInExpression(FunctionCall(Identifier("float2str"), [FunctionCall(Identifier("float2str"), [FloatLiteral(1.0)])]))
    assert Checker(source).check_from_source() == str(expected)

def test_146():
    source = """
func main() -> void {
    let b: int = str2int("1");
    let c: float = str2int("1");
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", FloatType(), FunctionCall(Identifier("str2int"), [StringLiteral('1')])))
    assert Checker(source).check_from_source() == str(expected)

def test_147():
    source = """
func main() -> void {
    let b: float = str2float("1.0");
    let c: int = str2float("1.0");
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", IntType(), FunctionCall(Identifier("str2float"), [StringLiteral('1.0')])))
    assert Checker(source).check_from_source() == str(expected)

def test_148():
    source = """
func main() -> void {
    let b: float = print("s");
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("print"), [StringLiteral('s')]))
    assert Checker(source).check_from_source() == str(expected)

def test_148():
    source = """
func TIEN() -> [int;3] {return [1,2,3];}
func main() -> void {
    let b: [int;3] = TIEN();
    let c: [int;2] = TIEN();
}
"""
    expected = TypeMismatchInStatement(VarDecl("c", ArrayType(IntType(), 2), FunctionCall(Identifier("TIEN"), [])))
    assert Checker(source).check_from_source() == str(expected)

def test_149():
    source = """
func TIEN() -> void {}
func main() -> void {
    let b = TIEN();
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", None, FunctionCall(Identifier("TIEN"), [])))
    assert Checker(source).check_from_source() == str(expected)

def test_150():
    source = """
func TIEN() -> void {}
func main() -> void {
    print("a");
    print(1);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("print"), [IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)

def test_151():
    source = """
func TIEN(a: int) -> void {}
func main() -> void {
    TIEN(1);
    TIEN(1.2);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("TIEN"), [FloatLiteral(1.2)])))
    assert Checker(source).check_from_source() == str(expected)

def test_152():
    source = """
func TIEN(a: int) -> void {}
func main() -> void {
    TIEN();
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("TIEN"), [])))
    assert Checker(source).check_from_source() == str(expected)

def test_153():
    source = """
func TIEN(a: int) -> void {}
func main() -> void {
    TIEN(1,2);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("TIEN"), [IntegerLiteral(1), IntegerLiteral(2)])))
    assert Checker(source).check_from_source() == str(expected)


def test_154():
    source = """
func main() -> void {
    1 + "A";
}
"""
    expected = TypeMismatchInStatement(ExprStmt(BinaryOp(IntegerLiteral(1), '+', StringLiteral('A'))))
    assert Checker(source).check_from_source() == str(expected)

def test_155():
    source = """
func main() -> void {
    let a: int = [1,2,3];
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", IntType(), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_156():
    source = """
func main() -> void {
    let a: [int; 3] = [1,2,"s"];
}
"""
    expected = TypeMismatchInExpression(ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), StringLiteral('s')]))
    assert Checker(source).check_from_source() == str(expected)

def test_157():
    source = """
func main() -> void {
    for (a in 1) {}
}
"""
    expected = TypeMismatchInStatement(ForStmt("a", IntegerLiteral(1), BlockStmt([])))
    assert Checker(source).check_from_source() == str(expected)

def test_158():
    source = """
func main() -> void {
    return [1,2];
}
"""
    expected = TypeMismatchInStatement(ReturnStmt(ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2)])))
    assert Checker(source).check_from_source() == str(expected)

def test_159():
    source = """
func main() -> void {
    let a = [1,2,3];
    let b = a[2][3];
}
"""
    expected = TypeMismatchInExpression(ArrayAccess(ArrayAccess(Identifier("a"), IntegerLiteral(2)), IntegerLiteral(3)))
    assert Checker(source).check_from_source() == str(expected)

def test_160():
    source = """
func main() -> void {
    print("s");
    input();
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("input"), [])))
    assert Checker(source).check_from_source() == str(expected)

def test_161():
    source = """
func main() -> void {
    let a: int = int2str(1) + float2str(1.0);
}
"""
    expected = TypeMismatchInStatement(VarDecl("a", IntType(), BinaryOp(FunctionCall(Identifier("int2str"), [IntegerLiteral(1)]), "+", FunctionCall(Identifier("float2str"), [FloatLiteral(1.0)]))))
    assert Checker(source).check_from_source() == str(expected)

def test_162():
    source = """
func main() -> void {
    let a: int = str2int();
}
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("str2int"), []))
    assert Checker(source).check_from_source() == str(expected)

def test_163():
    source = """
func TIEN(a:int) -> void{
    a = 1;
}
func main() -> void {}
"""
    expected =  TypeMismatchInStatement(Assignment(IdLValue("a"), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_163():
    source = """
func main() -> void {
    let a = [1, 2];
    a[1+0] = 1;
    a = [1,2,3];
}
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(2), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_164():
    source = """
func main() -> void {
    let a = --1 > 2 && true;
    let b = "s" + [1];
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('s'), "+", ArrayLiteral([IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)

def test_165():
    source = """
func main() -> void {
    let a:string = "a" + "b";
    let b: int = "a" + "b";
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", IntType(), BinaryOp(StringLiteral('a'), "+", StringLiteral('b'))))
    assert Checker(source).check_from_source() == str(expected)

def test_166():
    source = """
func main() -> void {
    let a = "a" - "b";
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('a'), "-", StringLiteral('b')))
    assert Checker(source).check_from_source() == str(expected)

def test_167():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = 1 >> C;
}
"""
    expected = "Undeclared Function: C"
    assert Checker(source).check_from_source() == str(expected)

def test_168():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = C >> A;
}
"""
    expected = "Undeclared Identifier: C"
    assert Checker(source).check_from_source() == str(expected)

def test_169():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = "s" >> 1;
}
"""
    expected =  TypeMismatchInExpression(BinaryOp(StringLiteral('s'), ">>", IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_170():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = 2 >> A;
    let b: string = 2 >> A;
}
"""
    expected =  TypeMismatchInStatement(VarDecl("b", StringType(), BinaryOp(IntegerLiteral(2), ">>", Identifier("A"))))
    assert Checker(source).check_from_source() == str(expected)

def test_171():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = "s" >> A;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('s'), ">>", Identifier("A")))
    assert Checker(source).check_from_source() == str(expected)

def test_172():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = "2" >> B;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('2'), ">>", Identifier("B")))
    assert Checker(source).check_from_source() == str(expected)

def test_173():
    source = """
func A(a: int) -> int {return 1;}
func B() -> int {return 1;}

func main() -> void {
    let a: int = "2" >> B;
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('2'), ">>", Identifier("B")))
    assert Checker(source).check_from_source() == str(expected)

def test_174():
    source = """
func A(a: int) -> int {return 1;}
func B() -> int {return 1;}

func main() -> void {
    let a: string = 1 >> int2str;
    let b: string = 1.0 >> float2str;
    let c: string = true >> bool2str;
    let d: string = "1" >> print;
}
"""
    expected = TypeMismatchInStatement(VarDecl("d", StringType(), BinaryOp(StringLiteral('1'), ">>", Identifier("print"))))
    assert Checker(source).check_from_source() == str(expected)

def test_175():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let a: int = 2 >> C(1);
}
"""
    expected = "Undeclared Function: C"
    assert Checker(source).check_from_source() == str(expected)

def test_176():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let b: int = 2 >> B(1);
    let a: int = 2 >> B(1.0);
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(2), ">>", FunctionCall(Identifier("B"), [FloatLiteral(1.0)])))
    assert Checker(source).check_from_source() == str(expected)

def test_177():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let b: int = 2 >> B(1);
    let a: int = 2.0 >> B(1);
}
"""
    expected = TypeMismatchInExpression(BinaryOp(FloatLiteral(2.0), ">>", FunctionCall(Identifier("B"), [IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)


def test_178():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let b: int = 2 >> A >> B(1);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)

def test_179():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 1;}

func main() -> void {
    let b: int = 2 >> A(1);
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(2), ">>", FunctionCall(Identifier("A"), [IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)

def test_180():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> void {return ;}

func main() -> void {
    let b: int = 2 >> A >> B(1);
}
"""
    expected = TypeMismatchInStatement(VarDecl("b", IntType(), BinaryOp(BinaryOp(IntegerLiteral(2), ">>", Identifier("A")), ">>", FunctionCall(Identifier("B"), [IntegerLiteral(1)]))))
    assert Checker(source).check_from_source() == str(expected)

def test_181():
    source = """
func A(a: int) -> int {return 1;}
func B(a: int, b: int) -> int {return 2;}

func main() -> void {
    let b: int = 2 >> B(1,2);
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(2), ">>", FunctionCall(Identifier("B"), [IntegerLiteral(1), IntegerLiteral(2)])))
    assert Checker(source).check_from_source() == str(expected)

def test_182():
    source = """
func A(a: int) -> int {return 1;}
func B(a: string, b: int) -> int {return 2;}

func main() -> void {
    let b: int = 2 >> B(1);
}
"""
    expected = TypeMismatchInExpression(BinaryOp(IntegerLiteral(2), ">>", FunctionCall(Identifier("B"), [IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)

def test_183():
    source = """
func TIEN(a: int) -> int {return 1;}
func main() -> void {
    let a: int = TIEN(1);
    TIEN(1);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(FunctionCall(Identifier("TIEN"), [IntegerLiteral(1)])))
    assert Checker(source).check_from_source() == str(expected)


def test_184():
    source = """
func TIEN(a: int) -> int {return 1;}
func main() -> void {
    2 >> TIEN;
}
"""
    expected = TypeMismatchInStatement(ExprStmt(BinaryOp(IntegerLiteral(2), ">>", Identifier("TIEN"))))
    assert Checker(source).check_from_source() == str(expected)

def test_185():
    source = """
func TIEN(a: int, b: int) -> int {return 1;}

func main() -> void {
    2 >> TIEN(2);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(BinaryOp(IntegerLiteral(2), ">>", FunctionCall(Identifier("TIEN"), [IntegerLiteral(2)]))))
    assert Checker(source).check_from_source() == str(expected)

def test_186():
    source = """
func A(a: int, b: int) -> void {return ;}
func B(a: int) -> int {return 1;}

func main() -> void {
    2 >> B >> A(2);
}
"""
    expected = "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)


def test_187():
    source = """
func A(a: int, b: int) -> void {return ;}
func B(a: int) -> int {return 1;}

func main() -> void {
    "s" >> A(2);
}
"""
    expected = TypeMismatchInStatement(ExprStmt(BinaryOp(StringLiteral('s'), ">>", FunctionCall(Identifier("A"), [IntegerLiteral(2)]))))
    assert Checker(source).check_from_source() == str(expected)

def test_188():
    source = """
func A(a: int, b: int) -> void {return ;}
func B(a: int) -> int {return 1;}

func main() -> void {
    1 >> C(1);
}
"""
    expected = "Undeclared Function: C"
    assert Checker(source).check_from_source() == str(expected)


def test_188():
    source = """
func main() -> void {
    let a = "s" > "c";
}
"""
    expected = TypeMismatchInExpression(BinaryOp(StringLiteral('s'), ">", StringLiteral('c')))
    assert Checker(source).check_from_source() == str(expected)

def test_189():
    source = """
func int2str() -> void {return; }
func main() -> void {return; }
"""
    expected = "Redeclared Function: int2str"
    assert Checker(source).check_from_source() == str(expected)

def test_190():
    source = """
func main() -> void { return; }
func float2str() -> void { return; }
"""
    expected = "Redeclared Function: float2str"
    assert Checker(source).check_from_source() == str(expected)


def test_191():
    source = """
const bool2str = 1;
func main() -> void { return; }
"""
    expected = "Redeclared Constant: bool2str"
    assert Checker(source).check_from_source() == str(expected)


def test_192():
    source = """
func str2int() -> void { return; }
func main() -> void { return; }
"""
    expected = "Redeclared Function: str2int"
    assert Checker(source).check_from_source() == str(expected)


def test_193():
    source = """
func str2float() -> void { return; }
func main() -> void { return; }
"""
    expected = "Redeclared Function: str2float"
    assert Checker(source).check_from_source() == str(expected)

def test_194():
    source = """
func main() -> void { 
    let a = int2str(1.0);
 }
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("int2str"), [FloatLiteral(1.0)]))
    assert Checker(source).check_from_source() == str(expected)

def test_195():
    source = """
func main() -> void { 
    let a = str2int();
 }
"""
    expected = TypeMismatchInExpression(FunctionCall(Identifier("str2int"), []))
    assert Checker(source).check_from_source() == str(expected)

def test_196():
    source = """
const a = [1, 2];
func main() -> void { 
    a = [1, 3];
 }
"""
    expected = TypeMismatchInStatement(Assignment(IdLValue("a"), ArrayLiteral([IntegerLiteral(1), IntegerLiteral(3)])))
    assert Checker(source).check_from_source() == str(expected)

def test_1966():
    source = """
func foo(a: [int; 2]) -> void {
    a[1] = 2;
    a = [1, 3];
}
func main() -> void {}
"""
    expected = TypeMismatchInStatement(Assignment(ArrayAccessLValue(Identifier("a"), IntegerLiteral(1)), IntegerLiteral(2)))
    assert Checker(source).check_from_source() == str(expected)

def test_197():
    source = """
const a = [];
func main() -> void {}
"""
    expected = TypeCannotBeInferred(ConstDecl("a", None, ArrayLiteral([])))
    assert Checker(source).check_from_source() == str(expected)

def test_198():
    source = """
const a: [int; 0] = [];
func main() -> void {}
"""
    expected = 'Static checking passed'
    assert Checker(source).check_from_source() == str(expected)

def test_199():
    source = """
func main() -> void {
    let a = [];
}
"""
    expected = TypeCannotBeInferred(VarDecl("a", None, ArrayLiteral([])))
    assert Checker(source).check_from_source() == str(expected)

def test_200():
    source = """
func main() -> void {
    let a: [int; 0] = 1;
}
"""
    expected =  TypeMismatchInStatement(VarDecl("a", ArrayType(IntType(), 0), IntegerLiteral(1)))
    assert Checker(source).check_from_source() == str(expected)

def test_201():
    source = """
func main() -> void {
    let a: [int; 0] = [];
}
"""
    expected =  'Static checking passed'
    assert Checker(source).check_from_source() == str(expected)

def test_202():
    source = """
const a = foo();
func foo() -> int{return 1;}
func main() -> void {

}
"""
    expected =  'Undeclared Function: foo'
    assert Checker(source).check_from_source() == str(expected)

def test_203():
    source = """
const foo = 1;
func foo() -> int{return 1;}
func main() -> void {

}
"""
    expected =  'Redeclared Function: foo'
    assert Checker(source).check_from_source() == str(expected)

def test_204():
    source = """
func main() -> void {
    let a:int = foo();
}
func foo() -> int{return 1;}
"""
    expected =  'Static checking passed'
    assert Checker(source).check_from_source() == str(expected)

def test_205():
    source = """
func main() -> void {
    let a:string = "S" + 1;
    let b:string = "S" + true;
    let c:string = "S" + 1.0;
    let d:string = "S" + "s";
}
"""
    expected =  'Static checking passed'
    assert Checker(source).check_from_source() == str(expected)

def test_206():
    source = """
func main() -> void {
    let a:string = 1 + "S";
}
"""
    expected =  "Static checking passed"
    assert Checker(source).check_from_source() == str(expected)