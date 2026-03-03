#Mostly written on 17.Jan.2025.
# no performance considerations were accounted for in this proof of concept program 

#play around for compatibility on different systems and operating systems (3.Mar.2026.)
smaller = 2
#rawBitsWidth = 96
rawBitsWidth = 48
#chessSquareFontSize = 30
chessSquareFontSize = 20
chessPieceSelectorFontSize=15

from tkinter import *

colors = ["red", "green", "blue", "cyan", "magenta", "yellow", "lime", "purple", "brown", "deep pink", "gold"]

class Bit:
  def __init__(self, parentArray, newState = False):
    self.state = newState #in theory a private variable
    self.linkedWidgets = [parentArray] #every object MUST have .update() method
    self.color = "black"
    self.activeState = NORMAL
    self.hovering = False

  def __repr__(self):
    if self.state:
      return "1"
    else:
      return "0"

  def flip(self):
    self.state = not self.state
    self.requestUpdate()
  
  def get(self, color = None, colorIndex = None):
    self.requestUpdate()
    return self.state
    
  def set(self, newState, color = None, colorIndex = None):
    self.state = newState
    self.requestUpdate()

  def linkWidget(self, widget):
    self.linkedWidgets.append(widget)

  def requestUpdate(self):
    for i in range(len(self.linkedWidgets)):
      self.linkedWidgets[i].update()

  def setActiveState(self, newState):
    self.activeState = newState
    self.requestUpdate()

  def hoverEnter(self):
    self.hovering = True
    self.requestUpdate()

  def hoverLeave(self):
    self.hovering = False
    self.requestUpdate()

  def getHoveringState(self):
    return self.hovering

class BitArray:
  def __init__(self, size):
    self.size = size
    self.bits = [Bit(parentArray = self) for i in range(size)]
    self.linkedWidgets = []

  def __repr__(self):
    outString = ""
    for i in range(self.size):
      outString += f"{self.bits[i]}"
    return outString

  def flip(self, position):
    self.bits[position].flip()

  def get(self, position):
    return self.bits[position].get()

  def set(self, position, newState):
    self.bits[position].set(newState)

  def setList(self, position, newStatesList):
    for i in range(len(newStatesList)):
      self.bits[position + i].set(newStatesList[i])

  def getList(self, position, getSize):
    outList = []
    for i in range(getSize):
      outList.append(self.get(position + i))
    return outList

  def linkWidget(self, widget):
    self.linkedWidgets.append(widget)
  
  def update(self):
    for i in range(len(self.linkedWidgets)):
      self.linkedWidgets[i].update()

  def loadFromString(self, bitString):
    for i in range(self.size):
      self.set(i, bitString[i] == "1")

  def setActiveState(self, position, newState):
    self.bits[position].setActiveState(newState)

class BitButton:
  def __init__(self, parentFrame, linkedBit, width = 5//smaller, height = 3//smaller):
    self.bit = linkedBit
    self.color = self.bit.color
    self.frame = Frame(parentFrame, bg = self.color, padx = 1, pady = 1)
    self.buttonText = StringVar()
    self.buttonText.set(f"{self.bit}")
    self.button = Button(self.frame,
                         textvariable = self.buttonText,
                         width = width,
                         height = height,
                         bg = "black",
                         fg = "white",
                         command = self.bit.flip)
    self.button.bind("<Enter>", self.hoverEnter)
    self.button.bind("<Leave>", self.hoverLeave)
    self.button.grid(row = 1, column = 1)
    self.bit.linkWidget(self)

  def update(self):
    self.buttonText.set(f"{self.bit}")
    if self.bit.state:
      self.button.config(bg = "white", fg = "black")
    else:
      self.button.config(bg = "black", fg = "white")

    if self.bit.getHoveringState():
      self.frame.config(bg = "aqua")
    else:
      self.frame.config(bg = "black")

    self.button["state"] = self.bit.activeState

  def hoverEnter(self, event = None):
    self.bit.hoverEnter()

  def hoverLeave(self, event = None):
    self.bit.hoverLeave()

class ChessPieceBitEditor:
  def __init__(self, parentFrame, firstBit, secondBit, thirdBit, fourthBit):
    self.frame = Frame(parentFrame, padx = 5, pady = 5)
    self.buttons = [BitButton(self.frame, firstBit, width = 2//smaller, height = 2//smaller),
                    BitButton(self.frame, secondBit, width = 2//smaller, height = 2//smaller),
                    BitButton(self.frame, thirdBit, width = 2//smaller, height = 2//smaller),
                    BitButton(self.frame, fourthBit, width = 2//smaller, height = 2//smaller)]
    for i in range(len(self.buttons)):
      self.buttons[i].frame.grid(row = 1, column = i + 1)
    
pieceToIcon = {".": " ",
               "K": "♔",
               "S": "♔",
               "Q": "♕",
               "R": "♖",
               "B": "♗",
               "N": "♘",
               "P": "♙",
               "E": "♙",
               "k": "♚",
               "s": "♚",
               "q": "♛",
               "r": "♜",
               "b": "♝",
               "n": "♞",
               "p": "♟",
               "e": "♟",
               }

class ChessSquare:
  def __init__(self, parentBoard, x, y):
    self.parentBoard = parentBoard
    self.state = StringVar()
    self.displayState = StringVar()
    self.state.set(".")
    self.x = x
    self.y = y
    if ((x + y) % 2) == 0:
      bgColor =  "#b58863"
    else:
      bgColor =  "#f0d9b5"
    self.frame = Frame(self.parentBoard.frame, width = 40, height = 40)
    self.button = Button(self.frame,
                         textvariable = self.displayState,
                         command = self.click,
                         bg = bgColor,
                         width = 3,
                         height = 1,
                         #font = ("Consolas", 20, "bold"))
                         #font = ("Consolas", 30, "bold"))
                         font = ("Consolas", chessSquareFontSize, "bold"))
    self.button.grid(row = 1, column = 1, rowspan = 3, columnspan = 3)
    #self.positionLabel = Label(self.frame, text = f"{x + 0}, {y + 0}")
    self.positionLabel = Label(self.frame, text = f"{chr(ord('a') + x)}{y + 1}", bg = bgColor)
    self.positionLabel.grid(row = 3, column = 3)

    self.realStateLabel = Label(self.frame, textvariable = self.state, bg = bgColor)
    self.realStateLabel.grid(row = 1, column = 3)

  def __repr__(self):
    return self.state.get()

  def set(self, newState):
    self.state.set(newState)
    self.updateDisplayState()

  def click(self):  
    if self.state.get() == ".":
      self.set(self.parentBoard.placing)
    else:
      self.set(".")
    self.parentBoard.serialize()

  def updateDisplayState(self):
    currentPiece = self.state.get()

    if self.x == 0 and self.y == 0 and currentPiece == "P":
      currentPiece = "R"
    if self.x == 7 and self.y == 0 and currentPiece == "P":
      currentPiece = "R"
    if self.x == 0 and self.y == 7 and currentPiece == "p":
      currentPiece = "r"
    if self.x == 7 and self.y == 7 and currentPiece == "p":
      currentPiece = "r"
    
    self.displayState.set(pieceToIcon[currentPiece])

pieces = "KSQRBNPE"

class ChessPieceSelector:
  def __init__(self, parentBoard, piece, color):
    self.parentBoard = parentBoard
    self.piece = piece
    self.frame = Frame(self.parentBoard.frameSidebar)
    self.button = Button(self.frame,
                         text = self.piece,
                         command = self.click,
                         #font = ("Consolas", 15),
                         font = ("Consolas", chessPieceSelectorFontSize),
                         bg = "gray",
                         fg = color)
    self.button.grid(row = 1, column = 1)

  def click(self):
    self.parentBoard.placing = self.piece
    self.parentBoard.extra.update()

class ChessExtra:
  def __init__(self, parentBoard):
    self.parentBoard = parentBoard
    #self.parentBoard.bitArray
    self.onMove = "white"

    self.whiteCanCastleQueenside = False
    self.whiteCanCastleKingside = False
    self.blackCanCastleQueenside = False
    self.blackCanCastleKingside = False

    self.enPassantColumn = -1 #0-7: possible in that row; -1: not possible

    self.text = StringVar()
    self.label = Label(self.parentBoard.extraFrame, textvariable = self.text)
    self.label.grid(row = 1, column = 1)

    self.update()

  def __repr__(self):
    return f"""\
onMove: {self.onMove}
whiteCanCastleQueenside: {self.whiteCanCastleQueenside}
whiteCanCastleKingside: {self.whiteCanCastleKingside}
blackCanCastleQueenside: {self.blackCanCastleQueenside}
blackCanCastleKingside: {self.blackCanCastleKingside}
enPassantColumn: {chr(ord('a') + self.enPassantColumn)}"""

  def update(self):
    self.text.set(f"{self}")

  def reset(self):
    self.onMove = "white"
    self.whiteCanCastleQueenside = False
    self.whiteCanCastleKingside = False
    self.blackCanCastleQueenside = False
    self.blackCanCastleKingside = False
    self.enPassantColumn = -1
    self.update()

##bitsToPiece = {"000": "K",
##               "001": "S",
##               "010": "Q",
##               "011": "R",
##               "100": "B",
##               "101": "N",
##               "110": "P",
##               "111": "E"}
bitsToPiece = {"[False, False, False]": "K", #dumb, make into function instead
               "[False, False, True]": "S",
               "[False, True, False]": "Q",
               "[False, True, True]": "R",
               "[True, False, False]": "B",
               "[True, False, True]": "N",
               "[True, True, False]": "P",
               "[True, True, True]": "E"}
pieceToBits = {"K": [False, False, False],
               "S": [False, False,  True],
               "Q": [False,  True, False],
               "R": [False,  True,  True],
               "B": [ True, False, False],
               "N": [ True, False,  True],
               "P": [ True,  True, False],
               "E": [ True,  True,  True]}

##class ChessMoveInput:
##  def __init__(self, parentBoard):
##    self.frame = Frame(parentBoard.frame)
##    self.entry = Text(self.frame, height = 1)
##    self.entry.grid(row = 1, column = 1)
##    self.entry.bind("<Enter>", self.print)
##
##  def print(self, event = None):
##    print(self.entry.get("1.0", "end-1c"))

class ChessBoard:
  def __init__(self, parentFrame, bitArray):
    self.frame = Frame(parentFrame)

    self.bitArray = bitArray
    self.bitArray.linkWidget(self)
    self.allowUpdates = True

    self.spaces = [[ChessSquare(self, x = xi, y = yi) for xi in range(8)] for yi in range(8)]
    for xi in range(8):
      for yi in range(8):
        self.spaces[xi][yi].frame.grid(row = 8 - xi, column = yi + 1)

    self.frameSidebar = Frame(self.frame)
    self.placing = "P"
    self.pieceSelectorList = []
    for piece in range(8):
      self.pieceSelectorList.append(ChessPieceSelector(self, pieces[piece], "white"))
      self.pieceSelectorList[-1].frame.grid(row = piece + 1, column = 1)
      self.pieceSelectorList.append(ChessPieceSelector(self, pieces[piece].lower(), "black"))
      self.pieceSelectorList[-1].frame.grid(row = piece + 1, column = 0)
    
    self.frameSidebar.grid(row = 1, column = 0, rowspan = 8)

    self.extraFrame = Frame(self.frame)
    self.extra = ChessExtra(self)
    self.extraFrame.grid(row = 1, column = 9, rowspan = 8)

##    self.moveInput = ChessMoveInput(self)
##    self.moveInput.frame.grid(row = 9, column = 1, columnspan = 8)

  def __repr__(self):
    outString = ""
    for xi in range(8):
      for yi in range(8):
        outString += f"{self.spaces[xi][yi]}"
      outString += "\n"
    return outString

  ##  000 King
  ##  001 king Special
  ##  010 Queen
  ##  011 Rook
  ##  100 Bishop
  ##  101 kNight
  ##  110 Pawn
  ##  111 pawn En passant
  ##  +
  ##  1   white
  ##  0   black
  def serialize(self):
    self.allowUpdates = False
    pieceIndex = 0
    kingIndex = 1
    self.extra.reset()
    for xi in range(8):
      for yi in range(8):
        currentPiece = f"{self.spaces[xi][yi]}"
        if currentPiece != ".":
          self.bitArray.setActiveState(64 + pieceIndex * 4 + 0, NORMAL)
          self.bitArray.setActiveState(64 + pieceIndex * 4 + 1, NORMAL)
          self.bitArray.setActiveState(64 + pieceIndex * 4 + 2, NORMAL)

          self.bitArray.setActiveState(64 + pieceIndex * 4 + 3, NORMAL)
          
          self.bitArray.set(xi * 8 + yi, True) #, colorIndex = pieceIndex

          #extra hook
          if currentPiece in "KSks":
            if kingIndex == 1:
              if currentPiece in "Ss":
                self.extra.onMove = "black"
              else:
                self.extra.onMove = "white"
            kingIndex += 1
          if xi == 0 and yi == 0 and currentPiece == "P":
            self.extra.whiteCanCastleQueenside = True
          if xi == 7 and yi == 0 and currentPiece == "P":
            self.extra.whiteCanCastleKingside = True
          if xi == 0 and yi == 7 and currentPiece == "p":
            self.extra.blackCanCastleQueenside = True
          if xi == 7 and yi == 7 and currentPiece == "p":
            self.extra.blackCanCastleKingside = True
          if (currentPiece in "E" and self.extra.onMove == "black") or (
              currentPiece in "e" and self.extra.onMove == "white"):
            self.extra.enPassantColumn = yi

          pieceBits = []
          for i in pieceToBits[currentPiece.upper()]: #DEEP COPY
            pieceBits.append(i)
          pieceBits.append(currentPiece in "ksqrbnpe")

          self.bitArray.setList(64 + pieceIndex * 4, pieceBits) #, colorIndex = pieceIndex
          
##          self.bitArray.set(64 + pieceIndex * 4 + 0, currentPiece in "BNPEbnpe")
##          self.bitArray.set(64 + pieceIndex * 4 + 1, currentPiece in "QRPEqrpe")
##          self.bitArray.set(64 + pieceIndex * 4 + 2, currentPiece in "SRNEsrne")
##          self.bitArray.set(64 + pieceIndex * 4 + 3, currentPiece in "ksqrbnpe")
          pieceIndex += 1
        else:
          self.bitArray.set(xi * 8 + yi, False) #, color = "black"
    for i in range(64 + pieceIndex * 4, self.bitArray.size):
      self.bitArray.set(i, False) #, color = "black"
      self.bitArray.setActiveState(i, DISABLED)
    self.allowUpdates = True
    self.extra.update()

  def deserialize(self):
    self.allowUpdates = False
    pieceIndex = 0
    kingIndex = 1
    self.extra.reset()
    bitString = f"{self.bitArray}" #don't string- > loses colour
    for i in range(64):
      xi = i // 8
      yi = i % 8
      
      currentPiece = "."

      #if bitString[i] == "1":
      if self.bitArray.get(i):
        #currentPiece = bitsToPiece[bitString[64 + pieceIndex * 4 : 64 + pieceIndex * 4 + 3]]
        self.bitArray.setActiveState(64 + pieceIndex * 4 + 0, NORMAL)
        self.bitArray.setActiveState(64 + pieceIndex * 4 + 1, NORMAL)
        self.bitArray.setActiveState(64 + pieceIndex * 4 + 2, NORMAL)

        self.bitArray.setActiveState(64 + pieceIndex * 4 + 3, NORMAL)
        
        pieceBits = self.bitArray.getList(64 + pieceIndex * 4, 3) #, colorIndex = pieceIndex
        
        currentPiece = bitsToPiece[f"{pieceBits}"] #ad. "dumb"
        if self.bitArray.get(64 + pieceIndex * 4 + 3): #, colorIndex = pieceIndex
          currentPiece = currentPiece.lower()
        pieceIndex += 1

        self.bitArray.get(i) #override bitmask bit color #, colorIndex = pieceIndex

        #extra hook
        if currentPiece in "KSks":
          if kingIndex == 1:
            if currentPiece in "Ss":
              self.extra.onMove = "black"
            else:
              self.extra.onMove = "white"
          kingIndex += 1
        if xi == 0 and yi == 0 and currentPiece == "P":
          self.extra.whiteCanCastleQueenside = True
        if xi == 0 and yi == 7 and currentPiece == "P":
          self.extra.whiteCanCastleKingside = True
        if xi == 7 and yi == 0 and currentPiece == "p":
          self.extra.blackCanCastleQueenside = True
        if xi == 7 and yi == 7 and currentPiece == "p":
          self.extra.blackCanCastleKingside = True
        if (currentPiece in "E" and self.extra.onMove == "black") or (
            currentPiece in "e" and self.extra.onMove == "white"):
          self.extra.enPassantColumn = yi
      else:
        currentPiece = "."

      self.spaces[xi][yi].set(currentPiece)
    for i in range(64 + pieceIndex * 4, self.bitArray.size):
      self.bitArray.set(i, False) #, color = "black"
      self.bitArray.setActiveState(i, DISABLED)
    self.allowUpdates = True
    self.extra.update()

  def update(self):
    if self.allowUpdates:
      self.deserialize()
      self.extra.update()

class BitStringEntry:
  def __init__(self, parentFrame, linkedBitArray):
    self.text = StringVar()
    self.entry = Entry(parentFrame, textvariable = self.text)
    self.linkedBitArray = linkedBitArray
    self.linkedBitArray.linkWidget(self)

    self.entry.bind("<Return>", self.loadString)
    self.entry.grid(row = 1, column = 2)

    self.status = StringVar()
    self.statusLabel = Label(parentFrame, textvariable = self.status)
    self.statusLabel.grid(row = 1, column = 1)

    self.loadButton = Button(parentFrame, text = "LOAD", command = self.loadString)
    self.loadButton.grid(row = 1, column = 3)

    self.allowUpdates = True

  def update(self):
    if self.allowUpdates:
      self.text.set(f"{self.linkedBitArray}")

  def loadString(self, event = None):
    self.allowUpdates = False
    self.status.set("Loading...")
    self.linkedBitArray.loadFromString(self.text.get())
    self.status.set("")
    self.allowUpdates = True

def main():
  mainWindow = Tk()
  bits = BitArray(192)
  mainWindow.title(f"{bits.size}")
  
  #rawBitsWidth = 96
  #rawBitsWidth = 48
  rawBitsFrame = Frame(mainWindow)
  rawBitsButtons = []
  for i in range(bits.size):
    rawBitsButtons.append(BitButton(rawBitsFrame, bits.bits[i], width = 1, height = 1))
    rawBitsButtons[-1].frame.grid(row = i // rawBitsWidth, column = i % rawBitsWidth)
  rawBitsFrame.grid(row = 0, column = 1, columnspan = 3)

  actionsFrame = Frame(mainWindow)
  ######actionButtons.append(Button(actionButtonsFrame, text = "COPY", command = bits.copyToClipboard))
  ###actionButtons[-1].grid(row = 1, column = 1)
  bitStringEntry = BitStringEntry(actionsFrame, bits)
  actionsFrame.grid(row = 1, column = 1, columnspan = 3)

  cb = ChessBoard(mainWindow, bits)
  cb.frame.grid(row = 2, column = 1)

  bitmaskFrame = Frame(mainWindow)
  bitmaskButtons = []
  for xi in range(8):
    for yi in range(8):
      bitmaskButtons.append(BitButton(bitmaskFrame, bits.bits[xi * 8 + yi]))
      bitmaskButtons[-1].frame.grid(row = xi, column = yi)
  bitmaskFrame.grid(row = 2, column = 2)

  pieceBitEditorFrame = Frame(mainWindow)
  cpbes = []
  for i in range(32):
    cpbes.append(ChessPieceBitEditor(pieceBitEditorFrame, bits.bits[64 + i * 4], bits.bits[64 + i * 4 + 1], bits.bits[64 + i * 4 + 2], bits.bits[64 + i * 4 + 3]))
    cpbes[-1].frame.grid(row = i // 4, column = i % 4)
  pieceBitEditorFrame.grid(row = 2, column = 3)

  bits.loadFromString("111111111111111100000000000000000000000000000000111111111111111111001010100001000000100010101100110011001100110011001100110011001101110111011101110111011101110111011011100101010001100110111101")
  
  mainWindow.mainloop()
  print(bits)
  print(cb)
  print(cb.extra)

main()
