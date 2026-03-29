# Generated from IfGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .IfGrammarParser import IfGrammarParser
else:
    from IfGrammarParser import IfGrammarParser

# This class defines a complete listener for a parse tree produced by IfGrammarParser.
class IfGrammarListener(ParseTreeListener):

    # Enter a parse tree produced by IfGrammarParser#program.
    def enterProgram(self, ctx:IfGrammarParser.ProgramContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#program.
    def exitProgram(self, ctx:IfGrammarParser.ProgramContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#statement.
    def enterStatement(self, ctx:IfGrammarParser.StatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#statement.
    def exitStatement(self, ctx:IfGrammarParser.StatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#ifStatement.
    def enterIfStatement(self, ctx:IfGrammarParser.IfStatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#ifStatement.
    def exitIfStatement(self, ctx:IfGrammarParser.IfStatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#block.
    def enterBlock(self, ctx:IfGrammarParser.BlockContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#block.
    def exitBlock(self, ctx:IfGrammarParser.BlockContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#condition.
    def enterCondition(self, ctx:IfGrammarParser.ConditionContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#condition.
    def exitCondition(self, ctx:IfGrammarParser.ConditionContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#expression.
    def enterExpression(self, ctx:IfGrammarParser.ExpressionContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#expression.
    def exitExpression(self, ctx:IfGrammarParser.ExpressionContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#comparator.
    def enterComparator(self, ctx:IfGrammarParser.ComparatorContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#comparator.
    def exitComparator(self, ctx:IfGrammarParser.ComparatorContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#assignment.
    def enterAssignment(self, ctx:IfGrammarParser.AssignmentContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#assignment.
    def exitAssignment(self, ctx:IfGrammarParser.AssignmentContext):
        pass



del IfGrammarParser