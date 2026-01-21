from random import randint
import math
import os
from time import sleep
from constantes import *
from save import *

# files = {
#   "Good ending": "The-good-ending-song-meme-_let-her-go_.ogg",
#   "Subway Surfer theme": "SUBWAY-SURFERS-_Main-Theme_.ogg",
#   "police sound effect": "Subway-Surfers-Heuh-Whistle-Police-Man-Sound.ogg"
# }

# sounds = {}

# print('Loading sounds...')
# i = 1
# for k in files:
#   sounds[k] = pygame.mixer.Sound(files[k])
#   print(f"Loaded {k}, ({i}/{len(files)})")
#   i += 1

# print("Chargement terminé !\n")

def clear_screen():
  os.system("cls" if os.name == "nt" else "clear")

clear_screen()

def get_columns() -> int:
  return os.get_terminal_size().columns

def press_enter_to_continue():
  input("""
╗
║ Press Enter to continue...
╝
""")

def request_user_input(request: str) -> str:
  user_input = input(f"""
  ╔═{'═' * len(request)}═
  ║ {request}""")
  return user_input

def frame_decorator() -> str:
  return f"{'=-' * (math.floor(get_columns() / 2) - 1)}="

player = {
  "display_name": "",
  "health": 100,
  "health_scale": 100,
  "inventory": [
    {"id": "gold", "amount": 0},
    {"id": "silver", "amount": 1},
    {"id": "bronze", "amount": 50},
  ],
  "experience": 0,
  "level": 0,
  "attack": 5,
  "dexterity": 1,
  "defense": 0.1,
  "buffs": [],
  "quests": [],
  "active_quest": {},
  "equipment": {
    "head": "",
    "torso": "",
    "legs": "",
    },
  "save_name": "",
  "play_time": 0,
}

def get_max_level_experience(level) -> int:
  return int(100 + 100 * level * 1.5) # Suite géométrique :}

def update_player_level(player, experience: int) -> dict:
  player['experience'] += experience
  exp = get_max_level_experience(player['level'])
  if player['experience'] >= exp:
    leftover = player['experience'] - exp
    player['level'] += 1
    player['experience'] = leftover
  return player

def update_player_balance(player, amount: int) -> dict: # Tenté de faire truc sépcial pour l'argent, mais pas me temps d'implémenter ce que je voulais
  # gold, silver, bronze = 0, 0, 0
  # for i in player['inventory']:
  #   if i['id'] == "gold": gold = i['amount']
  #   elif i['id'] == "silver": silver = i['amount']
  #   elif i['id'] == "bronze": bronze = i['amount']
  
  # gold += amount // 100000
  # amount -= amount // 100000 * 100000
  # print(amount)
  # silver += amount // 100
  # amount -= amount // 100 * 100
  # print(amount)
  # bronze += amount
  # breh
  
  # for i in player['inventory']:
  #   if i['id'] == "gold": i['amount'] = gold
  #   elif i['id'] == "silver": i['amount'] = silver
  #   elif i['id'] == "bronze": i['amount'] = bronze
  
  return player

def combat(player, ennemies):
  clear_screen()
  commands = ["Attack", "Heal", "Inventory", "Skip", "Give up"]
  opponent = ennemies[randint(0, len(ennemies) - 1)]

  hasGaveUp = False
  round = 0
  print(f"Vous tombez sur un {opponent['display_name']}, celui ci vous prend en chasse.")
  sleep(1)
  input("\nAppuyer sur Entrer pour continuer...")
  while (player['health'] > 0 and opponent['health'] > 0) and not hasGaveUp:
    round += 1
    clear_screen()
    if not round % 2 == 0: # Player
      hasPlayed = False
      while not hasPlayed and not hasGaveUp:
        clear_screen()
        print(f"Tours n°{round}!\n")
        print("C'est à votre tour!")
        for i in range(len(commands)):
          print(f"{i + 1}: {commands[i]}") # Printing commands
        
        usrInput = input("")
        if usrInput == "1": # Attack
          
          clear_screen()
          
          isCritic = True if randint(0, 100) <= 20 else False
          criticDmg = 1
          if isCritic: criticDmg = randint(110, 200) / 100
          
          attackDmg = (player['attack'] * (1 + player['defense'] * (((100 - randint(-50, 50)) / 100)))) * criticDmg * (1 - opponent['defense'] / 100)
          
          if isCritic:
            print(f"Dégâts critiques ! Bonus dégâts: {criticDmg}x")
          print(f"Vous avez infligé {attackDmg} dégâts à votre adversaire")
          
          opponent['health'] = max(0, opponent['health'] - attackDmg)
          
          print(f"Votre adversaire à maintenant {math.ceil(opponent['health'])} PV.")
          hasPlayed = True
          input("Appuyez sur Entrer pour continuer")
          
        elif usrInput == "2": # Heal
          
          clear_screen()
          player['health'] = min(player['health_scale'], player['health'] + 10)
          print("cado, 10 PV en plus.") # Marche plus car changé inventaire
          # healItems = []
          
          # for i in player['inventory']:
          #   if i["type"] == "Soin":
          #     healItems.append(i)
          
          # print(f"Vous avez actuellement {player['health']}/{player['health_scale']} PV.")
          
          # if len(healItems) == 0:
          #   print("Vous n'avez aucun soins.")
          
          # print("0: Retour")
          # for i in range(len(healItems)):
          #   print(f"{i + 1}: {healItems[i]['display name']} (x{healItems[i]['amount']})")
          
          # usrInput = input("")
          
          # if usrInput.isdigit():
          #   usrInput = int(usrInput)
          # else:
          #   usrInput = 0
          
          # clear_screen()
          # if (usrInput > 0 and usrInput <= len(healItems)) and healItems[usrInput - 1]["amount"] > 0:
          #   healItems[usrInput - 1]["amount"] -= 1
          #   player['health'] = player['health'] + healItems[usrInput - 1]["healingPower"] if player['health'] + healItems[usrInput - 1]["healingPower"] <= player['health_scale'] else player['health_scale']
          #   print(f"Vous avez utilisé {healItems[usrInput - 1]['display name']}.")
          #   print(f"Vous avez maintenant {player['health']}/{player['health_scale']} PV.")
            
          #   input("Appuyez sur Entrer pour continuer")
          # elif not (usrInput in [None, 0]):
          #   print("Vous ne possédez pas cet objet ou avez entré un mauvais identifiant.")
          press_enter_to_continue()
            
        elif usrInput == "3": # Inventory
          
          clear_screen()
          print("non") # J'ai changé la structure de l'inventaire, dcp faut tout refaire ici mais flemme et pas le temps
          
          # equipment = ["Tête", "Torse", "Jambes", "Pieds", "Gants", "Doigts"]
          # activeBuffs = player['buffs']
          # cats = {"Soin": [], "Consommable": [], "Arme": [], "Armure": [], "Accessoire": []}
          
          # print("Liste de votre inventaire:\n")
          # print("0: Retour\n")

          # print("Équipement :")
          
          # for k in equipment:
          #   if player['equipment'][k]["display name"] == "N/A":
          #     print(f"{k}: N/A")
          #   else:
          #     print(f"{k}: {player['equipment'][k]["display name"]}")
          
          # if len(activeBuffs) > 0:
          #   print("\nEffets actifs :\n")
          # else:
          #   print("\nPas d'effet actif.")
          
          # for l in activeBuffs:
          #   print(f"Objet: {l[0]["display name"]}, Temps restant: {l[1]} secondes")

          # for k in cats:
          #   for i in player['inventory']:
          #     if i["type"] == k:
          #       cats.get(k).append(i)
          # I = 1
          # rawItems = []
          
          # print()
          # for k in items:
          #   cat = items[k]
          #   print(f"{k} :")
          #   for _ in cat.keys():
          #     item = cat.get(_)
          #     print(f"{I}: {item['display name']} ({item['amount']}x)")
          #     I += 1
          #     rawItems.append(item)
          #   print()
          # usrInput = input("Choisissez un item ou appuyez sur Entrer pour continuer")
          
          # if usrInput.isdigit():
          #   usrInput = int(usrInput)
          # else:
          #   usrInput = 0
          
          # if usrInput > 0 and usrInput <= I:
          #   itemIndex = usrInput - 1
          #   itemToUse = rawItems[usrInput - 1]
          #   clear_screen()
          #   print(f"Objet sélectionné : {itemToUse["display name"]}")
          #   print(f"\n{itemToUse["description"]}\n")
          #   print("0: Retour")

          #   actions = []
          #   isEquiped = False
          #   if itemToUse["type"] in ("Soin", "Consommable"):
          #     actions = ["Utiliser", "Jeter"]
          #   elif itemToUse["type"] in (equipment + ["Arme"]):
          #     if player['equipment'][itemToUse["type"]]["display name"] == itemToUse["display name"]:
          #       actions = ("Retirer", "Jeter")
          #       isEquiped = True
          #     else:
          #       actions = ("Équiper", "Jeter")
          #   for i in range(len(actions)):
          #       print(f"{i + 1}: {actions[i]}")

          #   usrInput = -1
          #   while not usrInput >= 0:
          #     usrInput = input("Entrez votre choix")
          #     if usrInput == "": break
          #     if not str(usrInput).isdigit(): usrInput = -1
          #     usrInput = int(usrInput)
            
          #   if usrInput == 1:
          #     if itemToUse["type"] == "Consommable":
          #       if player['inventory'][itemIndex]['amount'] >= 1:
          #         expireTime = itemToUse["duration"]
          #         player['buffs'].append([rawItems[usrInput], expireTime])
          #         player['inventory'][itemIndex]['amount'] -= 1
          #       else:
          #         clear_screen()
          #         print("Vous ne possédez pas cet objet.")
          #         input("\nAppuyez sur Entrer pour continuer...")
          #     elif itemToUse["type"] in (equipment + ["Arme"]):
          #       if isEquiped:
          #         player['equipment'][itemToUse["type"]] = {"display name": "N/A"}
          #       else:
          #         player['equipment'][itemToUse["type"]] = itemToUse

          #   elif usrInput == 2:
          #     player['inventory'][itemIndex]['amount'] = 0

          press_enter_to_continue()
        elif usrInput == "4": # Skip
        
          hasPlayed = True
          
        elif usrInput == "5": # Give up
        
          hasGaveUp = True
          
    else: # Opponent
      print("C'est au tour de votre adversaire!")
      print(f"Adversaire: {opponent['health']}/{opponent['health_scale']} PV")
      
      isCritic = True if randint(0, 100) <= 20 else False
      criticDmg = 1
      if isCritic: criticDmg = randint(110, 200) / 100
      
      attackDmg = (opponent['attack'] * (1 + opponent['dexterity'] * (((100 + randint(-50, 50)) / 100)))) * criticDmg * (1 - player['defense'] / 100)
      
      if isCritic:
        print(f"Dégâts critiques ! Bonus dégâts: {criticDmg}x")
      print(f"Le {opponent["display_name"]} vous inflige {attackDmg} dégâts")
      
      player['health'] = max(0, player["health"] - attackDmg)
      
      print(f"Vous avez maintenant {math.ceil(player['health'])} PV.")

      input("Appuyez sur Entrer pour continuer")

  if opponent['health'] == 0:
    experience_reward = randint(25, 75)
    balance_reward = randint(100, 260)
    
    update_player_balance(player, balance_reward)
    update_player_level(player, experience_reward)

    print(f"Vous avez gagné {experience_reward} EXP.")
    print(f"Vous avez gagné {balance_reward} Bronze.")
  else:
    print("rip")
  
  press_enter_to_continue()

  return player

def mairie(player):
  clear_screen()
  print("Le maire n'a pas de quêtes à vous donner, tous va bien dans le village.")
  sleep(1)
  input("\nAppuyez sur Entrez pour continuer...")
  return player

def boutique(player):
  clear_screen()
  print("Vous entrez dans la boutique, il n'y a personne et toutes les étagères semblent vides.")
  input("\nAppuyez sur Entrez pour continuer...")
  return player

def hotel(player):
  clear_screen()
  print("Vous entrez dans l'hotêl de ville.\n")
  if player["health"] < player["health_scale"]:
    player["health"] = player["health_scale"]
    print(f"Vous vous êtes reposé, vos points de vie ont été regenérés. [{player['health']}/{player['health_scale']}]\n")
  sleep(1)
  press_enter_to_continue()

def stats(player):
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(74 / 2)))
  print(f"""
{indentation}╔════════════════════════════════════════════════════════════════════════╗
{indentation}║{' ' * math.ceil((72 - (20 + len(player['display_name']))) / 2)}> Statistiques de {player['display_name']} <{' ' * math.floor((72 - (20 + len(player['display_name']))) / 2)}║
{indentation}╚════════════════════════════════════════════════════════════════════════╝
  """)
  
  gold, silver, bronze = 0, 0, 0 
  for i in player['inventory']: # Retrieves money data from player
    if i['id'] == "gold": gold = i['amount']
    elif i['id'] == "silver": silver = i['amount']
    elif i['id'] == "bronze": bronze = i['amount']
  
  terminal_width = get_columns()
  indentation = ' ' * math.floor(.1 * terminal_width)
  print(f"""
{indentation}╔════
{indentation}║ Nom d'utilisateur : {player['display_name']}
{indentation}║ Vie du joueur : [{round(player['health'])}/{player['health_scale']}]
{indentation}║ Argent : {gold} pièces d'Or, {silver} pièces d'Argent, {bronze} pièces de Bronze.
{indentation}║ Experience : {player['experience']}/{get_max_level_experience(player['level'])}
{indentation}║ Niveau : {player['level']}
{indentation}║ Quête active : Not Implemented
{indentation}║ Temps de jeu : {player['play_time']}
{indentation}╚════
        """)
  press_enter_to_continue()

def return_to_title_screen_confirmation(player):
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
  print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║                  Êtes vous sûre de vouloir quitter ?                  ║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
        """)
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(34 / 2)))
  print(f"""
{indentation}╔════════════════════════════════╗
{indentation}║     1: Oui          2: Non     ║
{indentation}╚════════════════════════════════╝
  """)
  user_input = request_user_input("Choix: ")
  if user_input == "1":
    save_game(player)
    return True
  return False
    
  
  
def village(player, ennemies = ennemies):
  isPlaying = True
  while isPlaying:
    clear_screen()
    actions = {
      "1": [combat, "Combat"],
      "2": [mairie, "Mairie"],
      "3": [boutique, "Boutique du Héros"],
      "4": [hotel, "Hotêl"], 
      "5": [stats, "Stats"],
      "6": [return_to_title_screen_confirmation, "Quitter"]
    }

    print(frame_decorator())
    terminal_width = get_columns()
    indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
    print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║                        > Village de Village <                          ║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
    """)

    string_actions = []
    for k in actions:
      string_actions.append(f"{k}: {actions[k][1]}")
    
    terminal_width = get_columns()
    indentation = ' ' * math.floor(.1 * terminal_width)
    print(f"""
{indentation}╔═══════════════════════════════════╗
{indentation}║ > Actions possibles               ║
{indentation}║                                   ║""")
    for i in string_actions:
      print(f"""{indentation}║ {i}{' ' * (35 - 1 -len(i))}║""")
    print(f"""{indentation}╚═══════════════════════════════════╝
    """)
    save_game(player)
    user_input = request_user_input("Action à éxecuter: ")

    if user_input == "1":
      player = actions[user_input][0](player, ennemies)
    elif user_input != "6":
      actions[user_input][0](player)
    elif user_input == "6":
      isLeaving = actions[user_input][0](player)
      if isLeaving: return

def load_new_game():
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
  print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║        Quel sera votre nom d'utilisateur pour cette aventure?         ║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
        """)
  user_input = request_user_input("Votre nom: ")
  
  player["display_name"] = user_input
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
  
  print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║ Vous avez choisi de vous appeler {player['display_name']}.{' ' * (69 - (33 + len(player['display_name'])))}║
{indentation}║                                                                       ║
{indentation}║ Bienvenue dans Eldoria !                                              ║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
        """)
  press_enter_to_continue()
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
  
  print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║                 Quel sera le nom de cette sauvegarde?                 ║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
      """)
  
  user_input = request_user_input("Nom de sauvegarde: ")
  
  player["save_name"] = user_input
  clear_screen()
  print(frame_decorator())
  terminal_width = get_columns()
  indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(73 / 2)))
  
  print(f"""
{indentation}╔═══════════════════════════════════════════════════════════════════════╗
{indentation}║ Cette sauvegarde aura pour nom: {player['save_name']}.{' ' * (71 - (34 + len(player['save_name'])))}║
{indentation}╚═══════════════════════════════════════════════════════════════════════╝
      """)
  press_enter_to_continue()

def main_menu(player):
  inputValid = False
  while not inputValid:
    clear_screen()
    terminal_width = get_columns()
    indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(35 / 2)))
    print(frame_decorator())
    print(game_ascii_title.format(indent=" " * ((math.ceil(terminal_width / 2) - math.ceil(51 / 2)))))
    print(f"""
{indentation}╔═════════════════════════════════╗
{indentation}║        > Menu principal <       ║
{indentation}║ 0: Quitter                      ║
{indentation}║ 1: Nouvelle partie              ║
{indentation}║ 2: Charger une sauvegarde       ║
{indentation}║ 3: Crédits                      ║
{indentation}║                                 ║
{indentation}║Game ver.             1.0-IN-DEV ║
{indentation}╚═════════════════════════════════╝
        """)
    
    user_input = request_user_input("Action à éxécuter:")
    if not user_input.isdigit():
      user_input = -1
    user_input = int(user_input)
    
    if user_input == 1: # New game
      load_new_game()
      save_game(player)
      clear_screen()
      village(player, ennemies)
    elif user_input == 2:
      clear_screen()
      saves = get_saves()
      if len(saves) == 0:
        terminal_width = get_columns()
        indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(41 / 2)))
        print(f"""
{indentation}╔═══════════════════════════════════════╗
{indentation}║            > Sauvegardes <            ║
{indentation}║ Vous n'avez aucune sauvegarde.        ║
{indentation}║ Souhaitez vous en creer une nouvelle? ║
{indentation}║                                       ║
{indentation}║ 1: Oui                                ║
{indentation}║ 2: Non                                ║
{indentation}╚═══════════════════════════════════════╝
        """)
        
        user_input = request_user_input("Action à éxecuter: ")
        if not user_input.isdigit():
          user_input = -1
        user_input = int(user_input)
        
        if user_input == 1:
          load_new_game()
          save_game(player)
          village(player, ennemies)
      else:
        print(frame_decorator())
        print("Sauvegardes disponibles :")
        print(" 0: Retour")
        for i in range(len(saves)):
          save = saves[i]
          print(f" {i + 1}: {save['save_name']} (DP: {save['display_name']} [{save['health']}/{save['health_scale']}], Experience: {save['experience']})")
        
        user_input:str = request_user_input("Sauvegarde choisie: ")
        if not user_input.isdigit():
          user_input = 0
        user_input = int(user_input)
        if user_input > 0 and user_input <= len(saves):
          clear_screen()
          print(frame_decorator())
          terminal_width = get_columns()
          indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(102 / 2)))

          save = saves[i]
          gold, silver, bronze = 0, 0, 0 
          for i in save['inventory']: # Retrieves money data from player
            if i['id'] == "gold": gold = i['amount']
            elif i['id'] == "silver": silver = i['amount']
            elif i['id'] == "bronze": bronze = i['amount']
          max_level_experience = get_max_level_experience(save['level'])
          
          print(f"""
{indentation}╔════════════════════════════════════════════════════════════════════════════════════════════════════╗
{indentation}║{' ' * (100 - (34 + len(save['save_name'])) // 2)}> Sauvegarde sélectionnée : « {save['save_name']} » <{' ' * math.floor((100 - (34 + len(save['save_name']))) / 2)}║
{indentation}║{' ' * 100}║
{indentation}║ Nom d'utilisateur : {save['display_name']}{' ' * (100 - (21 + len(save['display_name'])))}║
{indentation}║ Vie : [{round(save['health'])}/{save['health_scale']}]{' ' * (100 - (10 + len(str(save['health']) + str(save['health_scale']))))}║
{indentation}║ Argent : {gold} pièces d'Or, {silver} pièces d'Argent, {bronze} pièces de Bronze.{' ' * (100 - (10 + 14 + 18 + 18) - len(str(gold) + str(silver) + str(bronze)))}║
{indentation}║ Experience : {save['experience']}/{max_level_experience}{' ' * (100 - (15 + len(str(save['experience']) + str(max_level_experience))))}║
{indentation}║ Niveau : {save['level']}{' ' * (100 - (10 + len(str(save['level']))))}║
{indentation}║ Quête active : Not Implemented{' ' * (100 - 31)}║
{indentation}║ Temps de jeu : {save['play_time']}{' ' * (100 - (16 + len(str(save['play_time']))))}║
{indentation}╚════════════════════════════════════════════════════════════════════════════════════════════════════╝
          """)
          indentation = ' ' * ((math.ceil(terminal_width / 2) - math.ceil(56 / 2)))
          print(f"""
{indentation}╔══════════════════════════════════════════════════════╗
{indentation}║ Êtes vous sûre de vouloir charger cette sauvegarde ? ║
{indentation}║                                                      ║
{indentation}║ 1: Oui                                               ║
{indentation}║ 2: Non                                               ║
{indentation}║ 3: Non, supprimer cette sauvegarde                   ║
{indentation}╚══════════════════════════════════════════════════════╝
           """)
        
        user_input = request_user_input("Choix: ")
        if not user_input.isdigit():
          user_input = -1
        user_input = int(user_input)
        
        if user_input == 1:
          player = save
          village(player, ennemies)
        elif user_input == 3:
          delete_save(save)
    elif user_input == 0:
      return

if __name__ == "__main__":
  main_menu(player)
clear_screen()
