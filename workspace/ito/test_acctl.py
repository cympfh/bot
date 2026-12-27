#!/usr/bin/env python3
"""acctl.py の冬ルールと暖房クールダウン判定テスト。実行: venv/bin/python test_acctl.py"""
from datetime import datetime, timedelta

from acctl import C26F2, FAN2, HEAT22, HEAT25, HEAT26, HEAT27F3, OFF, apply_heat_cooldown, decide


def row(t, current, state="COLD", target="", action="SKIP", result="", rule="冬標準"):
    return {
        "time": t.isoformat(timespec="seconds"),
        "rule": rule,
        "temp": "",
        "hum": "",
        "state": state,
        "target": target or current,
        "current": current,
        "action": action,
        "reason": "",
        "result": result,
    }


def plan(rule, T, H, t, rows, current):
    S, body = decide(rule, T, H, t)
    return apply_heat_cooldown(rows, t, current, S, body)


def test_winter_decide():
    day = datetime(2026, 12, 5, 15, 0, 0)
    night = datetime(2026, 12, 5, 2, 0, 0)
    H = 47.0

    # 新しい冬ゆるめ: 22℃未満で暖房22℃、22.0〜24.0は前回維持（夜間はオフ）、>24.0オフ、>28.0冷房
    rule = "冬ゆるめ"
    S, body = decide(rule, 21.9, H, day)
    assert S == "COLD" and body == HEAT22, (S, body)
    for T in (22.0, 23.0, 24.0):
        S, body = decide(rule, T, H, day)
        assert S == "HOLD" and body is None, (T, S, body)
        S, body = decide(rule, T, H, night)
        assert S == "OFF" and body == OFF, (T, S, body)
    S, body = decide(rule, 24.1, H, day)
    assert S == "OFF" and body == OFF, (S, body)
    S, body = decide(rule, 28.1, H, day)
    assert S == "COOL2" and body == C26F2, (S, body)

    # 冬標準は旧冬ゆるめ。24.0〜25.0 は送風（夜間も可）
    rule = "冬標準"
    S, body = decide(rule, 23.9, H, day)
    assert S == "COLD" and body == HEAT25, (S, body)
    S, body = decide(rule, 23.9, H, night)
    assert S == "OFF" and body == OFF, (S, body)
    S, body = decide(rule, 24.0, H, day)
    assert S == "FAN" and body == FAN2, (S, body)
    S, body = decide(rule, 24.9, H, day)
    assert S == "FAN" and body == FAN2, (S, body)
    S, body = decide(rule, 24.4, H, night)
    assert S == "FAN" and body == FAN2, (S, body)
    S, body = decide(rule, 25.0, H, day)
    assert S == "HOLD" and body is None, (S, body)


def test_heat_cooldown():
    t = datetime(2026, 11, 25, 15, 0, 0)
    # 旧冬ゆるめと同じ帯を使う冬標準。22℃は暖房、24.4℃は送風、25.2℃は前回維持
    rule = "冬標準"
    heat, off, fan = "heat/25/2", "off", "fan/2"

    # 1. 59分暖房 → 通常どおり暖房
    start59 = t - timedelta(minutes=59)
    rows59 = [
        row(start59 - timedelta(minutes=5), off, "OFF"),
        row(start59, off, "COLD", heat, "POST", "success"),
        row(t - timedelta(minutes=30), heat, "COLD"),
        row(t - timedelta(minutes=5), heat, "COLD"),
    ]
    S, body = plan(rule, 22.0, 47.0, t, rows59, heat)
    assert S == "COLD" and body == HEAT25, (S, body)

    # 2. 61分暖房 → COOLDOWN でオフ（HOLD 帯の温度でも優先）
    start61 = t - timedelta(minutes=61)
    rows61 = [
        row(start61 - timedelta(minutes=5), off, "OFF"),
        row(start61, off, "COLD", heat, "POST", "success"),
        row(t - timedelta(minutes=30), heat, "COLD"),
        row(t - timedelta(minutes=5), heat, "COLD"),
    ]
    S, body = plan(rule, 25.2, 47.0, t, rows61, heat)
    assert S == "COOLDOWN" and body == OFF, (S, body)

    # ログ欠落があっても、開始時刻から60分以上なら連続とみなす
    rows_gap = [
        row(t - timedelta(minutes=70), off, "COLD", heat, "POST", "success"),
        row(t - timedelta(minutes=5), heat, "COLD"),
    ]
    S, body = plan(rule, 22.0, 47.0, t, rows_gap, heat)
    assert S == "COOLDOWN" and body == OFF, (S, body)

    # 3. 強制オフから5分後は、寒くても COOLDOWN のまま
    rows_cd5 = rows61 + [
        row(t - timedelta(minutes=5), heat, "COOLDOWN", off, "POST", "success"),
    ]
    S, body = plan(rule, 22.0, 47.0, t, rows_cd5, off)
    assert S == "COOLDOWN" and body == OFF, (S, body)

    # 4. 強制オフから11分後は通常ルールに戻り、寒ければ暖房
    rows_cd11 = rows61 + [
        row(t - timedelta(minutes=11), heat, "COOLDOWN", off, "POST", "success"),
        row(t - timedelta(minutes=6), off, "COOLDOWN", off, "SKIP", ""),
    ]
    S, body = plan(rule, 22.0, 47.0, t, rows_cd11, off)
    assert S == "COLD" and body == HEAT25, (S, body)

    # 5. 暖房していない（送風の連続）→ 通常どおり送風
    rows_fan = [
        row(t - timedelta(minutes=70), off, "FAN", fan, "POST", "success"),
        row(t - timedelta(minutes=5), fan, "FAN"),
    ]
    S, body = plan(rule, 24.4, 47.0, t, rows_fan, fan)
    assert S == "FAN" and body == FAN2, (S, body)

    # 暖房が途中で切れていれば、新しい短い連続はクールダウンしない
    rows_break = [
        row(t - timedelta(minutes=90), off, "COLD", heat, "POST", "success"),
        row(t - timedelta(minutes=40), heat, "FAN", fan, "POST", "success"),
        row(t - timedelta(minutes=20), fan, "COLD", heat, "POST", "success"),
        row(t - timedelta(minutes=5), heat, "COLD"),
    ]
    S, body = plan(rule, 22.0, 47.0, t, rows_break, heat)
    assert S == "COLD" and body == HEAT25, (S, body)


def test_winter_strict_decide():
    day = datetime(2026, 12, 27, 15, 0, 0)
    night = datetime(2026, 12, 27, 2, 0, 0)
    H = 47.0
    rule = "冬厳しめ"

    # 23.5℃未満は強い暖房 27℃ 風3（COLD2）
    for T in (22.8, 23.4):
        S, body = decide(rule, T, H, day)
        assert S == "COLD2" and body == HEAT27F3, (T, S, body)
    # 23.5〜25.0℃未満は 26℃ 風2（COLD）
    for T in (23.5, 24.9):
        S, body = decide(rule, T, H, day)
        assert S == "COLD" and body == HEAT26, (T, S, body)
    # 25.0〜26.0℃は前回維持、夜間はオフ
    for T in (25.0, 25.5, 26.0):
        S, body = decide(rule, T, H, day)
        assert S == "HOLD" and body is None, (T, S, body)
        S, body = decide(rule, T, H, night)
        assert S == "OFF" and body == OFF, (T, S, body)
    # 夜間は暖房帯もオフ
    for T in (23.4, 24.0):
        S, body = decide(rule, T, H, night)
        assert S == "OFF" and body == OFF, (T, S, body)
    S, body = decide(rule, 26.1, H, day)
    assert S == "OFF" and body == OFF, (S, body)
    S, body = decide(rule, 27.6, H, day)
    assert S == "OFF" and body == OFF, (S, body)
    S, body = decide(rule, 28.0, H, day)
    assert S == "OFF" and body == OFF, (S, body)
    S, body = decide(rule, 28.1, H, day)
    assert S == "COOL2" and body == C26F2, (S, body)
    # 湿度 > 60 は除湿が優先
    S, body = decide(rule, 23.0, 61.0, day)
    assert S == "HUMID", (S, body)


def test_winter_strict_heat_streak():
    t = datetime(2026, 12, 27, 15, 0, 0)
    rule = "冬厳しめ"
    strong, steady, off = "heat/27/3", "heat/26/2", "off"
    # 27℃ 風3 で始まり、途中で 26℃ 風2 に切り替わっても連続暖房として数える
    start = t - timedelta(minutes=61)
    rows = [
        row(start - timedelta(minutes=5), off, "OFF", rule=rule),
        row(start, off, "COLD2", strong, "POST", "success", rule=rule),
        row(t - timedelta(minutes=40), strong, "COLD2", rule=rule),
        row(t - timedelta(minutes=20), strong, "COLD", steady, "POST", "success", rule=rule),
        row(t - timedelta(minutes=5), steady, "COLD", rule=rule),
    ]
    S, body = plan(rule, 24.0, 47.0, t, rows, steady)
    assert S == "COOLDOWN" and body == OFF, (S, body)
    # 逆向き（26℃ → 27℃）でも同じ
    rows_rev = [
        row(start - timedelta(minutes=5), off, "OFF", rule=rule),
        row(start, off, "COLD", steady, "POST", "success", rule=rule),
        row(t - timedelta(minutes=20), steady, "COLD2", strong, "POST", "success", rule=rule),
        row(t - timedelta(minutes=5), strong, "COLD2", rule=rule),
    ]
    S, body = plan(rule, 23.0, 47.0, t, rows_rev, strong)
    assert S == "COOLDOWN" and body == OFF, (S, body)
    # 59分なら 23.4℃ で強い暖房を続ける
    start59 = t - timedelta(minutes=59)
    rows59 = [
        row(start59 - timedelta(minutes=5), off, "OFF", rule=rule),
        row(start59, off, "COLD2", strong, "POST", "success", rule=rule),
        row(t - timedelta(minutes=5), strong, "COLD2", rule=rule),
    ]
    S, body = plan(rule, 23.4, 47.0, t, rows59, strong)
    assert S == "COLD2" and body == HEAT27F3, (S, body)


def main():
    test_winter_decide()
    test_heat_cooldown()
    test_winter_strict_decide()
    test_winter_strict_heat_streak()
    print("ok")


if __name__ == "__main__":
    main()
