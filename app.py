import os
import time
from math import sqrt

from fastapi import FastAPI, HTTPException, Query, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Gauge, Histogram, generate_latest
from pydantic import BaseModel, Field

app = FastAPI(title="Music Recommendations", version="1.0.0")
REQUESTS = Counter("music_http_requests_total", "HTTP requests", ["method", "route", "status"])
LATENCY = Histogram("music_http_duration_seconds", "HTTP latency", ["route"])
RECOMMENDATIONS = Counter("music_recommendations_total", "Successful recommendations")


class Features(BaseModel):
    energy: float = Field(ge=0, le=1)
    danceability: float = Field(ge=0, le=1)
    acousticness: float = Field(ge=0, le=1)
    tempo: float = Field(ge=0, le=250)

    def vector(self):
        return [self.energy, self.danceability, self.acousticness, self.tempo / 250]


# Title, energy, danceability, acousticness, tempo (BPM).
CATALOG = [
    {"id": i + 1, "title": title, "features": Features(
        energy=e, danceability=d, acousticness=a, tempo=t)}
    for i, (title, e, d, a, t) in enumerate([
        ("Neon Drive", .9, .8, .1, 128),
        ("Quiet Morning", .2, .3, .95, 75),
        ("Midnight Pulse", .85, .9, .05, 125),
        ("Forest Echo", .25, .35, .9, 80),
        ("City Lights", .7, .85, .2, 115),
        ("Blue Horizon", .5, .45, .6, 100),
        ("Solar Flare", .95, .6, .1, 150),
        ("Soft Rain", .15, .2, .98, 65),
        ("Last Train East", .65, .55, .4, 110),
        ("Velvet Static", .45, .75, .3, 92),
        ("Copper Strings", .35, .4, .85, 88),
        ("After the Storm", .55, .3, .7, 78),
        ("Glass Arcade", .8, .95, .15, 132),
        ("Signal Lost", .98, .35, .04, 174),
        ("Night Ferry", .6, .65, .45, 105),
    ])
]
Gauge("music_catalog_tracks", "Number of tracks in the catalog").set(len(CATALOG))


def similarity(a, b):
    norm = sqrt(sum(x*x for x in a) * sum(y*y for y in b))
    return sum(x*y for x, y in zip(a, b)) / norm if norm else 0.0


@app.middleware("http")
async def instrument(request, call_next):
    start = time.perf_counter()
    status = 500
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    finally:
        route = getattr(request.scope.get("route"), "path", "unmatched")
        if route != "/metrics":
            REQUESTS.labels(request.method, route, str(status)).inc()
            LATENCY.labels(route).observe(time.perf_counter() - start)


@app.get("/health")
def health():
    return {"status": "ok", "version": os.getenv("APP_VERSION", "1.0.0")}


@app.get("/tracks")
def tracks():
    return CATALOG


@app.get("/tracks/{track_id}")
def track(track_id: int):
    for item in CATALOG:
        if item["id"] == track_id:
            return item
    raise HTTPException(404, "Track not found")


@app.get("/recommendations/{track_id}")
def recommendations(track_id: int, limit: int = Query(3, ge=1, le=20)):
    source = track(track_id)["features"].vector()
    result = [
        {"id": item["id"], "title": item["title"],
         "score": similarity(source, item["features"].vector())}
        for item in CATALOG if item["id"] != track_id
    ]
    RECOMMENDATIONS.inc()
    return sorted(result, key=lambda x: (-x["score"], x["id"]))[:limit]


@app.get("/metrics", include_in_schema=False)
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
