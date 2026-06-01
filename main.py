from fastapi import FastAPI
from fastapi.responses import HTMLResponse


app = FastAPI(title="Pink Czech History", version="0.1.0")


HISTORY_PARAGRAPH = (
    "The history of the Czech Republic sparkles through the medieval Kingdom of Bohemia, "
    "the reforming fire of Jan Hus, centuries under Habsburg rule, the creation of "
    "Czechoslovakia after World War I, the dark years of Nazi occupation and Communist "
    "control, the peaceful Velvet Revolution of 1989, and the 1993 Velvet Divorce that "
    "formed today's Czech Republic, now a lively European democracy known for Prague, "
    "castles, music, science, and stubbornly beautiful resilience."
)


@app.get("/", response_class=HTMLResponse)
async def read_home() -> str:
    return f"""
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Pink Czech History</title>
        <style>
          * {{
            box-sizing: border-box;
          }}

          body {{
            min-height: 100vh;
            margin: 0;
            display: grid;
            place-items: center;
            overflow: hidden;
            font-family: "Arial Black", Impact, sans-serif;
            color: #fff;
            background:
              radial-gradient(circle at 20% 20%, #fff 0 2px, transparent 3px),
              radial-gradient(circle at 80% 30%, #fff700 0 4px, transparent 5px),
              linear-gradient(135deg, #ff008c, #ff5bd6, #ffb3ec);
            background-size: 70px 70px, 110px 110px, cover;
            animation: sparkle 4s linear infinite;
          }}

          main {{
            width: min(900px, 92vw);
            padding: 3rem;
            border: 8px double #fff700;
            border-radius: 32px;
            background: rgba(255, 0, 140, 0.82);
            box-shadow: 0 0 35px #fff700, 0 0 80px #ff00ff;
            text-align: center;
            transform: rotate(-1deg);
          }}

          h1 {{
            margin: 0 0 1rem;
            font-size: clamp(2.5rem, 7vw, 6rem);
            line-height: 0.95;
            text-shadow: 5px 5px 0 #8b005d, 0 0 24px #fff700;
            text-transform: uppercase;
          }}

          p {{
            margin: 0;
            font-size: clamp(1.15rem, 2.5vw, 1.7rem);
            line-height: 1.6;
            text-shadow: 2px 2px 0 #8b005d;
          }}

          .flash {{
            display: inline-block;
            margin-bottom: 1rem;
            padding: 0.5rem 1rem;
            border-radius: 999px;
            color: #ff008c;
            background: #fff700;
            box-shadow: 0 0 24px #fff;
            animation: pulse 0.8s ease-in-out infinite alternate;
          }}

          @keyframes sparkle {{
            from {{ background-position: 0 0, 0 0, center; }}
            to {{ background-position: 70px 70px, -110px 110px, center; }}
          }}

          @keyframes pulse {{
            from {{ transform: scale(1); }}
            to {{ transform: scale(1.1) rotate(2deg); }}
          }}
        </style>
      </head>
      <body>
        <main>
          <div class="flash">Very Pink History Blast</div>
          <h1>Czech Republic</h1>
          <p>{HISTORY_PARAGRAPH}</p>
        </main>
      </body>
    </html>
    """


@app.get("/health")
async def read_health() -> dict[str, str]:
    return {"status": "ok"}
