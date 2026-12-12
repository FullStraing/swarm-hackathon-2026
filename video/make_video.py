"""Render the 60 s demo video from real repo data (stand runs, telemetry snapshots, flight log).

Usage: .venv/bin/python video/make_video.py  -> video/out/kepler_forge_demo.mp4
"""
import json
import sqlite3
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

W, H = 1920, 1080
OUT = Path("video/out")
BG, FG, DIM, ACC, OK, BAD = (11, 15, 25), (236, 240, 248), (140, 150, 170), (110, 170, 255), (90, 210, 140), (255, 110, 100)
SANS = "/System/Library/Fonts/HelveticaNeue.ttc"
MONO = "/System/Library/Fonts/Menlo.ttc"


def font(path, size):
    return ImageFont.truetype(path, size)


def card(title, lines, caption, footer="Kepler Forge · Swarm Engineering Hackathon 2026"):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text((110, 90), title, font=font(SANS, 76), fill=FG)
    d.rectangle((110, 195, 330, 201), fill=ACC)
    y = 260
    for text, color, mono in lines:
        f = font(MONO if mono else SANS, 38 if mono else 46)
        d.text((130, y), text, font=f, fill=color)
        y += 62 if mono else 74
    d.rectangle((0, H - 170, W, H - 90), fill=(22, 30, 48))
    d.text((110, H - 152), caption, font=font(SANS, 44), fill=FG)
    d.text((110, H - 60), footer, font=font(SANS, 28), fill=DIM)
    return img


def stand_lines():
    """Official test-stand results, copied from docs/FLIGHT_LOG.md / data/stand_runs.jsonl."""
    rows = [
        ("ascent  nominal          az 87.5  orbit 152.8 x 226.6 km  Max-Q 26.9 kPa", OK),
        ("ascent  wind 40 m/s      seed 11  orbit 149.1 x 226.3 km", OK),
        ("ascent  payload 12.9 t   az 61.5  orbit 163.3 x 227.4 km", OK),
        ("FDIR v1 high_heat        max bus 418 K  -> rejected", BAD),
        ("FDIR v3 high_heat        max bus 338 K, health 1.0 -> promoted", OK),
        ("reentry capsule 5 t      touchdown 2.8 m/s, 7.5 g", OK),
    ]
    return [(t, c, True) for t, c in rows]


def nev_chart(path):
    con = sqlite3.connect("data/telemetry.sqlite")
    rows = con.execute("select tick, nev, cash from snapshots order by tick").fetchall()
    ticks = [r[0] for r in rows]
    fig, ax = plt.subplots(figsize=(16, 7.2), dpi=120)
    fig.patch.set_facecolor("#0b0f19")
    ax.set_facecolor("#0b0f19")
    ax.plot(ticks, [r[1] / 1e6 for r in rows], color="#6eaaff", lw=3, label="Net Economic Value ($M)")
    ax.plot(ticks, [r[2] / 1e6 for r in rows], color="#5ad28c", lw=2, ls="--", label="Cash ($M)")
    for t, label in ((3112, "sat to clean orbit"), (3503, "4 sats earning"), (4418, "Kessler cascade")):
        ax.axvline(t, color="#8c96aa", lw=1, ls=":")
        ax.text(t + 15, 4.0, label, color="#ecf0f8", fontsize=15)
    ax.tick_params(colors="#ecf0f8", labelsize=14)
    for s in ax.spines.values():
        s.set_color("#3a4560")
    ax.set_xlabel("sim tick (1 tick = 2.5 s real)", color="#ecf0f8", fontsize=15)
    ax.legend(facecolor="#16203a", labelcolor="#ecf0f8", fontsize=15, loc="lower left")
    fig.tight_layout()
    fig.savefig(path, facecolor=fig.get_facecolor())
    plt.close(fig)


def chart_card(chart_path, title, caption):
    img = card(title, [], caption)
    chart = Image.open(chart_path).convert("RGB").resize((1500, 675))
    img.paste(chart, (210, 220))
    return img


def scenes():
    yield card("An autonomous space company, run by a Claude swarm", [
        ("Solo entry · Space Race v18.3 real-scale physics sim", DIM, False),
        ("LLM agents never fly the rocket.", FG, False),
        ("They write, verify and promote deterministic flight code", FG, False),
        ("that runs inside the sim's onboard computer.", FG, False),
    ], "Kepler Forge: evidence-gated autonomy"), 6
    yield card("The swarm", [
        ("Flight Engineer   ascent GNC · satellite FDIR · reentry GNC", FG, True),
        ("Verifier          RK4 surrogate · official stands · pytest", FG, True),
        ("Operator          guarded launches · weather holds", FG, True),
        ("Analysts (x4)     economy · leader forensics · web · reentry", FG, True),
        ("Chronicler        STATUS · DECISIONS · FLIGHT_LOG · HANDOFF", FG, True),
        ("Shared memory: every stream packet archived to SQLite", ACC, False),
    ], "Parallel Claude Code agents, one repo as shared memory"), 8
    yield card("Evidence gate: nothing flies unverified", stand_lines() + [
        ("surrogate  ->  official stand  ->  live", ACC, False),
    ], "Every program passes the stand before it touches hardware"), 8
    yield card("Result: 9 / 9 live launches reached orbit", [
        ("flt-38721  153.8 x 226.7 km   first try", OK, True),
        ("flt-39378  inc 51.6 deg  ->  ISS hub   plane-change dv = 0", OK, True),
        ("flt-39621  inc 28.5 deg  ->  560 km    plane-change dv = 0", OK, True),
        ("flt-40050 · flt-40115 · flt-41556 ...  all orbit", OK, True),
        ("Azimuth computed from pad latitude: orbit plane matched exactly", FG, False),
    ], "First-try orbits, any inclination, wind and dispersion tested"), 8
    yield card("Failures become tests", [
        ("Sat #1 lost: coolant loop A leaked, bus 329 K -> 638 K in 6 ticks", BAD, False),
        ("Root cause found from our own telemetry archive", FG, False),
        ("12 regression tests written RED first -> GREEN", OK, False),
        ("FDIR v3: high_heat 418 K -> 338 K max, health 1.0", OK, False),
        ("Spent stages scrapped into metal, never left as debris", FG, False),
    ], "The loss became a permanent rule the swarm reuses"), 8
    chart = OUT / "nev.png"
    nev_chart(chart)
    yield chart_card(chart, "Economy, honestly", "Compute sats paid ~$1.4k/tick, then a Kessler cascade hit LEO"), 9
    yield card("What the swarm learned", [
        ("Debris moves: pick the orbit from live debris data", FG, False),
        ("Reinvest only when price, cash reserve and orbit are safe", FG, False),
        ("Model unit economics before building (zero-g lane rejected)", FG, False),
        ("All context in the repo: any AI can resume (HANDOFF.md)", ACC, False),
    ], "Durable by design: rules survive agents and sessions"), 7
    yield card("github.com/FullStraing/swarm-hackathon-2026", [
        ("Flight code · verifiers · ops loop · full decision log", FG, False),
    ], "Kepler Forge · thank you"), 6


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    clips = []
    for i, (img, secs) in enumerate(scenes()):
        png = OUT / f"scene{i}.png"
        img.save(png)
        mp4 = OUT / f"scene{i}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(png), "-t", str(secs),
                        "-vf", "fade=in:0:12,fade=out:st=%.2f:d=0.4,format=yuv420p" % (secs - 0.4),
                        "-r", "30", "-c:v", "libx264", "-preset", "veryfast", str(mp4)], check=True)
        clips.append(mp4)
    lst = OUT / "list.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in clips))
    final = OUT / "kepler_forge_demo.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(final)], check=True)
    print(final)


if __name__ == "__main__":
    main()
