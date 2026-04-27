from pydantic import BaseModel, Field
from typing import List


class Activity(BaseModel):
    time: str = Field(description="Уақыты (мысалы: 10:00 - 12:00)")
    place: str = Field(description="Баратын жердің атауы")
    cost: str = Field(description="Болжалды бағасы")
    description: str = Field(description="Бұл жерге не үшін бару керек? Қысқаша түсініктеме.")


class DailyPlan(BaseModel):
    day: int = Field(description="Күн реті (1, 2, 3...)")
    theme: str = Field(description="Осы күннің тақырыбы (мысалы: 'Тарихи күн' немесе 'Табиғат')")
    activities: List[Activity] = Field(description="Осы күнге жоспарланған іс-шаралар")


class TripPlan(BaseModel):
    destination: str = Field(description="Қала немесе ел атауы")
    total_budget_estimate: str = Field(description="Жалпы жұмсалатын сома")


    weather_forecast: str = Field(description="Бұл қалада қазір ауа райы қандай және не кию керек?")
    transport_tips: str = Field(description="Қала ішінде немен жүрген тиімді? Қандай қосымшалар керек?")
    packing_list: List[str] = Field(description="Чемоданға міндетті түрде салу керек 5 зат")
    cultural_rules: List[str] = Field(description="Жергілікті этика ережелері мен қауіпсіздік кеңестері")

    daily_plans: List[DailyPlan] = Field(description="Күндерге бөлінген жоспар")