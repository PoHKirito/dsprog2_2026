"""個人課題2。起動: uv run --locked flet run lesson3/main.py"""

from datetime import datetime, timedelta, timezone

import flet as ft
import httpx


JMA = "https://www.jma.go.jp/bosai"
AREA_URL = f"{JMA}/common/const/area.json"
FORECAST_URL = f"{JMA}/forecast/data/forecast"
JST = timezone(timedelta(hours=9))
FETCH_ERRORS = (httpx.HTTPError, KeyError, TypeError, ValueError)


async def get_json(url):
    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()


def japan_time(value):
    return datetime.fromisoformat(value).astimezone(JST)


def forecast_cards(report):
    cards = []
    for series in report["timeSeries"]:
        for area in series["areas"]:
            if "weathers" not in area:
                continue
            days = [
                ft.ListTile(
                    title=ft.Text(f"{japan_time(date):%m月%d日}　{weather}"),
                    subtitle=ft.Text(f"風　{wind}") if wind else None,
                )
                for date, weather, wind in zip(
                    series["timeDefines"], area["weathers"], area["winds"], strict=True
                )
            ]
            if days:
                cards.append(ft.ExpansionTile(
                    title=ft.Text(area["area"]["name"], weight=ft.FontWeight.BOLD),
                    expanded=not cards,
                    controls=days,
                ))
    return cards


async def main(page: ft.Page):
    page.title = "気象庁 天気予報"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed="#176786")
    page.bgcolor = "#EDF5F8"
    page.padding = 24
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    region = ft.Dropdown(label="予報地域", disabled=True, expand=True)
    status = ft.Text()
    results = ft.Column(spacing=4)

    async def refresh(event=None):
        region.disabled = refresh_button.disabled = True
        status.value = "気象庁のデータを取得中…"
        results.controls.clear()
        page.update()

        try:
            if not region.options:
                offices = (await get_json(AREA_URL))["offices"]
                region.options = [
                    ft.DropdownOption(key=code, text=office["name"])
                    for code, office in offices.items()
                ]
                region.value = "130000" if "130000" in offices else next(iter(offices), None)
            if not region.value:
                status.value = "予報地域が見つかりませんでした。"
                return

            payload = await get_json(f"{FORECAST_URL}/{region.value}.json")
            if not payload:
                status.value = "この地域の予報はありません。"
                return
            report = payload[0]
            cards = forecast_cards(report)
            if cards:
                issued = japan_time(report["reportDatetime"])
                status.value = f'{report["publishingOffice"]}　{issued:%m月%d日 %H:%M} 発表（JST）'
                results.controls.extend(cards)
            else:
                status.value = "この地域の予報はありません。"
        except FETCH_ERRORS:
            status.value = "データを取得できませんでした。通信状況を確認し、再取得してください。"
        finally:
            region.disabled = not region.options
            refresh_button.disabled = False
            page.update()

    refresh_button = ft.Button("再取得", icon=ft.Icons.REFRESH, on_click=refresh)
    region.on_select = refresh
    page.add(ft.Container(
        width=760,
        padding=24,
        bgcolor="#FFFFFF",
        border_radius=16,
        content=ft.Column([
            ft.Text("気象庁 天気予報", size=30, weight=ft.FontWeight.BOLD, color="#103D54"),
            ft.Row([region, refresh_button]),
            status,
            results,
        ], spacing=16),
    ))
    await refresh()


if __name__ == "__main__":
    ft.run(main)
