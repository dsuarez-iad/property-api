from fastapi import FastAPI

from ...adapters.api.routers.amenities_router import router as amenities_router
from ...adapters.api.routers.annexe_area_router import router as annexe_area_router
from ...adapters.api.routers.co_ownership_router import router as co_ownership_router
from ...adapters.api.routers.location_router import router as location_router
from ...adapters.api.routers.overall_information_router import router as overall_information_router
from ...adapters.api.routers.property_router import router as property_router
from ...adapters.api.routers.room_router import router as room_router
from ...adapters.api.routers.surface_router import router as surface_router
from ...adapters.api.routers.unified_notes_router import router as unified_notes_router
from ...adapters.api.routers.viability_router import router as viability_router

app = FastAPI(
    title="Property API",
    description="Real estate property management — Clean Architecture",
    version="0.1.0",
)

app.include_router(property_router)
app.include_router(location_router)
app.include_router(surface_router)
app.include_router(amenities_router)
app.include_router(viability_router)
app.include_router(co_ownership_router)
app.include_router(overall_information_router)
app.include_router(unified_notes_router)
app.include_router(room_router)
app.include_router(annexe_area_router)
