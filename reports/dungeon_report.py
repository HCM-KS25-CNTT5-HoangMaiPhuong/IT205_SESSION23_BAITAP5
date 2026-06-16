from datetime import datetime
from operator import itemgetter

from colorama import Fore
from colorama import Style


def get_status(hp):
    if hp <= 0:
        return "Đã gục ngã"

    if hp < 50:
        return "Nguy hiểm"

    if hp < 100:
        return "Ổn định"

    return "Sung sức"


def display_players(records):
    print(
        "\n--- DANH SÁCH NGƯỜI CHƠI ---"
    )

    if not records:
        print(
            "Hệ thống chưa có dữ liệu người chơi."
        )
        return

    for index, player in enumerate(
        records,
        start=1
    ):
        print(
            f"{index}. "
            f"Mã: {player['player_id']} | "
            f"Tên: {player['name']} | "
            f"HP: {player['hp']} | "
            f"Mana: {player['mana']} | "
            f"Gold: {player['gold']} | "
            f"Level: {player['level']} | "
            f"Trạng thái: "
            f"{get_status(player['hp'])}"
        )


def show_leaderboard(records):
    print(
        "\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---"
    )

    if not records:
        print(
            "Hệ thống chưa có dữ liệu người chơi."
        )
        return

    ranking = sorted(
        records,
        key=lambda player: (
            player["level"],
            player["gold"],
            player["hp"]
        ),
        reverse=True
    )

    for index, player in enumerate(
        ranking,
        start=1
    ):
        print(
            f"{index}. "
            f"{player['name']} | "
            f"Level: {player['level']} | "
            f"Gold: {player['gold']} | "
            f"HP: {player['hp']}"
        )


def export_player_report(records):
    current_time = datetime.now()

    with open(
        "dungeon_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            f"Report Time: "
            f"{current_time}\n"
        )

        file.write(
            f"Total Players: "
            f"{len(records)}\n"
        )

    print(
        Fore.GREEN +
        "Xuất báo cáo thành công!" +
        Style.RESET_ALL
    )