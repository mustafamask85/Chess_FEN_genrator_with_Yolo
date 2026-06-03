from fastapi import APIRouter, UploadFile, File, Form
import cv2
import numpy as np

from app.services.yolo import model, predict
from app.services.board import build_board
from app.services.fen import board_to_fen

router = APIRouter()

@router.post("/detect")
async def detect_board(
    image: UploadFile = File(...),
    playing_as_black: bool = Form(False)
):

    contents = await image.read()

    nparr = np.frombuffer(contents, np.uint8)

    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    img = cv2.resize(img, (800, 800))

    boxes = predict(img)

    board = build_board(boxes, model, img)

    if playing_as_black:
        board = board[::-1]
        board = [r[::-1] for r in board]

    fen = board_to_fen(board)

    return {
        # "fen": f"{fen} w KQkq - 0 1",
        "fen": f"{fen}"
        # "board": board
    }