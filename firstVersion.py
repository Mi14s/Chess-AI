#chess ai!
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
for square, piece in board.items():
    print(str(square)+str(piece))
print(board)
turn = "white"
letternums = {"a":1, "b":2, "c":3, "d":4, "e":5, "f":6, "g":7, "h":8}
numsletter = {1:"a", 2:"b", 3:"c", 4:"d", 5:"e", 6:"f", 7:"g", 8:"h"}
while True:
    if turn == "white":
        possible_moves = []
        rookmoves = []
        knightmoves = []
        bishopmoves = []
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
                            print(annotation)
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
                                print(annotation)
                                possible_moves.append(annotation)
                        # pawn taking :(
                        if square[0] != "h":
                            if len(board[(numsletter[letternums[square[0]] + 1], square[1] + 1)]) != len(board[(numsletter[letternums[square[0]] + 1], square[1] + 1)].replace("2", "")):
                                print(square[0]+"x"+numsletter[(letternums[square[0]])+1]+str(square[1]+1))       
                                possible_moves.append(square[0]+"x"+numsletter[(letternums[square[0]])+1]+str(square[1]+1))
                        if square[0] != "a":
                            if len(board[(numsletter[letternums[square[0]] - 1], square[1] + 1)]) != len(board[(numsletter[letternums[square[0]] - 1], square[1] + 1)].replace("2", "")):
                                print(square[0]+"x"+numsletter[(letternums[square[0]])-1]+str(square[1]+1))          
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
                                            print("R"+square[0]+ str(count))
                                        else:
                                            rookmoves.append(("R"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            print("R"+"x"+square[0]+ str(count))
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
                                            print("R"+square[0]+ str(count))
                                        else:
                                            rookmoves.append(("R"+"x"+square[0]+ str(count), [square[0], square[1]]))
                                            print("R"+"x"+square[0]+ str(count))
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
                                            print("R"+str(numsletter[count]) + str(square[1]))
                                        else:
                                            rookmoves.append(("R"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            print("R"+"x"+str(numsletter[count]) + str(square[1]))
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
                                            print("R"+str(numsletter[count]) + str(square[1]))
                                        else:
                                            rookmoves.append(("R"+"x"+str(numsletter[count]) + str(square[1]), [square[0], square[1]]))
                                            print("R"+"x"+str(numsletter[count]) + str(square[1]))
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
                                            bishopmoves.append(("B"+numsletter[row], col+ [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row], col+ [square[0], square[1]]))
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
                                if row <= 1 and col <= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row], col+ [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row], col+ [square[0], square[1]]))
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
                                if row <= 8 and col <= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row], col+ [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row], col+ [square[0], square[1]]))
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
                                if row <= 8 and col <= 1:
                                    if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("1", "")):
                                        if len(board[numsletter[row], col]) == len((board[numsletter[row], col]).replace("2", "")):
                                            bishopmoves.append(("B"+numsletter[row], col+ [square[0], square[1]]))
                                        else:
                                            bishopmoves.append(("Bx"+numsletter[row], col+ [square[0], square[1]]))
                                            upright = False
                                    else:
                                        upright = False
                                else:
                                    upright = False
                    
                    elif piece = "king1":
                        if square[0] not in "h" and square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]+1],square[1]+1]) == len(board[numsletter[letternums[square[0]]+1],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+1],square[1]+1]) == len(board[numsletter[letternums[square[0]]+1],square[1]+1].replace("1","")):
                                    possible_moves.append["K"+numsletter[letternums[square[0]]+1]+str(square[1]+1)]
                        if square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]+0],square[1]+1]) == len(board[numsletter[letternums[square[0]]+0],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+0],square[1]+1]) == len(board[numsletter[letternums[square[0]]+0],square[1]+1].replace("1","")):
                                    possible_moves.append["K"+numsletter[letternums[square[0]]+0]+str(square[1]+1)]
                        if square[0] not in "a" and square[1] != 8:
                            if len(board[numsletter[letternums[square[0]]-1],square[1]+1]) == len(board[numsletter[letternums[square[0]]-1],square[1]+1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]-1],square[1]+1]) == len(board[numsletter[letternums[square[0]]-1],square[1]+1].replace("1","")):
                                    possible_moves.append["K"+numsletter[letternums[square[0]]-1]+str(square[1]+1)]
                        if square[0] not in "h" and square[1] != 1:
                            if len(board[numsletter[letternums[square[0]]+1],square[1]-1]) == len(board[numsletter[letternums[square[0]]+1],square[1]-1].replace("1","")):
                                if len(board[numsletter[letternums[square[0]]+1],square[1]-1]) == len(board[numsletter[letternums[square[0]]+1],square[1]-1].replace("1","")):
                                    possible_moves.append["K"+numsletter[letternums[square[0]]+1]+str(square[1]-1)]
                        


        
        
        
        
        
        
        
        
        
        
        
        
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
                        
    elif turn == "black":
        turn = "white"
        break
print(possible_moves)
