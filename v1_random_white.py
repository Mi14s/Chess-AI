# bot plays as white, makes completely random moves
# NOT FINISHED
import random
board = {}
for i in "abcdefgh":
    board[(i, 2)] = "pawn1"
for i in "abcdefgh":
    board[(i, 3)] = "None"
for i in "abcdefgh":
    board[(i, 4)] = "None"
for i in "abcdefgh":
    board[(i, 5)] = "None"
for i in "abcdefgh":
    board[(i, 6)] = "None"
for i in "abcdefgh":
    board[(i, 7)] = "pawn2"
for i in "abcdefgh":
    if i =="a" or i=="h":
        board[(i, 1)] = "rook1"
    if i =="g" or i=="b":
        board[(i, 1)] = "knight1"
    if i =="c" or i=="f":
        board[(i, 1)] = "bishop1"
    if i =="d":
        board[(i, 1)] = "queen1"
    if i =="e":
        board[(i, 1)] = "king1"
for i in "abcdefgh":
    if i =="a" or i=="h":
        board[(i, 8)] = "rook2"
    if i =="g" or i=="b":
        board[(i, 8)] = "knight2"
    if i =="c" or i=="f":
        board[(i, 8)] = "bishop2"
    if i =="d":
        board[(i, 8)] = "queen2"
    if i =="e":
        board[(i, 8)] = "king2"
board[("e", 4)] = "knight2"
turn = "white"
letternums = {"a":1, "b":2, "c":3, "d":4, "e":5, "f":6, "g":7, "h":8}
numsletter = {1:"a", 2:"b", 3:"c", 4:"d", 5:"e", 6:"f", 7:"g", 8:"h"}
pieces = {"queen1":"♕", "king1":"♔", "rook1":"♖", "bishop1":"♗", "knight1":"♘", "pawn1":"♙","queen2":"♛", "king2":"♚", "rook2":"♜", "bishop2":"♝", "knight2":"♞", "pawn2":"♟︎", "None":" "}
first = False
while True:
    if first:
        border = "  +---+---+---+---+---+---+---+---+"
        string8 = "8 | "+pieces[board["h",8]]+" | "+pieces[board["g",8]]+" | "+pieces[board["f",8]]+" | "+pieces[board["e",8]]+" | "+pieces[board["d",8]]+" | "+pieces[board["c",8]]+" | "+pieces[board["b",8]]+" | "+pieces[board["a",8]]+" |"
        string7 = "7 | "+pieces[board["h",7]]+" | "+pieces[board["g",7]]+" | "+pieces[board["f",7]]+" | "+pieces[board["e",7]]+" | "+pieces[board["d",7]]+" | "+pieces[board["c",7]]+" | "+pieces[board["b",7]]+" | "+pieces[board["a",7]]+" |"
        string6 = "6 | "+pieces[board["h",6]]+" | "+pieces[board["g",6]]+" | "+pieces[board["f",6]]+" | "+pieces[board["e",6]]+" | "+pieces[board["d",6]]+" | "+pieces[board["c",6]]+" | "+pieces[board["b",6]]+" | "+pieces[board["a",6]]+" |"
        string5 = "5 | "+pieces[board["h",5]]+" | "+pieces[board["g",5]]+" | "+pieces[board["f",5]]+" | "+pieces[board["e",5]]+" | "+pieces[board["d",5]]+" | "+pieces[board["c",5]]+" | "+pieces[board["b",5]]+" | "+pieces[board["a",5]]+" |"
        string4 = "4 | "+pieces[board["h",4]]+" | "+pieces[board["g",4]]+" | "+pieces[board["f",4]]+" | "+pieces[board["e",4]]+" | "+pieces[board["d",4]]+" | "+pieces[board["c",4]]+" | "+pieces[board["b",4]]+" | "+pieces[board["a",4]]+" |"
        string3 = "3 | "+pieces[board["h",3]]+" | "+pieces[board["g",3]]+" | "+pieces[board["f",3]]+" | "+pieces[board["e",3]]+" | "+pieces[board["d",3]]+" | "+pieces[board["c",3]]+" | "+pieces[board["b",3]]+" | "+pieces[board["a",3]]+" |"
        string2 = "2 | "+pieces[board["h",2]]+" | "+pieces[board["g",2]]+" | "+pieces[board["f",2]]+" | "+pieces[board["e",2]]+" | "+pieces[board["d",2]]+" | "+pieces[board["c",2]]+" | "+pieces[board["b",2]]+" | "+pieces[board["a",2]]+" |"
        string1 = "1 | "+pieces[board["h",1]]+" | "+pieces[board["g",1]]+" | "+pieces[board["f",1]]+" | "+pieces[board["e",1]]+" | "+pieces[board["d",1]]+" | "+pieces[board["c",1]]+" | "+pieces[board["b",1]]+" | "+pieces[board["a",1]]+" |"
        print(border)
        print(string1)
        print(border)
        print(string2)
        print(border)
        print(string3)
        print(border)
        print(string4)
        print(border)
        print(string5)
        print(border)
        print(string6)
        print(border)
        print(string7)
        print(border)
        print(string8)
        print(border)
        print("    h   g   f   e   d   c   b   a")

    first = True
    if turn == "white":
        possible_moves = []
        rookmoves = []
        knightmoves = []
        bishopmoves = []
        queenmoves = []
        turn = "black"
        for square, piece in board.items():
            if piece != "None":
                if len(piece) != len(piece.replace("1", "")):
                    if piece == "pawn1":
                        # pawn forward 1
                        if board[(square[0], square[1] + 1)] == "None":
                            move = (square[0], square[1] + 1)
                            move = (str(move)).replace(" ", "")
                            annotation = ""
                            for i in move:
                                if i in "abcdefgh12345678":
                                    annotation += i
                            possible_moves.append(annotation)
                        # pawn forward 2 at start
                        if square[1] == 2:    
                            if board[(square[0], square[1] + 2)] == "None" and board[(square[0], square[1] + 1)] == "None":
                                move = (square[0], square[1] + 2)
                                move = (str(move)).replace(" ", "")
                                annotation = ""
                                for i in move:
                                    if i in "abcdefgh12345678":
                                        annotation += i
                                possible_moves.append(annotation)
                        # pawn taking :(
                        if square[0] != "h":
                            if len(board[(numsletter[letternums[square[0]] + 1], square[1] + 1)]) != len(board[(numsletter[letternums[square[0]] + 1], square[1] + 1)].replace("2", "")):
                                possible_moves.append(square[0]+"x"+numsletter[(letternums[square[0]])+1]+str(square[1]+1))
                        if square[0] != "a":
                            if len(board[(numsletter[letternums[square[0]] - 1], square[1] + 1)]) != len(board[(numsletter[letternums[square[0]] - 1], square[1] + 1)].replace("2", "")):
                                possible_moves.append(square[0]+"x"+numsletter[(letternums[square[0]])-1]+str(square[1]+1))     
                    elif piece == "rook1":
                        rowpossitive = True
                        count = square[1]
                        if count != 8:
                            while rowpossitive:
                                count += 1
                                if count <= 8:
                                    if len(board[square[0], count]) == len((board[square[0], count]).replace("1", "")):
                                        if len(board[square[0], count]) == len((board[square[0], count]).replace("2", "")):
                                            rookmoves.append(("R"+square[0]+ str(count), [square[0], square[1]]))
                                        else:
                                            rookmoves.append(("R"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            rowpossitive = False
                                    else:
                                        rowpossitive = False
                                else:
                                    rowpossitive = False
                        rownegetive = True
                        count = square[1]
                        if count != 1:
                            while rownegetive:
                                count -= 1
                                if count >= 1:
                                    if len(board[square[0], count]) == len((board[square[0], count]).replace("1", "")):
                                        if len(board[square[0], count]) == len((board[square[0], count]).replace("2", "")):
                                            rookmoves.append(("R"+square[0]+ str(count), [square[0], square[1]]))
                                        else:
                                            rookmoves.append(("R"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            rownegetive = False
                                    else:
                                        rownegetive = False
                                else:
                                    rownegetive = False
                        columbpositive = True
                        count = letternums[square[0]]
                        if count != 8:
                            while columbpositive:
                                count += 1
                                if count <= 8:
                                    if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("1", "")):  # check if 1
                                        if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("2", "")):  # check if 2
                                            rookmoves.append(("R"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                        else:
                                            rookmoves.append(("R"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            columbpositive = False
                                    else:
                                        columbpositive = False
                                else:
                                    columbpositive = False
                        columbnegetive = True
                        count = letternums[square[0]]
                        if count != 1:
                            while columbnegetive:
                                count -= 1
                                if count >= 1:
                                    if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("1", "")):  # check if 1
                                        if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("2", "")):  # check if 2
                                            rookmoves.append(("R"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                        else:
                                            rookmoves.append(("R"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            columbnegetive = False
                                    else:
                                        columbnegetive = False
                                else:
                                    columbnegetive = False
                    elif piece == "knight1":
                        if square[1] < 7 and square[0] != "h":
                            if len(board[numsletter[(letternums[square[0]]+1)], square[1]+2]) == len((board[numsletter[(letternums[square[0]]+1)], square[1]+2]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]+1)], square[1]+2]) == len((board[numsletter[(letternums[square[0]]+1)], square[1]+2]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]+1)])+ str(square[1]+2), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]+1)])+ str(square[1]+2), [square[0], square[1]]))
                        if square[1] < 7 and square[0] != "a":
                            if len(board[numsletter[(letternums[square[0]]-1)], square[1]+2]) == len((board[numsletter[(letternums[square[0]]-1)], square[1]+2]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]-1)], square[1]+2]) == len((board[numsletter[(letternums[square[0]]-1)], square[1]+2]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]-1)])+ str(square[1]+2), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]-1)])+ str(square[1]+2), [square[0], square[1]]))
                        if square[1] > 2 and square[0] != "h":
                            if len(board[numsletter[(letternums[square[0]]+1)], square[1]-2]) == len((board[numsletter[(letternums[square[0]]+1)], square[1]-2]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]+1)], square[1]-2]) == len((board[numsletter[(letternums[square[0]]+1)], square[1]-2]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]+1)])+ str(square[1]-2), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]+1)])+ str(square[1]-2), [square[0], square[1]]))
                        if square[1] > 2 and square[0] != "a":
                            if len(board[numsletter[(letternums[square[0]]-1)], square[1]-2]) == len((board[numsletter[(letternums[square[0]]-1)], square[1]-2]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]-1)], square[1]-2]) == len((board[numsletter[(letternums[square[0]]-1)], square[1]-2]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]+-1)])+ str(square[1]-2), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]-1)])+ str(square[1]-2), [square[0], square[1]]))
                        if square[0] not in "gh" and square[1] > 1:
                            if len(board[numsletter[(letternums[square[0]]+2)], square[1]-1]) == len((board[numsletter[(letternums[square[0]]+2)], square[1]-1]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]+2)], square[1]-1]) == len((board[numsletter[(letternums[square[0]]+2)], square[1]-1]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]+2)])+ str(square[1]-1), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]+2)])+ str(square[1]-1), [square[0], square[1]]))
                        if square[0] not in "gh" and square[1] < 8:
                            if len(board[numsletter[(letternums[square[0]]+2)], square[1]+1]) == len((board[numsletter[(letternums[square[0]]+2)], square[1]+1]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]+2)], square[1]+1]) == len((board[numsletter[(letternums[square[0]]+2)], square[1]+1]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]+2)])+ str(square[1]+1), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]+2)])+ str(square[1]+1), [square[0], square[1]]))
                        if square[0] not in "ab" and square[1] > 1:
                            if len(board[numsletter[(letternums[square[0]]-2)], square[1]-1]) == len((board[numsletter[(letternums[square[0]]-2)], square[1]-1]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]-2)], square[1]-1]) == len((board[numsletter[(letternums[square[0]]-2)], square[1]-1]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]-2)])+ str(square[1]-1), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]-2)])+ str(square[1]-1), [square[0], square[1]]))
                        if square[0] not in "ab" and square[1] < 8:
                            if len(board[numsletter[(letternums[square[0]]-2)], square[1]+1]) == len((board[numsletter[(letternums[square[0]]-2)], square[1]+1]).replace("1", "")):
                                if len(board[numsletter[(letternums[square[0]]-2)], square[1]+1]) == len((board[numsletter[(letternums[square[0]]-2)], square[1]+1]).replace("2", "")):
                                    knightmoves.append(("N"+(numsletter[(letternums[square[0]]-2)])+ str(square[1]+1), [square[0], square[1]]))
                                else:
                                    knightmoves.append(("Nx"+(numsletter[(letternums[square[0]]-2)])+ str(square[1]+1), [square[0], square[1]]))
                        

                    elif piece == "bishop1":
                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 8 and row != 8:
                            while upright:
                                row += 1
                                col += 1
                                if row <= 8 and col <= 8:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    
                        downleft = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 1 and row != 1:
                            while downleft:
                                row -= 1
                                col -= 1
                                if row >= 1 and col >= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            downleft = False
                                    else:
                                        downleft = False
                                else:
                                    downleft = False
                    

                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 1 and row != 8:
                            while upright:
                                row += 1
                                col -= 1
                                if row <= 8 and col >= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    

                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 8 and row != 1:
                            while upright:
                                row -= 1
                                col += 1
                                if row >= 1 and col <= 8:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    
                    elif piece == "king1":
                        if square[0] not in "h" and square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]+1],square[1]+1]) == len(board[numsletter[letternums[square[0]]+1],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+1],square[1]+1]) == len(board[numsletter[letternums[square[0]]+1],square[1]+1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]+1]+str(square[1]+1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]+1]+str(square[1]+1))
                        if square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]+0],square[1]+1]) == len(board[numsletter[letternums[square[0]]+0],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+0],square[1]+1]) == len(board[numsletter[letternums[square[0]]+0],square[1]+1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]+0]+str(square[1]+1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]+0]+str(square[1]+1))
                        if square[0] not in "a" and square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]-1],square[1]+1]) == len(board[numsletter[letternums[square[0]]-1],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]-1],square[1]+1]) == len(board[numsletter[letternums[square[0]]-1],square[1]+1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]-1]+str(square[1]+1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]-1]+str(square[1]+1))
                        if square[0] not in "h" and square[1] != 1:
                            if len(board[numsletter[letternums[square[0]]+1],square[1]-1]) == len(board[numsletter[letternums[square[0]]+1],square[1]-1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+1],square[1]-1]) == len(board[numsletter[letternums[square[0]]+1],square[1]-1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]+1]+str(square[1]-1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]+1]+str(square[1]-1))
                        if square[1] != 1:
                            if len(board[numsletter[letternums[square[0]]+0],square[1]-1]) == len(board[numsletter[letternums[square[0]]+0],square[1]-1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+0],square[1]-1]) == len(board[numsletter[letternums[square[0]]+0],square[1]-1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]+0]+str(square[1]-1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]+0]+str(square[1]-1))
                        if square[0] not in "a" and square[1] != 1:
                            if len(board[numsletter[letternums[square[0]]-1],square[1]-1]) == len(board[numsletter[letternums[square[0]]-1],square[1]-1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]-1],square[1]-1]) == len(board[numsletter[letternums[square[0]]-1],square[1]-1].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]-1]+str(square[1]-1))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]-1]+str(square[1]-1))
                        if square[0] not in "h":
                            if len(board[numsletter[letternums[square[0]]+1],square[1]-0]) == len(board[numsletter[letternums[square[0]]+1],square[1]-0].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+1],square[1]-0]) == len(board[numsletter[letternums[square[0]]+1],square[1]-0].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]+1]+str(square[1]-0))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]+1]+str(square[1]-0))
                        if square[0] not in "a":
                            if len(board[numsletter[letternums[square[0]]-1],square[1]-0]) == len(board[numsletter[letternums[square[0]]-1],square[1]-0].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]-1],square[1]-0]) == len(board[numsletter[letternums[square[0]]-1],square[1]-0].replace("2","")):
                                    possible_moves.append("K"+numsletter[letternums[square[0]]-1]+str(square[1]-0))
                                else:
                                    possible_moves.append("Kx"+numsletter[letternums[square[0]]-1]+str(square[1]-0))

                    elif piece == "queen1":  
                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 8 and row != 8:
                            while upright:
                                row += 1
                                col += 1
                                if row <= 8 and col <= 8:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            queenmoves.append(("Q"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Qx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    
                        downleft = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 1 and row != 1:
                            while downleft:
                                row -= 1
                                col -= 1
                                if row >= 1 and col >= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            queenmoves.append(("Q"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Qx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            downleft = False
                                    else:
                                        downleft = False
                                else:
                                    downleft = False
                    

                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 1 and row != 8:
                            while upright:
                                row += 1
                                col -= 1
                                if row <= 8 and col >= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            queenmoves.append(("Q"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Qx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    

                        upright = True
                        col = square[1]
                        row = letternums[square[0]]
                        if col != 8 and row != 1:
                            while upright:
                                row -= 1
                                col += 1
                                if row >= 1 and col <= 8:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            queenmoves.append(("Q"+numsletter[row]+ str(col), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Qx"+numsletter[row]+ str(col), [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                        rowpossitive = True
                        count = square[1]
                        if count != 8:
                            while rowpossitive:
                                count += 1
                                if count <= 8:
                                    if len(board[square[0], count]) == len((board[square[0], count]).replace("1", "")):
                                        if len(board[square[0], count]) == len((board[square[0], count]).replace("2", "")):
                                            queenmoves.append(("Q"+square[0]+ str(count), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Q"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            rowpossitive = False
                                    else:
                                        rowpossitive = False
                                else:
                                    rowpossitive = False
                        rownegetive = True
                        count = square[1]
                        if count != 1:
                            while rownegetive:
                                count -= 1
                                if count >= 1:
                                    if len(board[square[0], count]) == len((board[square[0], count]).replace("1", "")):
                                        if len(board[square[0], count]) == len((board[square[0], count]).replace("2", "")):
                                            queenmoves.append(("Q"+square[0]+ str(count), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Q"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            rownegetive = False
                                    else:
                                        rownegetive = False
                                else:
                                    rownegetive = False
                        columbpositive = True
                        count = letternums[square[0]]
                        if count != 8:
                            while columbpositive:
                                count += 1
                                if count <= 8:
                                    if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("1", "")):  # check if 1
                                        if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("2", "")):  # check if 2
                                            queenmoves.append(("Q"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Q"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            columbpositive = False
                                    else:
                                        columbpositive = False
                                else:
                                    columbpositive = False
                        columbnegetive = True
                        count = letternums[square[0]]
                        if count != 1:
                            while columbnegetive:
                                count -= 1
                                if count >= 1:
                                    if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("1", "")):  # check if 1
                                        if len(board[numsletter[count], square[1]]) == len((board[numsletter[count], square[1]]).replace("2", "")):  # check if 2
                                            queenmoves.append(("Q"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                        else:
                                            queenmoves.append(("Q"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            columbnegetive = False
                                    else:
                                        columbnegetive = False
                                else:
                                    columbnegetive = False


        
        
        
        
        
        
        
        
        
        
        
        
        move_names = []
        for item in rookmoves:
            move_names.append(item[0])
        for item in rookmoves:
            move_str = item[0]
            start_pos = item[1]
            if move_names.count(move_str) == 1:
                possible_moves.append(move_str)
            else:
                dupes = []
                for o in rookmoves:
                    if o[0] == move_str:
                        dupes.append(o)
                r1_start = dupes[0][1]
                r2_start = dupes[1][1]
                if r1_start[0] != r2_start[0]:
                    newmove= "R" +start_pos[0] + move_str[1:]
                    possible_moves.append(newmove)
                else:
                    newmove = "R" + str(start_pos[1])+move_str[1:]
                    possible_moves.append(newmove)
        move_names = []
        for item in knightmoves:
            move_names.append(item[0])
        for item in knightmoves:
            move_str = item[0]
            start_pos = item[1]
            if move_names.count(move_str) == 1:
                possible_moves.append(move_str)
            else:
                dupes = []
                for o in knightmoves:
                    if o[0] == move_str:
                        dupes.append(o)
                r1_start = dupes[0][1]
                r2_start = dupes[1][1]
                if r1_start[0] != r2_start[0]:
                    newmove= "N" +start_pos[0] + move_str[1:]
                    possible_moves.append(newmove)
                else:
                    newmove = "N" + str(start_pos[1])+move_str[1:]
                    possible_moves.append(newmove)
        move_names = []
        for item in bishopmoves:
            move_names.append(item[0])
        for item in bishopmoves:
            move_str = item[0]
            start_pos = item[1]
            if move_names.count(move_str) == 1:
                possible_moves.append(move_str)
            else:
                dupes = []
                for o in bishopmoves:
                    if o[0] == move_str:
                        dupes.append(o)
                r1_start = dupes[0][1]
                r2_start = dupes[1][1]
                if r1_start[0] != r2_start[0]:
                    newmove= "B" +start_pos[0] + move_str[1:]
                    possible_moves.append(newmove)
                else:
                    newmove = "B" + str(start_pos[1])+move_str[1:]
                    possible_moves.append(newmove)
        move_names = []
        for item in queenmoves:
            move_names.append(item[0])
        for item in queenmoves:
            move_str = item[0]
            start_pos = item[1]
            if move_names.count(move_str) == 1:
                possible_moves.append(move_str)
            else:
                dupes = []
                for o in queenmoves:
                    if o[0] == move_str:
                        dupes.append(o)
                r1_start = dupes[0][1]
                r2_start = dupes[1][1]
                if r1_start[0] != r2_start[0]:
                    newmove= "Q" +start_pos[0] + move_str[1:]
                    possible_moves.append(newmove)
                else:
                    newmove = "Q" + str(start_pos[1])+move_str[1:]
                    possible_moves.append(newmove)     
        
        computermove = possible_moves[random.randint(0,len(possible_moves)-1)]
        print(computermove)
    elif turn == "black":
        turn = "white"
        legalmove = True
        while legalmove:
            playermove = input("Enter your move: ")
            playermove = playermove.replace("x", "")
            playermove = playermove.replace("#", "")
            playermove = playermove.replace("+", "")
            if len(playermove) <= 5 and len(playermove) >= 2:
                hasright =True
                for i in playermove:
                    if i not in "KQRBNOabcdefghx12345678=+#-":
                        hasright = False
                if hasright:
                    legalmove = False
                else:
                    print("invalid move")
            else:
                print("invalid move")
        #here we go
        if len(playermove) == 2:
            if board[playermove[0],int(playermove[1])+1] == "pawn2":
                board[playermove[0],int(playermove[1])] = board[playermove[0],int(playermove[1])+1]
                board[playermove[0],int(playermove[1])+1] = "None"
            elif board[playermove[0],int(playermove[1])+2] == "pawn2":
                board[playermove[0],int(playermove[1])] = board[playermove[0],int(playermove[1])+2]
                board[playermove[0],int(playermove[1])+2] = "None"
        elif len(playermove) == 5 and playermove != "O-O-O":
            board[playermove[3],int(playermove[4])] = board[playermove[1],int(playermove[2])]
            board[playermove[1],int(playermove[2])] = "None"
        elif len(playermove) == 3:
            if playermove.lower() != playermove:


                if playermove[0] == "R":
                    rowpossitive = True
                    count = int(playermove[2])
                    if count != 8:
                        while rowpossitive:
                            count += 1
                            if count <= 8:
                                if board[playermove[1], count] != "rook2":
                                    if len(board[playermove[1], count]) == len((board[playermove[1], count]).replace("2", "")) and board[playermove[1], count] != "rook2":
                                        if len(board[playermove[1], count]) == len((board[playermove[1], count]).replace("1", "")):
                                            pass
                                        else:
                                            rowpossitive = False
                                    else:
                                        rowpossitive = False
                                else:
                                    board[playermove[1], int(playermove[2])] = board[playermove[1], count]
                                    board[playermove[1], count] = "None"
                            else:
                                rowpossitive = False   
                    rownegetive = True
                    count = int(playermove[2])
                    if count != 1:
                        while rownegetive:
                            count -= 1
                            if count >= 1:
                                if board[playermove[1], count] != "rook2":
                                    if len(board[playermove[1], count]) == len((board[playermove[1], count]).replace("2", "")) and board[playermove[1], count] != "rook2":
                                        if len(board[playermove[1], count]) == len((board[playermove[1], count]).replace("1", "")):
                                            pass
                                        else:
                                            rownegetive = False
                                    else:
                                        rownegetive = False
                                else:
                                    board[playermove[1], int(playermove[2])] = board[playermove[1], count]
                                    board[playermove[1], count] = "None"
                            else:
                                rownegetive = False  
                    columbpositive = True
                    count = letternums[playermove[1]]
                    if count != 8:
                        while columbpositive:
                            count += 1
                            if count <= 8:
                                if board[numsletter[count], int(playermove[2])] != "rook2":
                                    if len(board[numsletter[count], int(playermove[2])]) == len((board[numsletter[count], int(playermove[2])]).replace("2", "")) and board[numsletter[count], int(playermove[2])] != "rook2":
                                        if len(board[numsletter[count], int(playermove[2])]) == len((board[numsletter[count], int(playermove[2])]).replace("1", "")):
                                            pass
                                        else:
                                            columbpositive = False
                                    else:
                                        columbpositive = False
                                else:
                                    board[playermove[1], int(playermove[2])] = board[numsletter[count], int(playermove[2])]
                                    board[numsletter[count], int(playermove[2])] = "None"
                            else:
                                columbpositive = False  
                    columbnegetive = True
                    count = letternums[playermove[1]]
                    if count != 1:
                        while columbnegetive:
                            count -= 1
                            if count >= 1:
                                if board[numsletter[count], int(playermove[2])] != "rook2":
                                    if len(board[numsletter[count], int(playermove[2])]) == len((board[numsletter[count], int(playermove[2])]).replace("2", "")) and board[numsletter[count], int(playermove[2])] != "rook2":
                                        if len(board[numsletter[count], int(playermove[2])]) == len((board[numsletter[count], int(playermove[2])]).replace("1", "")):
                                            pass
                                        else:
                                            columbnegetive = False
                                    else:
                                        columbnegetive = False
                                else:
                                    board[playermove[1], int(playermove[2])] = board[numsletter[count], int(playermove[2])]
                                    board[numsletter[count], int(playermove[2])] = "None"
                            else:
                                columbnegetive = False  
                elif playermove[0] == "N":
                    if int(playermove[2]) < 7 and playermove[1] != "a": # wrong # wrong # wrong # wrong # wrong # wrong # wrong
                        if board[numsletter[letternums[playermove[1]]-1], int(playermove[2])+2] == "knight2":
                            board[playermove[1], int(playermove[2])] = board[numsletter[letternums[playermove[1]]-1], int(playermove[2])+2]
                            board[numsletter[letternums[playermove[1]]-1], int(playermove[2])+2] = "None"
                    elif int(playermove[2]) < 7 and playermove[1] != "h": # wrong # wrong # wrong # wrong # wrong # wrong # wrong # wrong
                        if board[numsletter[letternums[playermove[1]]+1], int(playermove[2])+2] == "knight2":
                            board[playermove[1], int(playermove[2])] = board[numsletter[letternums[playermove[1]]+1], int(playermove[2])+2]
                            board[numsletter[letternums[playermove[1]]+1], int(playermove[2])+2] = "None"
                    elif int(playermove[2]) != 5 and playermove[1] not in "ab":# wrong # wrong # wrong # wrong # wrong # wrong # wrong # wrong # wrong
                        if board[numsletter[letternums[playermove[1]]+2], int(playermove[2])+1] == "knight2":
                            board[playermove[1], int(playermove[2])] = board[numsletter[letternums[playermove[1]]+2], int(playermove[2])+1]
                            board[numsletter[letternums[playermove[1]]+2], int(playermove[2])+1] = "None"
                    elif int(playermove[2]) != 5 and playermove[1] not in "ab": # wrong # wrong # wrong # wrong # wrong # wrong # wrong (i think these might be wrong)
                        if board[numsletter[letternums[playermove[1]]+2], int(playermove[2])-1] == "knight2":
                            board[playermove[1], int(playermove[2])] = board[numsletter[letternums[playermove[1]]+2], int(playermove[2])-1]
                            board[numsletter[letternums[playermove[1]]+2], int(playermove[2])-1] = "None"
            
            elif "O" in playermove:
                pass
            else:
                board[playermove[1],int(playermove[2])] = board[playermove[0], int(playermove[2])+1]
                board[playermove[0], int(playermove[2])+1] = "None"
