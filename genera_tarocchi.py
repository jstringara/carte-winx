#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pillow",
#   "reportlab",
# ]
# ///
"""Generate a landscape A4 duplex-printable Winx tarot PDF from the source images."""

from __future__ import annotations

import re
import statistics
from pathlib import Path

from PIL import Image
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "output" / "tarocchi_winx_A4_landscape.pdf"
CARD_WIDTH_MM = 49.6
CARD_HEIGHT_MM = 74.4
CARDS_PER_ROW = 4
ROWS_PER_PAGE = 2
CARDS_PER_PAGE = CARDS_PER_ROW * ROWS_PER_PAGE
GAP_MM = 14.0
BLEED_MM = 2.0
CROP_OFFSET_MM = 1.5
CROP_LENGTH_MM = 5.0
EXPECTED_NUMBERS = set(range(22))
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MINOR_SUITS = ("bastoni", "coppe", "spade", "denari")
MINOR_CARD_ORDER = tuple(str(number) for number in range(1, 11)) + (
    "fante",
    "cavaliere",
    "regina",
    "re",
)
ROMAN_VALUES = {
    "0": 0,
    "I": 1,
    "II": 2,
    "III": 3,
    "IV": 4,
    "V": 5,
    "VI": 6,
    "VII": 7,
    "VIII": 8,
    "IX": 9,
    "X": 10,
    "XI": 11,
    "XII": 12,
    "XIII": 13,
    "XIV": 14,
    "XV": 15,
    "XVI": 16,
    "XVII": 17,
    "XVIII": 18,
    "XIX": 19,
    "XX": 20,
    "XXI": 21,
}
CARD_PREFIX = re.compile(r"^\s*(0|[ivxlcdm]+)(?=$|[\s_-])", re.IGNORECASE)


def is_temporary(path: Path) -> bool:
    name = path.name
    lower_name = name.casefold()
    return (
        name.startswith((".", "~", "$"))
        or lower_name.startswith("_tmp_")
        or lower_name.endswith(("~", ".tmp", ".temp"))
    )


def parse_card_number(path: Path) -> int | None:
    match = CARD_PREFIX.match(path.stem)
    if not match:
        return None
    return ROMAN_VALUES.get(match.group(1).upper())


def load_major_cards(folder: Path) -> list[Path]:
    images = [
        path for path in folder.iterdir()
        if path.is_file()
        and path.suffix.casefold() in SUPPORTED_EXTENSIONS
        and not is_temporary(path)
    ]
    by_number: dict[int, Path] = {}
    for image in images:
        number = parse_card_number(image)
        if number is None:
            continue
        if number in by_number:
            raise ValueError(f"Numero carta {number} duplicato: {by_number[number].name}, {image.name}")
        by_number[number] = image

    missing = sorted(EXPECTED_NUMBERS - by_number.keys())
    unexpected = sorted(by_number.keys() - EXPECTED_NUMBERS)
    if missing or unexpected or len(by_number) != 22:
        raise ValueError(f"Carte non valide in {folder}: mancanti={missing}, inattese={unexpected}")
    return [by_number[number] for number in range(22)]


def load_minor_cards(folder: Path, suit: str) -> list[Path]:
    expected_stems = [f"{suit}_{card}".casefold() for card in MINOR_CARD_ORDER]
    images = [
        path for path in folder.iterdir()
        if path.is_file()
        and path.suffix.casefold() in SUPPORTED_EXTENSIONS
        and not is_temporary(path)
    ]
    by_stem: dict[str, Path] = {}
    for image in images:
        stem = image.stem.casefold()
        if stem not in expected_stems:
            continue
        if stem in by_stem:
            raise ValueError(f"Carta {stem} duplicata: {by_stem[stem].name}, {image.name}")
        by_stem[stem] = image

    missing = [stem for stem in expected_stems if stem not in by_stem]
    if missing:
        raise ValueError(f"Carte mancanti in {folder}: {missing}")
    return [by_stem[stem] for stem in expected_stems]


def load_assets() -> tuple[list[Path], Path]:
    major_cards = load_major_cards(ROOT / "arcani_maggiori")
    minor_cards = [
        card
        for suit in MINOR_SUITS
        for card in load_minor_cards(ROOT / suit, suit)
    ]
    back_path = ROOT / "retro.jpeg"
    if not back_path.is_file():
        raise FileNotFoundError(f"File del retro non trovato: {back_path}")
    return major_cards + minor_cards, back_path


def crop_to_tarot_ratio(path: Path) -> Image.Image:
    """Center-crop to exactly 2:3, without rescaling or distorting the source."""
    with Image.open(path) as source:
        image = source.convert("RGB")
    width, height = image.size
    ratio_unit = min(width // 2, height // 3)
    if ratio_unit < 1:
        raise ValueError(f"Immagine troppo piccola per un ritaglio 2:3: {path}")
    crop_width, crop_height = 2 * ratio_unit, 3 * ratio_unit
    left = (width - crop_width) // 2
    top = (height - crop_height) // 2
    return image.crop((left, top, left + crop_width, top + crop_height))


def sample_edge_color(image: Image.Image) -> tuple[int, int, int]:
    width, height = image.size
    pixels = image.load()
    edge_pixels = (
        [pixels[x, 0] for x in range(width)]
        + [pixels[x, height - 1] for x in range(width)]
        + [pixels[0, y] for y in range(1, height - 1)]
        + [pixels[width - 1, y] for y in range(1, height - 1)]
    )
    return tuple(
        int(statistics.median(pixel[channel] for pixel in edge_pixels))
        for channel in range(3)
    )


def draw_crop_marks(pdf: canvas.Canvas, x: float, y: float, width: float, height: float) -> None:
    offset = CROP_OFFSET_MM * mm
    length = CROP_LENGTH_MM * mm
    pdf.saveState()
    pdf.setStrokeColorRGB(0.45, 0.45, 0.45)
    pdf.setLineWidth(0.3)
    for corner_x, direction_x in ((x, -1), (x + width, 1)):
        for corner_y, direction_y in ((y, -1), (y + height, 1)):
            mark_x = corner_x + direction_x * offset
            mark_y = corner_y + direction_y * offset
            pdf.line(mark_x, mark_y, mark_x + direction_x * length, mark_y)
            pdf.line(mark_x, mark_y, mark_x, mark_y + direction_y * length)
    pdf.restoreState()


def validate_pdf(path: Path, expected_pages: int, page_width: float, page_height: float) -> None:
    data = path.read_bytes()
    page_objects = re.findall(rb"/Type\s*/Page\b", data)
    media_boxes = re.findall(rb"/MediaBox\s*\[([^\]]+)\]", data)
    if len(page_objects) != expected_pages or len(media_boxes) != expected_pages:
        raise RuntimeError(
            f"Verifica PDF fallita: {len(page_objects)} pagine, {len(media_boxes)} MediaBox; "
            f"attese {expected_pages} pagine"
        )
    expected_box = (0.0, 0.0, page_width, page_height)
    for raw_box in media_boxes:
        values = tuple(float(value) for value in raw_box.split())
        if len(values) != 4 or any(abs(a - b) > 0.02 for a, b in zip(values, expected_box)):
            raise RuntimeError(f"Formato pagina non A4 rilevato: {values}")


def main() -> None:
    cards, back_path = load_assets()
    if len(cards) != 78:
        raise ValueError(f"Attese 78 carte, trovate {len(cards)}")
    back_image = crop_to_tarot_ratio(back_path)
    back_color = sample_edge_color(back_image)
    back_reader = ImageReader(back_image)
    card_readers = [ImageReader(crop_to_tarot_ratio(path)) for path in cards]

    page_width, page_height = landscape(A4)
    card_width = CARD_WIDTH_MM * mm
    card_height = CARD_HEIGHT_MM * mm
    gap = GAP_MM * mm
    bleed = BLEED_MM * mm
    start_x = (page_width - (CARDS_PER_ROW * card_width + (CARDS_PER_ROW - 1) * gap)) / 2
    start_y = (page_height - (ROWS_PER_PAGE * card_height + (ROWS_PER_PAGE - 1) * gap)) / 2

    # Include both the 2 mm bleed and the full crop-mark reach in the bounds check.
    outer_min_x = start_x - bleed - (CROP_OFFSET_MM + CROP_LENGTH_MM) * mm
    outer_min_y = start_y - bleed - (CROP_OFFSET_MM + CROP_LENGTH_MM) * mm
    outer_max_x = page_width - outer_min_x
    outer_max_y = page_height - outer_min_y
    assert outer_min_x >= 15 * mm and outer_min_y >= 15 * mm
    assert outer_max_x <= page_width - 15 * mm and outer_max_y <= page_height - 15 * mm

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(OUTPUT), pagesize=landscape(A4), pageCompression=1)
    pdf.setTitle("Tarocchi Winx - A4 orizzontale fronte/retro")
    pdf.setAuthor("Generato con genera_tarocchi.py")
    slot_positions = [
        (
            start_x + column * (card_width + gap),
            start_y + (ROWS_PER_PAGE - row - 1) * (card_height + gap),
        )
        for row in range(ROWS_PER_PAGE)
        for column in range(CARDS_PER_ROW)
    ]

    for first in range(0, len(card_readers), CARDS_PER_PAGE):
        batch = card_readers[first:first + CARDS_PER_PAGE]
        for slot, image_reader in enumerate(batch):
            x, y = slot_positions[slot]
            pdf.drawImage(image_reader, x, y, width=card_width, height=card_height, mask="auto")
            draw_crop_marks(pdf, x, y, card_width, card_height)
        pdf.showPage()

        # Reverse the row placement on the reverse side for landscape long-edge duplex.
        for slot in range(len(batch)):
            x, y = slot_positions[slot]
            back_y = page_height - y - card_height
            pdf.setFillColorRGB(*(channel / 255 for channel in back_color))
            pdf.rect(x - bleed, back_y - bleed, card_width + 2 * bleed, card_height + 2 * bleed,
                     stroke=0, fill=1)
            pdf.drawImage(back_reader, x, back_y, width=card_width, height=card_height, mask="auto")
            draw_crop_marks(pdf, x, back_y, card_width, card_height)
        pdf.showPage()

    pdf.save()
    expected_pages = ((len(cards) + CARDS_PER_PAGE - 1) // CARDS_PER_PAGE) * 2
    validate_pdf(OUTPUT, expected_pages, page_width, page_height)
    print("Ordine: Arcani Maggiori 0-XXI, poi bastoni, coppe, spade, denari")
    print(f"Carte: {len(cards)} (22 Arcani Maggiori + 56 Arcani Minori)")
    print(f"PDF: {OUTPUT}")
    print(f"Pagine verificate: {expected_pages}, formato A4 orizzontale (297 x 210 mm)")
    print(f"Colore bleed retro campionato: RGB{back_color}")


if __name__ == "__main__":
    main()