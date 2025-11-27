"""Playful 3D chess prototype built with Ursina.

This prototype focuses on the whimsical presentation of the family-friendly chess
variant. Movement rules are intentionally loose to let you prototype pacing,
animations, and color treatments quickly.
"""

from ursina import (
    AmbientLight,
    DirectionalLight,
    Entity,
    Text,
    Ursina,
    Vec3,
    color,
    destroy,
    invoke,
)


BOARD_SIZE = 8
TILE_SIZE = 1


PIECE_DEFS = {
    "team_captain": {"label": "Team Captain", "color": color.azure},
    "lead_strategist": {"label": "Lead Strategist", "color": color.magenta},
    "hover_horse": {"label": "Hover-Horse GPU", "color": color.orange},
    "rocket_tower": {"label": "Rocket Tower", "color": color.yellow},
    "field_farmer": {"label": "Field Farmer", "color": color.lime},
    "pawn": {"label": "Pawn", "color": color.white},
}


class ChessTile(Entity):
    def __init__(self, board_pos: tuple[int, int], base_color, **kwargs):
        super().__init__(
            model="quad",
            scale=TILE_SIZE,
            collider="box",
            color=base_color,
            position=Vec3(board_pos[0] * TILE_SIZE, 0, board_pos[1] * TILE_SIZE),
            **kwargs,
        )
        self.board_pos = board_pos

    def on_mouse_enter(self):
        self.original_color = self.color
        self.color = self.color.tint(0.1)

    def on_mouse_exit(self):
        self.color = getattr(self, "original_color", self.color)

    def on_click(self):
        self.parent.move_selected_to(self.board_pos)


class ChessPiece(Entity):
    def __init__(self, board_pos: tuple[int, int], piece_type: str, team: str, **kwargs):
        theme = PIECE_DEFS[piece_type]
        super().__init__(
            model="cube",
            color=theme["color"],
            scale=Vec3(0.8, 0.4, 0.8),
            collider="box",
            position=Vec3(board_pos[0] * TILE_SIZE, 0.25, board_pos[1] * TILE_SIZE),
            **kwargs,
        )
        self.board_pos = board_pos
        self.piece_type = piece_type
        self.team = team
        self.label = theme["label"]

    def on_mouse_enter(self):
        self.original_color = self.color
        self.color = self.color.tint(0.2)

    def on_mouse_exit(self):
        self.color = getattr(self, "original_color", self.color)

    def on_click(self):
        self.parent.select_piece(self)


class ChessScene(Entity):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tiles: dict[tuple[int, int], ChessTile] = {}
        self.pieces: dict[tuple[int, int], ChessPiece] = {}
        self.selected_piece: ChessPiece | None = None
        self.status_text = Text("Click a piece to begin", position=(-0.5, 0.45))
        self._build_board()
        self._spawn_pieces()
        self._setup_lighting()

    def _setup_lighting(self):
        AmbientLight(color=color.rgba(160, 160, 160, 255))
        DirectionalLight(direction=Vec3(1, -1, 1), color=color.rgba(220, 220, 220, 255))

    def _build_board(self):
        for x in range(BOARD_SIZE):
            for z in range(BOARD_SIZE):
                base_color = color.rgb(240, 245, 255) if (x + z) % 2 == 0 else color.rgb(210, 225, 240)
                tile = ChessTile((x, z), base_color=base_color, parent=self)
                self.tiles[(x, z)] = tile

    def _spawn_pieces(self):
        # Front row of pawns for both teams.
        for col in range(BOARD_SIZE):
            self._create_piece((col, 1), "pawn", team="Blue")
            self._create_piece((col, BOARD_SIZE - 2), "pawn", team="Gold")

        # Back rows with themed roles.
        themed_order = [
            "rocket_tower",
            "hover_horse",
            "field_farmer",
            "lead_strategist",
            "team_captain",
            "field_farmer",
            "hover_horse",
            "rocket_tower",
        ]
        for col, role in enumerate(themed_order):
            self._create_piece((col, 0), role, team="Blue")
            self._create_piece((col, BOARD_SIZE - 1), role, team="Gold")

    def _create_piece(self, board_pos: tuple[int, int], piece_type: str, team: str):
        piece = ChessPiece(board_pos=board_pos, piece_type=piece_type, team=team, parent=self)
        self.pieces[board_pos] = piece

    def select_piece(self, piece: ChessPiece):
        if self.selected_piece:
            self.selected_piece.scale_y = 0.4
        self.selected_piece = piece
        piece.scale_y = 0.55
        self.status_text.text = f"Selected {piece.label} ({piece.team}). Choose a tile to move."

    def move_selected_to(self, target_pos: tuple[int, int]):
        if not self.selected_piece:
            return

        occupant = self.pieces.get(target_pos)
        if occupant and occupant.team == self.selected_piece.team:
            self.status_text.text = "That tile holds a teammate. Pick another tile."
            return

        start_pos = self.selected_piece.board_pos
        self.pieces.pop(start_pos)

        if occupant:
            self._capture_piece(occupant)

        self.selected_piece.board_pos = target_pos
        self.selected_piece.animate_position(
            Vec3(target_pos[0] * TILE_SIZE, 0.25, target_pos[1] * TILE_SIZE),
            duration=0.15,
        )
        self.pieces[target_pos] = self.selected_piece
        self.status_text.text = f"{self.selected_piece.label} tagged a tile!"

    def _capture_piece(self, occupant: ChessPiece):
        occupant.animate_color(color.clear, duration=0.2)
        self._show_tag_text(occupant.position + Vec3(0, 0.5, 0), f"Tagged {occupant.label}!")
        invoke(destroy, occupant, delay=0.25)

    def _show_tag_text(self, position: Vec3, message: str):
        text = Text(message, world_parent=self, position=position, color=color.white, scale=1.5, billboard=True)
        text.animate_position(position + Vec3(0, 0.5, 0), duration=0.4)
        invoke(destroy, text, delay=0.6)


def main():
    app = Ursina(borderless=False)
    scene = ChessScene()
    camera.position = Vec3(3.5, 8, -6)
    camera.look_at(Vec3(3.5, 0, 3.5))
    app.run()


if __name__ == "__main__":
    main()
