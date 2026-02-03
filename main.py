# 28. Sayohat marshrutlari

class Route:
    def __init__(self, name, distance_km):
        self.name = name              # marshrut nomi
        self.distance = distance_km   # masofa (km)

    def get_distance(self):
        """Marshrut masofasi (km)"""
        return self.distance

    def __str__(self):
        return f"{self.name:16} | {self.distance:5} km"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class CityRoute(Route):
    def __str__(self):
        return f"🏙️  {self.name:14} → {self.distance:4} km (shahar ichi)"


class CountryRoute(Route):
    def __str__(self):
        return f"🛣️  {self.name:14} → {self.distance:4} km (tashqariga)"


# --------------------------------------------------
# Barcha marshrutlarni chiqarish va eng qisqasini aniqlash
# --------------------------------------------------

def show_travel_routes(routes):
    print("\n" + "═" * 60)
    print("       SAYOHAT MARSHRUTLARI — MASOFA HISOBI       ".center(60))
    print("═" * 60)
    print("Marshrut nomi               Masofa (km)")
    print("─" * 60)

    shortest_route = None
    min_distance = float('inf')

    for route in routes:
        print(route)
        dist = route.get_distance()
        if dist < min_distance:
            min_distance = dist
            shortest_route = route

    print("─" * 60)
    if shortest_route:
        print(f"ENG QISQA MARSHRUT: {shortest_route.name} — {min_distance} km 🚀")
    print("═" * 60 + "\n")


# Test ma'lumotlari
marshrutlar = [
    CityRoute("Toshkent - Chirchiq", 35),
    CountryRoute("Toshkent - Samarqand", 310),
    CityRoute("Toshkent - Olmaliq", 65),
    CountryRoute("Toshkent - Buxoro", 580),
    CityRoute("Toshkent - Yangiobod", 45),
    CountryRoute("Toshkent - Farg‘ona", 320),
]

show_travel_routes(marshrutlar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol marshrutlaringiz:\n")
misol_marshrutlar = [
    CityRoute("A yo‘li", 100),
    CountryRoute("B yo‘li", 80),
]

show_travel_routes(misol_marshrutlar)
