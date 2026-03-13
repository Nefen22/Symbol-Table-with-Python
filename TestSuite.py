import unittest
from TestUtils import TestUtils


class TestSymbolTable(unittest.TestCase):

    def test_0(self):
        input = ["INSERT a number"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 10000))

    def test_1(self):
        input = ["INSERT a number", "INSERT a number"]
        expected = ["Redeclared: INSERT a number"]
        self.assertTrue(TestUtils.check(input, expected, 10001))

    def test_2(self):
        input = ["INSERT x number", "ASSIGN x 123"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10002))

    def test_3(self):
        input = ["INSERT x string", "ASSIGN x 'abc'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10003))

    def test_4(self):
        input = ["ASSIGN x 5"]
        expected = ["Undeclared: ASSIGN x 5"]
        self.assertTrue(TestUtils.check(input, expected, 10004))

    def test_5(self):
        input = ["INSERT x number", "ASSIGN x 'a'"]
        expected = ["TypeMismatch: ASSIGN x 'a'"]
        self.assertTrue(TestUtils.check(input, expected, 10005))

    def test_6(self):
        input = ["INSERT x string", "ASSIGN x 100"]
        expected = ["TypeMismatch: ASSIGN x 100"]
        self.assertTrue(TestUtils.check(input, expected, 10006))

    def test_7(self):
        input = ["INSERT x number", "BEGIN", "INSERT x number", "END"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10007))

    def test_8(self):
        input = ["BEGIN", "END"]
        expected = []
        self.assertTrue(TestUtils.check(input, expected, 10008))

    def test_9(self):
        input = ["END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 10009))

    def test_10(self):
        input = ["BEGIN"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 10010))

    def test_11(self):
        input = ["INSERT x number", "LOOKUP x"]
        expected = ["success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 10011))

    def test_12(self):
        input = ["LOOKUP x"]
        expected = ["Undeclared: LOOKUP x"]
        self.assertTrue(TestUtils.check(input, expected, 10012))

    def test_13(self):
        input = ["PRINT"]
        expected = [""]
        self.assertTrue(TestUtils.check(input, expected, 10013))

    def test_14(self):
        input = ["INSERT a number", "INSERT b string", "PRINT"]
        expected = ["success", "success", "a//0 b//0"]
        self.assertTrue(TestUtils.check(input, expected, 10014))

    def test_15(self):
        input = ["INSERT a number", "INSERT b string", "RPRINT"]
        expected = ["success", "success", "b//0 a//0"]
        self.assertTrue(TestUtils.check(input, expected, 10015))

    def test_16(self):
        input = ["INSERT x number", "BEGIN", "LOOKUP x"]
        expected = ["UnclosedBlock: 1"]
        self.assertTrue(TestUtils.check(input, expected, 10016))

    def test_17(self):
        input = ["INSERT x number", "BEGIN", "INSERT x number", "LOOKUP x", "END"]
        expected = ["success", "success", "1"]
        self.assertTrue(TestUtils.check(input, expected, 10017))

    def test_18(self):
        input = ["INSERT x number", "BEGIN", "INSERT x string", "ASSIGN x 123"]
        expected = ["TypeMismatch: ASSIGN x 123"]
        self.assertTrue(TestUtils.check(input, expected, 10018))

    def test_19(self):
        input = ["BEGIN", "INSERT x number", "BEGIN", "END", "END"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 10019))

    def test_20(self):
        input = ["BEGIN", "BEGIN", "END", "END", "END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 10020))

    def test_21(self):
        input = ["INSERT a string", "ASSIGN a '123abc'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10021))

    def test_22(self):
        input = ["INSERT a string", "ASSIGN a 'abc_1'"]
        expected = ["Invalid: ASSIGN a 'abc_1'"]
        self.assertTrue(TestUtils.check(input, expected, 10022))

    def test_23(self):
        input = ["INSERT a number", "ASSIGN a 12.5"]
        expected = ["Invalid: ASSIGN a 12.5"]
        self.assertTrue(TestUtils.check(input, expected, 10023))

    def test_24(self):
        input = ["BEGIN", "INSERT x number", "BEGIN", "INSERT x string", "PRINT", "END", "END"]
        expected = ["success", "success", "x//2"]
        self.assertTrue(TestUtils.check(input, expected, 10024))

    def test_25(self):
        input = ["INSERT x number", "ASSIGN x y"]
        expected = ["Undeclared: ASSIGN x y"]
        self.assertTrue(TestUtils.check(input, expected, 10025))

    def test_26(self):
        input = ["ASSIGN x y"]
        expected = ["Undeclared: ASSIGN x y"]
        self.assertTrue(TestUtils.check(input, expected, 10026))

    def test_27(self):
        input = ["INSERT x number", "INSERT y string", "ASSIGN x y"]
        expected = ["TypeMismatch: ASSIGN x y"]
        self.assertTrue(TestUtils.check(input, expected, 10027))

    def test_28(self):
        input = ["INSERT x string", "INSERT y number", "ASSIGN x y"]
        expected = ["TypeMismatch: ASSIGN x y"]
        self.assertTrue(TestUtils.check(input, expected, 10028))

    def test_29(self):
        input = ["BEGIN", "INSERT a number", "ASSIGN a 5", "END"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10029))

    def test_30(self):
        input = ["INSERT x string", "INSERT y string", "ASSIGN x y"]
        expected = ["success", "success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10030))

    def test_31(self):
        input = ["INSERT x number", "INSERT y number", "ASSIGN x y"]
        expected = ["success", "success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10031))

    def test_32(self):
        input = ["INSERT x number", "INSERT x number"]
        expected = ["Redeclared: INSERT x number"]
        self.assertTrue(TestUtils.check(input, expected, 10032))

    def test_33(self):
        input = ["INSERT x string", "BEGIN", "INSERT x number", "LOOKUP x", "END"]
        expected = ["success", "success", "1"]
        self.assertTrue(TestUtils.check(input, expected, 10033))

    def test_34(self):
        input = ["INSERT x string", "BEGIN", "LOOKUP x", "END"]
        expected = ["success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 10034))

    def test_35(self):
        input = ["INSERT x string", "BEGIN", "INSERT y number", "RPRINT", "END", "RPRINT"]
        expected = ["success", "success", "y//1 x//0", "x//0"]
        self.assertTrue(TestUtils.check(input, expected, 10035))

    def test_36(self):
        input = ["INSERT a number", "ASSIGN a a"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10036))

    def test_37(self):
        input = ["BEGIN", "BEGIN", "INSERT a number", "END", "END"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 10037))

    def test_38(self):
        input = ["BEGIN", "BEGIN"]
        expected = ["UnclosedBlock: 2"]
        self.assertTrue(TestUtils.check(input, expected, 10038))

    def test_39(self):
        input = ["INSERT x string", "ASSIGN x 'ab@c'"]
        expected = ["Invalid: ASSIGN x 'ab@c'"]
        self.assertTrue(TestUtils.check(input, expected, 10039))

    def test_40(self):
        input = ["INSERT x string", "ASSIGN x 'ab c'"]
        expected = ["Invalid: ASSIGN x 'ab c'"]
        self.assertTrue(TestUtils.check(input, expected, 10040))

    def test_41(self):
        input = ["INSERT x string", "ASSIGN x 'ABC'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10041))

    def test_42(self):
        input = ["INSERT x number", "ASSIGN x -10"]
        expected = ["Invalid: ASSIGN x -10"]
        self.assertTrue(TestUtils.check(input, expected, 10042))

    def test_43(self):
        input = ["INSERT x number", "ASSIGN x 10a"]
        expected = ["Invalid: ASSIGN x 10a"]
        self.assertTrue(TestUtils.check(input, expected, 10043))

    def test_44(self):
        input = ["INSERT x number", "ASSIGN x 001"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10044))

    def test_45(self):
        input = ["INSERT _x number"]
        expected = ["Invalid: INSERT _x number"]
        self.assertTrue(TestUtils.check(input, expected, 10045))

    def test_46(self):
        input = ["INSERT x_ number"]
        expected = ["success"]
        self.assertTrue(TestUtils.check(input, expected, 10046))

    def test_47(self):
        input = ["INSERT X number"]
        expected = ["Invalid: INSERT X number"]
        self.assertTrue(TestUtils.check(input, expected, 10047))

    def test_48(self):
        input = ["INSERT x Number"]
        expected = ["Invalid: INSERT x Number"]
        self.assertTrue(TestUtils.check(input, expected, 10048))

    def test_49(self):
        input = ["INSERT x string", "ASSIGN x"]
        expected = ["Invalid: ASSIGN x"]
        self.assertTrue(TestUtils.check(input, expected, 10049))
        
    def test_50(self):
        input = ["BEGIN", "END", "END"]
        expected = ["UnknownBlock"]
        self.assertTrue(TestUtils.check(input, expected, 10050))

    def test_51(self):
        input = ["BEGIN", "INSERT a number", "BEGIN", "INSERT b string", "END", "END"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10051))

    def test_52(self):
        input = ["INSERT x number", "BEGIN", "BEGIN", "LOOKUP x", "END", "END"]
        expected = ["success", "0"]
        self.assertTrue(TestUtils.check(input, expected, 10052))

    def test_53(self):
        input = ["INSERT a number", "BEGIN", "INSERT a string", "LOOKUP a", "END", "LOOKUP a"]
        expected = ["success", "success", "1", "0"]
        self.assertTrue(TestUtils.check(input, expected, 10053))

    def test_54(self):
        input = ["BEGIN", "INSERT a number", "BEGIN", "INSERT a string", "RPRINT", "END", "END"]
        expected = ["success", "success", "a//2"]
        self.assertTrue(TestUtils.check(input, expected, 10054))

    def test_55(self):
        input = ["INSERT x number", "BEGIN", "INSERT y number", "PRINT", "END"]
        expected = ["success", "success", "x//0 y//1"]
        self.assertTrue(TestUtils.check(input, expected, 10055))

    def test_56(self):
        input = ["INSERT x string", "ASSIGN x 'a12C'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10056))

    def test_57(self):
        input = ["BEGIN", "ASSIGN x 123"]
        expected = ["Undeclared: ASSIGN x 123"]
        self.assertTrue(TestUtils.check(input, expected, 10057))

    def test_58(self):
        input = ["BEGIN", "INSERT a number", "END", "ASSIGN a 5"]
        expected = ["Undeclared: ASSIGN a 5"]
        self.assertTrue(TestUtils.check(input, expected, 10058))

    def test_59(self):
        input = ["INSERT a string", "ASSIGN a 'a12C'"]
        expected = ["success", "success"]
        self.assertTrue(TestUtils.check(input, expected, 10059))