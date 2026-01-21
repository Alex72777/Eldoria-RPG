game_ascii_title = """
{indent}___________.__       .___              .__         
{indent}\_   _____/|  |    __| _/ ____ _______ |__|_____   
{indent} |    __)_ |  |   / __ | /  _ \\_  __ \|  |\__  \  
{indent} |        \|  |__/ /_/ |(  <_> )|  | \/|  | / __ \_
{indent}/_______  /|____/\____ | \____/ |__|   |__|(____  /
{indent}        \/            \/                        \/ 
"""

items = [
  {
    "id": "wooden_sword",
    "display_name": "Epée en bois",
    "type": "melee",
    "minimum_level_usage": 0,
    "attack_damage": 8,
    "maximum_durability": 100,
    "is_unbreakable": False,
    "price": 25,
  },
  {
    "id": "hands",
    "display_name": "Poings",
    "type": "melee",
    "minimum_level_usage": 0,
    "attack_damage": 3,
    "is_unbreakable": True
  },
  {
    "id": "wooden_bow",
    "display_name": "Arc en bois",
    "type": "range",
    "minimum_level_usage": 1,
    "maximum_durability": 80,
    "is_unbreakable": False,
    "supported_projectiles": [
      "wooden_arrow",
    ],
    "price": 100,
  },
  {
    "id": "wooden_arrow",
    "display_name": "Flèche en bois",
    "type": "projectile",
    "minimum_level_usage": 1,
    "attack_damage": 7.5,
    "crit_multiplier": 2,
    "supported_range_weapons": [
      "wooden_bow"
    ],
    "price": 5
  }
]

ennemies = [
  {
    "display_name": "Gobelin",
    "id": "gobelin",
    "health": 100,
    "health_scale": 100,
    "attack": 4.5,
    "defense": 1,
    "dexterity": 1,
  },
  {
    "display_name": "Voleur",
    "id": "thief",
    "health": 85,
    "health_scale": 85,
    "attack": 3,
    "defense": 0.5,
    "dexterity": 1,
  },
]