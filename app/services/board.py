from app.core.config import PIECE_MAP

def build_board(boxes, model, img):

    board = [["." for _ in range(8)] for _ in range(8)]

    h, w = img.shape[:2]

    square_w = w / 8
    square_h = h / 8

    for box in boxes:

        cls_id = int(box.cls[0])
        conf = float(box.conf[0])

        cls_name = model.names[cls_id]

        if cls_name == "board":
            continue

        if conf < 0.2:
            continue

        piece = PIECE_MAP.get(cls_name)

        if piece is None:
            continue

        x1, y1, x2, y2 = box.xyxy[0]

        center_x = float((x1 + x2) / 2)
        center_y = float((y1 + y2) / 2)

        col = int(center_x / square_w)
        row = int(center_y / square_h)

        if 0 <= row < 8 and 0 <= col < 8:
            board[row][col] = piece

    return board